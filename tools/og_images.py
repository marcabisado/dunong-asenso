"""Share-preview images (1200x630) for Dunong Asenso.

Run from the repo root:  python3 tools/og_images.py
Writes og.png (whole section), og-sahod.png, og-hiram.png, og-puhunan.png, og-tinda.png and og-kasama.png.
One image only: python3 tools/og_images.py og-kasama.png
Needs: pip install cairocffi, and the Inter / Inter Display fonts.
"""
import math
import cairocffi as cairo

W, H = 1200, 630
BG = (0x1b / 255, 0x6b / 255, 0x3a / 255)     # Asenso green
INK = (0.95, 0.97, 0.93)                       # light text
TILE = (0.95, 0.97, 0.93)
SOFT = (0.80, 0.90, 0.82)
YEL = (0xf2 / 255, 0xc1 / 255, 0x4e / 255)
DARK = (0x16 / 255, 0x2a / 255, 0x05 / 255)

IMAGES = {
    "og.png": dict(label="Dunong Asenso", title="Libreng tools para sa negosyo, sahod at pera",
                   sub="Sahod · Hiram · Tinda · Puhunan", foot="Libre · Walang sign-up · asenso.dunong.org", icon="sprout"),
    "og-sahod.png": dict(label="Sahod · Dunong Asenso", title="Magkano ang take-home pay at 13th month pay mo?",
                         sub="SSS, PhilHealth, Pag-IBIG at tax, kuwentado na", foot="Libre · Walang sign-up · asenso.dunong.org/sahod", icon="peso"),
    "og-hiram.png": dict(label="Hiram · Dunong Asenso", title="Magkano ba talaga ang utang mo?",
                         sub="Tunay na interes ng online loan, SSS at Pag-IBIG", foot="Libre · Walang sign-up · asenso.dunong.org/hiram", icon="calc"),
    "og-puhunan.png": dict(label="Puhunan · Dunong Asenso", title="Tamang presyo para sa tinda mong pagkain",
                           sub="Costing para sa home baker at food seller", foot="Libre · Beta · asenso.dunong.org/puhunan", icon="cookie", beta=True),
    "og-tinda.png": dict(label="Tinda · Dunong Asenso", title="Libreng POS para sa sari-sari store at carinderia",
                         sub="Benta, utang, stock at kita", foot="Libre · Beta · Gumagana offline · asenso.dunong.org/tinda", icon="store", beta=True),
    "og-kasama.png": dict(label="Kasama · Dunong Asenso", title="Payroll para sa may kasambahay o maliit na negosyo",
                          sub="Hulog, 13th month, payslip at due dates", foot="Libre · Beta · asenso.dunong.org/kasama", icon="people", beta=True),
}


def rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()


def font(c, size, bold=True, display=True):
    c.select_font_face("Inter Display" if display else "Inter", cairo.FONT_SLANT_NORMAL,
                       cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)


def wrap(c, text, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if c.text_extents(t)[4] <= width or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def icon(c, kind, x, y, s):
    """Draw the app icon inside a light tile at (x, y), size s."""
    c.set_source_rgb(*TILE)
    rrect(c, x, y, s, s, s * 0.2)
    c.fill()
    cx, cy = x + s / 2, y + s / 2
    c.set_source_rgb(*BG)
    if kind == "sprout":
        c.set_line_width(s * 0.07)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(cx, cy + s * 0.28); c.line_to(cx, cy - s * 0.05); c.stroke()
        c.move_to(cx - s * 0.24, cy + s * 0.29); c.line_to(cx + s * 0.24, cy + s * 0.29); c.stroke()
        for d in (-1, 1):
            c.save(); c.translate(cx + d * s * 0.13, cy - s * 0.12); c.rotate(d * -0.5); c.scale(s * 0.16, s * 0.09)
            c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
    elif kind == "peso":
        font(c, s * 0.62)
        e = c.text_extents("₱")
        c.move_to(cx - e[2] / 2 - e[0], cy - e[3] / 2 - e[1]); c.show_text("₱")
    elif kind == "calc":
        bw, bh = s * 0.5, s * 0.64
        bx, by = cx - bw / 2, cy - bh / 2
        rrect(c, bx, by, bw, bh, s * 0.06); c.fill()
        c.set_source_rgb(*TILE)
        rrect(c, bx + s * 0.06, by + s * 0.06, bw - s * 0.12, s * 0.13, s * 0.02); c.fill()
        k = (bw - s * 0.12 - s * 0.04 * 2) / 3
        for r in range(3):
            for col in range(3):
                kx = bx + s * 0.06 + col * (k + s * 0.04)
                ky = by + s * 0.25 + r * (k * 0.72 + s * 0.035)
                rrect(c, kx, ky, k, k * 0.72, s * 0.015); c.fill()
    elif kind == "store":
        bw = s * 0.58; bx = cx - bw / 2
        # awning: scalloped stripes
        n = 4; sw = bw / n
        for i in range(n):
            c.set_source_rgb(*(BG if i % 2 == 0 else YEL))
            c.rectangle(bx + i * sw, cy - s * 0.24, sw, s * 0.13); c.fill()
            c.arc(bx + i * sw + sw / 2, cy - s * 0.11, sw / 2, 0, math.pi); c.fill()
        c.set_source_rgb(*BG)
        c.rectangle(bx + s * 0.03, cy - s * 0.06, bw - s * 0.06, s * 0.3); c.fill()
        c.set_source_rgb(*TILE)
        rrect(c, bx + s * 0.08, cy + s * 0.02, s * 0.18, s * 0.14, s * 0.015); c.fill()
        c.rectangle(cx + s * 0.05, cy + s * 0.02, s * 0.13, s * 0.22); c.fill()
    elif kind == "people":
        # an employer in front and a worker beside: two separate figures, the nearer one larger
        for dx, dy, k in ((0.15, -0.03, 0.8), (-0.11, 0.02, 1.0)):
            c.arc(cx + dx * s, cy + (dy - 0.13 * k) * s, 0.085 * k * s, 0, 2 * math.pi); c.fill()
            rrect(c, cx + (dx - 0.14 * k) * s, cy + (dy - 0.02 * k) * s, 0.28 * k * s, 0.26 * k * s, 0.1 * k * s); c.fill()
    elif kind == "cookie":
        c.arc(cx, cy, s * 0.3, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(*TILE)
        for dx, dy, r in [(-0.12, -0.1, 0.045), (0.1, -0.13, 0.04), (0.02, 0.02, 0.05), (-0.13, 0.12, 0.04), (0.14, 0.1, 0.045)]:
            c.arc(cx + dx * s, cy + dy * s, r * s, 0, 2 * math.pi); c.fill()


def make(name, d):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(surf)
    c.set_source_rgb(*BG); c.paint()
    left, textw = 80, 700
    # label
    font(c, 40); c.set_source_rgb(*INK)
    c.move_to(left, 150); c.show_text(d["label"])
    if d.get("beta"):
        lw = c.text_extents(d["label"])[4]
        font(c, 22); bt = "BETA"; e = c.text_extents(bt)
        bx, bw, bh = left + lw + 18, e[4] + 28, 38
        c.set_source_rgb(*YEL); rrect(c, bx, 120, bw, bh, bh / 2); c.fill()
        c.set_source_rgb(*DARK); c.move_to(bx + 14, 147); c.show_text(bt)
    # title: largest size that fits in 3 lines
    for size in (68, 64, 60, 56, 52):
        font(c, size); lines = wrap(c, d["title"], textw)
        if len(lines) <= 3:
            break
    c.set_source_rgb(*INK)
    y = 150 + size * 1.35
    for ln in lines:
        c.move_to(left, y); c.show_text(ln); y += size * 1.12
    # sub line
    font(c, 30, bold=False, display=False); c.set_source_rgb(*SOFT)
    for ln in wrap(c, d["sub"], textw):
        y += 6; c.move_to(left, y); c.show_text(ln); y += 38
    # footer
    font(c, 28, bold=False, display=False); c.set_source_rgb(*INK)
    c.move_to(left, 560); c.show_text(d["foot"])
    icon(c, d["icon"], 850, 150, 280)
    surf.write_to_png(name)


if __name__ == "__main__":
    import sys
    for n, d in IMAGES.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:]:
            continue
        make(n, d)
        print("wrote", n)
