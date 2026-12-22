#!/usr/bin/env python3
"""Draws the home-screen icons of Tinda, Puhunan, Sahod and Hiram (same family as the strand icon: a flat cream symbol on Asenso green,
with the Dunong lamp badge in the corner). Run: python3 tools/app_icons.py   Needs: pip install playwright pillow, and Chromium.

For each app it writes, in the app's own folder:
  <app>-icon.svg            browser tab (no badge: too small to see there)
  <app>-icon.ico            browser tab, older browsers
  <app>-icon-192.png, -512.png, <app>-apple-touch-icon.png   with the lamp badge
  <app>-icon-maskable-512.png   Android cuts this one into a circle or other shape, so the symbol is smaller and there is no badge
The badge is cut from icon-512.png, so it always matches the strand icon."""
import base64, io, os
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G, C = '#1b6b3a', '#fdf8ec'

# a sari-sari store: striped awning, window with hanging sachets, counter
SCALLOP = ''.join(f'<path d="M{x} 226h66v24a33 33 0 0 1-66 0z"/>' for x in (108, 184, 260, 336))
TINDA = f'''<g fill="{C}"><path d="M158 122h196a14 14 0 0 1 13 9l33 81H112l33-81a14 14 0 0 1 13-9z"/>{SCALLOP}
<path d="M140 292h28v44h176v-44h28v44h14a12 12 0 0 1 12 12v8a12 12 0 0 1-12 12h-14v26a8 8 0 0 1-8 8H148a8 8 0 0 1-8-8v-26h-14a12 12 0 0 1-12-12v-8a12 12 0 0 1 12-12h14z"/>
<rect x="194" y="292" width="28" height="30" rx="5"/><rect x="242" y="292" width="28" height="30" rx="5"/><rect x="290" y="292" width="28" height="30" rx="5"/></g>'''

# a cupcake with a peso sign on its wrapper: what one piece costs to make
PUHUNAN = f'''<g fill="{C}"><circle cx="256" cy="112" r="22"/>
<path d="M256 142c44 0 72 24 76 54 36 4 58 24 58 50 0 14-10 22-24 22H146c-14 0-24-8-24-22 0-26 22-46 58-50 4-30 32-54 76-54z"/>
<path d="M144 284h224l-27 112a16 16 0 0 1-16 12H187a16 16 0 0 1-16-12z"/></g>
<path d="M240 380v-76h20a24 24 0 0 1 0 48h-20M220 319h76M220 337h76" fill="none" stroke="{G}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'''

def peso(cx, cy, k=1):
    "the peso sign, cut out in green, centred on cx, cy"
    return (f'<path transform="translate({cx} {cy}) scale({k})" d="M-14 38v-76h20a24 24 0 0 1 0 48h-20M-34-23h76M-34-5h76" fill="none" stroke="{G}" '
            'stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>')

# a pay envelope with a bill coming out of it
SAHOD = f'''<g transform="translate(0 -12)"><rect x="150" y="116" width="212" height="210" rx="16" fill="{C}"/><circle cx="256" cy="180" r="50" fill="none" stroke="{G}" stroke-width="10"/>{peso(254, 180, .68)}
<path d="M112 232l144 88 144-88v142a22 22 0 0 1-22 22H134a22 22 0 0 1-22-22z" fill="{C}" stroke="{G}" stroke-width="12" stroke-linejoin="round" paint-order="stroke"/></g>'''

# an open hand with a coin above it
HIRAM = f'''<g transform="translate(0 -14)"><circle cx="268" cy="178" r="74" fill="{C}"/>{peso(265, 178)}
<g fill="{C}"><rect x="96" y="286" width="52" height="116" rx="12"/>
<path d="M164 298c26-20 60-20 86 0h56a19 19 0 0 1 0 38h-50a6 6 0 0 0 0 12h62c10 0 18-3 26-9l46-35c22-16 44 10 26 30l-60 52c-10 9-20 12-34 12H164z"/></g></g>'''

def svg(symbol, badge='', scale=1):
    t = f' transform="translate({256*(1-scale):g} {256*(1-scale):g}) scale({scale})"' if scale != 1 else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="512" height="512" fill="{G}"/><g{t}>{symbol}</g>{badge}</svg>'

def badge():
    b = io.BytesIO(); Image.open(os.path.join(ROOT, 'icon-512.png')).convert('RGB').crop((428, 428, 488, 488)).save(b, 'PNG')
    d = base64.b64encode(b.getvalue()).decode()
    return f'<clipPath id="b"><circle cx="440" cy="440" r="28"/></clipPath><image x="410" y="410" width="60" height="60" clip-path="url(#b)" href="data:image/png;base64,{d}"/>'

def main():
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page()
        def shot(s, size):
            pg.set_viewport_size({'width': size, 'height': size})
            pg.set_content('<style>*{margin:0}svg{display:block;width:100vw;height:100vh}</style>' + s)
            return Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
        for app, sym in (('tinda', TINDA), ('puhunan', PUHUNAN), ('sahod', SAHOD), ('hiram', HIRAM)):
            out = os.path.join(ROOT, app, app + '-'); full = svg(sym, badge(), 1.1)
            open(out + 'icon.svg', 'w').write(svg(sym, scale=1.25) + '\n')
            shot(svg(sym, scale=1.25), 48).save(out + 'icon.ico', sizes=[(48, 48), (32, 32), (16, 16)])
            shot(full, 192).save(out + 'icon-192.png'); shot(full, 512).save(out + 'icon-512.png'); shot(full, 180).save(out + 'apple-touch-icon.png')
            shot(svg(sym, scale=.92), 512).save(out + 'icon-maskable-512.png')
        br.close()

if __name__ == '__main__':
    main()
