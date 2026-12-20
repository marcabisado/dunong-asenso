#!/usr/bin/env python3
"""Recomputes the worked figures in the debt guides (pera_utang.py) and checks that each one appears in the text.
Run after changing an example: python3 tools/guides/utang_check.py   (exit code 1 if a figure is missing)"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
GUIDES = []
exec(open(os.path.join(HERE, 'pera_utang.py')).read())
TEXT = ' '.join(g[l]['body'] + ' '.join(a for _, a in g[l]['faq']) for g in GUIDES for l in ('tl', 'en'))

def payoff(debts, budget, order):
    """Monthly interest on the remaining balance, minimum on every debt, the rest on the target. Freed minimums roll over."""
    ds = [dict(d) for d in debts]; m = 0; tint = 0; done = {}
    while any(d['bal'] > 0.005 for d in ds) and m < 1200:
        m += 1
        for d in ds:
            if d['bal'] > 0: i = d['bal'] * d['rate']; d['bal'] += i; tint += i
        avail = budget
        for d in ds:
            if d['bal'] > 0: p = min(d['minp'], d['bal']); d['bal'] -= p; avail -= p
        for d in order([d for d in ds if d['bal'] > 0.005]):
            p = min(avail, d['bal']); d['bal'] -= p; avail -= p
            if avail <= 0: break
        for d in ds:
            if d['bal'] <= 0.005 and d['name'] not in done: done[d['name']] = m
    return m, tint, done

def single(bal, rate, pay=None, pct=0.03, floor=850):
    """One debt. pay=None means the minimum: pct of the balance after interest, or floor, whichever is higher."""
    m = t = 0
    while bal > 0.005 and m < 2000:
        m += 1; i = bal * rate; bal += i; t += i
        p = max(pct * bal, floor) if pay is None else pay
        bal -= min(p, bal)
    return m, t

def annuity(P, r, n): return P * r / (1 - (1 + r) ** -n)
def addon_rate(addon, n):
    pay = (1 + addon * n) / n; lo, hi = 0.0, 0.2
    for _ in range(200):
        r = (lo + hi) / 2; pv = sum(pay / (1 + r) ** k for k in range(1, n + 1))
        lo, hi = (r, hi) if pv > 1 else (lo, r)
    return r

peso = lambda x: '₱{:,.0f}'.format(round(x))
D = [dict(name='nena', bal=6000, rate=0, minp=500), dict(name='coop', bal=20000, rate=0.015, minp=1000),
     dict(name='mpl', bal=24000, rate=0.014583, minp=1200), dict(name='cc', bal=35000, rate=0.03, minp=1200)]
aval = lambda a: sorted(a, key=lambda d: -d['rate'])
snow = lambda a: sorted(a, key=lambda d: d['bal'])
mo = [single(d['bal'], d['rate'], d['minp']) for d in D]
am, ai, ad = payoff(D, 5500, aval); sm, si, sd = payoff(D, 5500, snow)
c_min = single(50000, 0.03); c25 = single(50000, 0.03, 2500); c50 = single(50000, 0.03, 5000)
cc40 = single(40000, 0.03, 2000); coop = annuity(40000, 0.015, 24)
checks = {
    'minimums only: months': '{} buwan'.format(max(m for m, _ in mo)),
    'minimums only: interest': peso(sum(t for _, t in mo)),
    'avalanche months': '{} na buwan'.format(am), 'avalanche interest': peso(ai),
    'snowball months': '{} buwan'.format(sm), 'snowball interest': peso(si),
    'snowball first payoff': 'ika-{} buwan'.format(sd['nena']), 'avalanche card paid': 'ika-{} na buwan'.format(ad['cc']),
    'snowball order coop/mpl': 'ika-{}, ang Pag-IBIG sa ika-{}'.format(sd['coop'], sd['mpl']),
    'avalanche coop/mpl': 'ika-{}, at ang Pag-IBIG sa ika-{}'.format(ad['coop'], ad['mpl']),
    'card first minimum': peso(max(0.03 * 51500, 850)), 'card first principal': peso(max(0.03 * 51500, 850) - 1500),
    'card minimum months': '{} na buwan'.format(c_min[0]), 'card minimum years': 'mga {} taon'.format(round(c_min[0] / 12)),
    'card minimum interest': peso(c_min[1]),
    'card ₱2,500': '{} buwan'.format(c25[0]), 'card ₱2,500 interest': peso(c25[1]),
    'card ₱5,000': '{} buwan'.format(c50[0]), 'card ₱5,000 interest': peso(c50[1]),
    'add-on 1.5% x 12 true rate': '{:.2f}%'.format(addon_rate(0.015, 12) * 100),
    'card ₱40,000 at ₱2,000': peso(cc40[1]), 'card ₱40,000 months': '{} buwan'.format(cc40[0]),
    'coop payment': peso(coop), 'coop interest': peso(coop * 24 - 40000),
    'consolidation saving': '₱{:,}'.format(round((cc40[1] - (coop * 24 - 40000)) / 1000) * 1000),
    'avalanche vs snowball gap': '₱{:,}'.format(round((si - ai) / 100) * 100),
    'debt payment as savings': peso(3000 * 12),
}
bad = 0
for name, fig in checks.items():
    ok = fig in TEXT; bad += not ok
    print(('ok   ' if ok else 'MISSING ') + name + ': ' + fig)
sys.exit(1 if bad else 0)
