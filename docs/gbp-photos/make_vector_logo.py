"""Build print-ready vector logos (text converted to outlines, no font needed).

Run from repo root:  python docs/gbp-photos/make_vector_logo.py
Needs: pip install fonttools brotli
Writes docs/gbp-photos/vector/*.svg (then render.mjs --pdf makes the PDFs).
"""
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

HERE = Path(__file__).parent
OUT = HERE / "vector"
INK, VOLT, WHITE, GREY = "#07080b", "#c6ff2e", "#ffffff", "#a1a1aa"

_fonts = {}


def font(weight):
    if weight not in _fonts:
        f = TTFont(HERE / "sg.woff2")
        _fonts[weight] = instantiateVariableFont(f, {"wght": weight})
    return _fonts[weight]


def text_path(s, x, baseline, size, weight, tracking=0.0):
    """Return SVG path data for s, left edge at x, on baseline, size in px."""
    f = font(weight)
    upm = f["head"].unitsPerEm
    cmap, gs, hmtx = f.getBestCmap(), f.getGlyphSet(), f["hmtx"]
    scale = size / upm
    pen = SVGPathPen(gs)
    cx = x
    for ch in s:
        name = cmap[ord(ch)]
        t = TransformPen(pen, (scale, 0, 0, -scale, cx, baseline))
        gs[name].draw(t)
        cx += hmtx[name][0] * scale + tracking * size
    return pen.getCommands()


def width(s, size, weight, tracking=0.0):
    f = font(weight)
    upm, cmap, hmtx = f["head"].unitsPerEm, f.getBestCmap(), f["hmtx"]
    return sum(hmtx[cmap[ord(c)]][0] * size / upm + tracking * size for c in s) - tracking * size


def logo(bg, h_color, accent, name_color, sub_color):
    dy = -40  # whole mark sits a little higher to leave room for the badge
    h_adv = width("H", 440, 700) - 0.04 * 440
    badge_txt, bs, bt = "CERTIFIED HOME INSPECTOR", 22, 0.16
    bw = width(badge_txt, bs, 700, bt) + 2 * 22
    bx, by, bh = 252, 830 + dy, 44
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="1000" height="1000">',
        f'<rect width="1000" height="1000" fill="{bg}"/>' if bg else "",
        f'<polyline points="228,{282+dy} 500,{188+dy} 772,{282+dy}" fill="none" stroke="{accent}" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"/>',
        f'<path fill="{h_color}" d="{text_path("H", 250, 657 + dy, 440, 700)}"/>',
        f'<path fill="{accent}" d="{text_path(".", 250 + h_adv, 657 + dy, 440, 700)}"/>',
        f'<path fill="{name_color}" d="{text_path("HOFFMAN’S", 252, 755 + dy, 60, 700, -0.01)}"/>',
        f'<path fill="{sub_color}" d="{text_path("HOME SERVICES", 254, 800 + dy, 28, 300, 0.24)}"/>',
        f'<rect x="{bx}" y="{by}" width="{bw:.1f}" height="{bh}" rx="{bh/2}" fill="none" stroke="{accent}" stroke-width="2.5"/>',
        f'<path fill="{accent}" d="{text_path(badge_txt, bx + 22, by + bh/2 + bs*0.35, bs, 700, bt)}"/>',
        "</svg>",
    ]
    return "\n".join(p for p in parts if p)


VARIANTS = {
    # full colour, black square: web, GBP, signs on dark
    "hoffmans-logo-color": (INK, WHITE, VOLT, WHITE, GREY),
    # transparent, for dark shirts / truck doors
    "hoffmans-logo-for-dark": (None, WHITE, VOLT, WHITE, WHITE),
    # transparent one-colour black, for paper, forms, light shirts
    "hoffmans-logo-black": (None, INK, INK, INK, INK),
}

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name, colors in VARIANTS.items():
        (OUT / f"{name}.svg").write_text(logo(*colors), encoding="utf-8")
        print("wrote", OUT / f"{name}.svg")
