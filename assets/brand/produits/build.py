# build.py - the product banners of Aggio Labs, drawn from the brand kit
#
#   pip install fonttools uharfbuzz
#   python assets/brand/produits/build.py
#
# Writes, for each product of PRODUCTS, its logo and its banner in each language, for a light and
# a dark background, in assets/brand/produits/<product>/svg (transparent, the text as paths: no font
# needed). Never edit those files by hand: change this script and run it again.
#
# A product banner: the mark of the product (the Aggio Labs symbol made its own),
# its word right after it (the "cad" of AggioCad), a thin rule, then one short line that says
# what it is ("Plugin .NET AutoCAD") over "by Aggio Labs". One colour for the whole banner.
#
# The mark of AggioCad: the "ag" of the symbol as a strip of red paper, folded in facets.
# The mark of Ordito: a planet in its ring, in orange, drawn with the strokes of an icon.

import math
import os
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = os.path.dirname(os.path.abspath(__file__))
BRAND = os.path.dirname(HERE)
FONTS = {400: 'SpaceGrotesk-Regular.ttf', 600: 'SpaceGrotesk-SemiBold.ttf'}

# --- Text as paths (Space Grotesk, shaped with HarfBuzz: kerning as a browser draws it) --------
_fonts = {}


def _font(weight):
    if weight not in _fonts:
        path = os.path.join(BRAND, 'police', FONTS[weight])
        _fonts[weight] = (hb.Font(hb.Face(hb.Blob.from_file_path(path))), TTFont(path))
    return _fonts[weight]


def _shape(text, size, weight, spacing):
    hf, tt = _font(weight)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(hf, buf, {'kern': True, 'liga': True})
    k = size / tt['head'].unitsPerEm
    order = tt.getGlyphOrder()
    glyphs, x = [], 0.0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        glyphs.append((order[info.codepoint], x + pos.x_offset * k, pos.y_offset * k))
        x += pos.x_advance * k + spacing
    return glyphs, x - spacing, k


def width(text, size, weight=400, spacing=0.0):
    return _shape(text, size, weight, spacing)[1]


def text(t, x, y, size, weight, spacing, fill):
    """t as one path, its baseline at y, letter spacing added after each letter like CSS."""
    glyphs, _, k = _shape(t, size, weight, spacing)
    gs = _font(weight)[1].getGlyphSet()
    pen = SVGPathPen(gs, ntos=lambda v: ('%.2f' % v).rstrip('0').rstrip('.'))
    for name, gx, gy in glyphs:
        gs[name].draw(TransformPen(pen, (k, 0, 0, -k, x + gx, y - gy)))
    return '<path aria-label="%s" fill="%s" d="%s"/>' % (t, fill, pen.getCommands())


# --- The mark of AggioCad: the "ag" of the symbol as a strip of folded paper, 200 x 200 -------
# The loop and the tail of the Aggio Labs symbol drawn as one strip: straight runs, the loops
# as hexagons, the strip a little wider or narrower at each fold, the tail ending in a point.
# Each run is folded on its diagonal in two faces (like the legs of the former A mark): the
# face colour and, by turns, the dark and the light one. Where the strip passes under itself,
# it is cut a little around the run that passes over. Drawn in a 64 box, scaled to 200.
FOLDS = [(37, 60), (51, 57), (58, 49), (58, 21), (51, 8), (43, 8), (21, 34), (13, 34), (6, 21),
         (13, 8), (21, 8), (43, 34), (51, 34), (58, 21)]
WIDTHS = [1, 8, 6, 10, 6, 9, 9, 6, 10, 6, 9, 9, 6, 8]  # width of the strip at each fold
LOOP = (8, 34)          # top and bottom of the loop (its middle is the middle of "cad")
GAP = 5                 # cut around the run that passes over
K = 200 / 64.0


def _sub(a, b): return (a[0] - b[0], a[1] - b[1])
def _add(a, b): return (a[0] + b[0], a[1] + b[1])
def _mul(a, k): return (a[0] * k, a[1] * k)


def _unit(a):
    n = (a[0] ** 2 + a[1] ** 2) ** 0.5
    return (a[0] / n, a[1] / n)


def _meet(p1, p2, q1, q2):
    """Where the line p1 p2 meets the line q1 q2."""
    d, e = _sub(p2, p1), _sub(q2, q1)
    den = d[0] * e[1] - d[1] * e[0]
    if abs(den) < 1e-9:
        return p2
    t = ((q1[0] - p1[0]) * e[1] - (q1[1] - p1[1]) * e[0]) / den
    return (p1[0] + d[0] * t, p1[1] + d[1] * t)


def poly(*pts):
    return 'M' + ' L'.join('%.2f %.2f' % p for p in pts) + ' Z'


def strip(pts, ws):
    """The runs of a strip along pts, ws[i] wide at fold i, its edges meeting at each fold:
    for each run, its four corners (left start, left end, right end, right start) and direction."""
    edges = []
    for i in range(len(pts) - 1):
        a, b = pts[i], pts[i + 1]
        d = _unit(_sub(b, a))
        n = (-d[1], d[0])
        edges.append({s: (_add(a, _mul(n, s * ws[i] / 2)), _add(b, _mul(n, s * ws[i + 1] / 2)))
                      for s in (1, -1)})
    runs = []
    for i, e in enumerate(edges):
        side = {}
        for s in (1, -1):
            p, q = e[s]
            if i > 0:
                p = _meet(edges[i - 1][s][0], edges[i - 1][s][1], *e[s])
            if i < len(edges) - 1:
                q = _meet(e[s][0], e[s][1], *edges[i + 1][s])
            side[s] = (p, q)
        runs.append(((side[1][0], side[1][1], side[-1][1], side[-1][0]), _unit(_sub(pts[i + 1], pts[i]))))
    return runs


def mark_origami(pal):
    """The folded ag: (its drawing, the top and bottom of its loop, the box of what it draws),
    in a 200 box."""
    runs = strip(FOLDS, WIDTHS)
    faces = []
    for i, ((l0, l1, r1, r0), d) in enumerate(runs):
        halves = ((l0, l1, r0), (l1, r1, r0)) if i % 2 else ((l0, l1, r1), (l0, r1, r0))
        colors = (pal['face'], pal['dark'] if i % 2 == 0 else pal['light'])
        faces.append(''.join('<path d="%s" fill="%s" stroke="%s" stroke-width="0.25" stroke-linejoin="round"/>'
                             % (poly(*h), c, c) for h, c in zip(halves, colors)))
    over = next(i for i, (q, d) in enumerate(runs) if d[0] > 0.3 and d[1] > 0.3)
    under = [i for i, (q, d) in enumerate(runs) if d[0] < -0.3 and d[1] > 0.3]
    defs = ('<defs><mask id="fold" maskUnits="userSpaceOnUse" x="-30" y="-30" width="130" height="130">'
            '<rect x="-30" y="-30" width="130" height="130" fill="#fff"/>'
            '<path d="%s" fill="#000" stroke="#000" stroke-width="%g" stroke-linejoin="round"/></mask></defs>'
            % (poly(*runs[over][0]), GAP))
    body = ['<g mask="url(#fold)">%s</g>' % f if i in under else f for i, f in enumerate(faces)]
    top = body.pop(over)
    body = body[2:] + body[:2] + [top]   # the tail over the end of the loop, the run over on top
    xs = [p[0] for q, d in runs for p in q]
    ys = [p[1] for q, d in runs for p in q]
    box = tuple(round(v * K) for v in (min(xs) - 0.5, min(ys) - 0.5, max(xs) - min(xs) + 1, max(ys) - min(ys) + 1))
    return (defs + '<g transform="scale(%g)">%s</g>' % (K, ''.join(body)),
            (LOOP[0] * K, LOOP[1] * K), box)


# --- The mark of Ordito: a planet in its ring, 200 x 200 ----------------------------------------
# A circle and a tilted ellipse, drawn as strokes with round ends, like the small icon of Ordito.
# The ring passes behind the planet at the top and in front of it at the bottom: its back half is
# cut where the planet hides it, and the planet is cut a little around its front half.
PLANET = (100, 100, 38)          # centre and radius of the planet
RING = (86, 18, -22)             # half axes of the ring and its tilt, in degrees
STROKE = 11                      # width of every stroke
RING_GAP = 5                     # cut around the ring where it passes in front


def _ellipse(t):
    a, b, tilt = RING
    c, s = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    x, y = a * math.cos(t), b * math.sin(t)
    return (PLANET[0] + x * c - y * s, PLANET[1] + x * s + y * c)


def _arc(t0, t1, n=48):
    """The ring from the angle t0 to t1, as a polyline."""
    return 'M' + ' L'.join('%.2f %.2f' % _ellipse(t0 + (t1 - t0) * i / n) for i in range(n + 1))


def mark_planet(pal):
    """The planet in its ring: (its drawing, the top and bottom of the planet, the box of what it
    draws), in a 200 box."""
    cx, cy, r = PLANET
    ink = pal['face']
    stroke = 'fill="none" stroke="%s" stroke-width="%g" stroke-linecap="round"' % (ink, STROKE)
    back, front = _arc(math.pi, 2 * math.pi), _arc(0, math.pi)
    defs = ('<defs><mask id="behind" maskUnits="userSpaceOnUse" x="0" y="0" width="200" height="200">'
            '<rect width="200" height="200" fill="#fff"/><circle cx="%g" cy="%g" r="%g" fill="#000"/></mask>'
            '<mask id="before" maskUnits="userSpaceOnUse" x="0" y="0" width="200" height="200">'
            '<rect width="200" height="200" fill="#fff"/><path d="%s" fill="none" stroke="#000" stroke-width="%g"/>'
            '</mask></defs>' % (cx, cy, r + STROKE / 2 + RING_GAP, front, STROKE + 2 * RING_GAP))
    body = ('<path d="%s" %s mask="url(#behind)"/>' % (back, stroke)
            + '<circle cx="%g" cy="%g" r="%g" %s mask="url(#before)"/>' % (cx, cy, r, stroke)
            + '<path d="%s" %s/>' % (front, stroke))
    pts = [_ellipse(2 * math.pi * i / 360) for i in range(360)]
    xs = [p[0] for p in pts] + [cx - r, cx + r]
    ys = [p[1] for p in pts] + [cy - r, cy + r]
    h = STROKE / 2 + 1
    box = tuple(round(v) for v in (min(xs) - h, min(ys) - h, max(xs) - min(xs) + 2 * h, max(ys) - min(ys) + 2 * h))
    return defs + body, (cy - r - STROKE / 2, cy + r + STROKE / 2), box


# --- The products ------------------------------------------------------------------------------
PRODUCTS = {
    'aggiocad': {
        'name': 'AggioCad',
        'word': 'cad',
        'mark': mark_origami,
        'themes': {     # clair: on a light background, sombre: on a dark one
            'clair': {'face': '#C4161C', 'dark': '#8C0E13', 'light': '#E0373D', 'text': '#C4161C'},
            'sombre': {'face': '#E8383F', 'dark': '#B0161D', 'light': '#FF6A6F', 'text': '#F2545B'},
        },
        'lines': {
            'en': ('Plugin .NET AutoCAD', 'by Aggio Labs'),
            'fr': ('Extension .NET AutoCAD', 'par Aggio Labs'),
        },
    },
    'ordito': {
        'name': 'Ordito',
        'word': 'ordito',
        'mark': mark_planet,
        'themes': {
            'clair': {'face': '#D9622B', 'text': '#D9622B'},
            'sombre': {'face': '#F0875A', 'text': '#F0875A'},
        },
        'lines': {
            'en': ('Drawing and BIM, with Git and AI', 'by Aggio Labs'),
            'fr': ('Dessin et BIM, avec Git et IA', 'par Aggio Labs'),
        },
    },
}


def banner(product, theme, lang, scale=0.72, size=105):
    """The banner: the mark, the word (its x-height and middle those of the loop of the symbol),
    a rule, the line and the small line; cropped to what it draws, like the transparent banners
    of the brand kit."""
    pal = product['themes'][theme]
    ink = pal['text']
    line, small = product['lines'][lang]
    mark, (top, bottom), box = product['mark'](pal)
    x, y = 130 - box[0] * scale, 246 - (top + bottom) / 2 * scale   # the middle of the loop at 246
    body = '<g transform="translate(%g %g) scale(%g)">%s</g>' % (x, y, scale, mark)
    xheight = size * _font(400)[1]['OS/2'].sxHeight / _font(400)[1]['head'].unitsPerEm
    base = y + (top + bottom) / 2 * scale + xheight / 2
    wx = x + (box[0] + box[2]) * scale + 16
    spacing = -size * 0.03
    body += text(product['word'], wx, base, size, 400, spacing, ink)
    rule = wx + width(product['word'], size, 400, spacing) + 80
    body += '<rect x="%g" y="150" width="2" height="200" fill="%s" opacity="0.35"/>' % (rule, ink)
    tx = rule + 80
    body += text(line, tx, 242.406, 40, 400, -0.4, ink) + text(small, tx, 287.406, 18, 400, 0.72, ink)
    x0, x1 = 128, tx + max(width(line, 40, 400, -0.4), width(small, 18, 400, 0.72)) + 2
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%g" height="210" viewBox="%g 147 %g 210">\n'
            '<title>%s — Aggio Labs</title>\n%s\n</svg>\n') % (x1 - x0, x0, x1 - x0, product['name'], body)


def logo(product, theme):
    """The mark alone, the official logo of the product, cropped to what it draws."""
    mark, _, box = product['mark'](product['themes'][theme])
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%g" height="%g" viewBox="%g %g %g %g">\n'
            '<title>%s</title>\n%s\n</svg>\n') % ((box[2], box[3]) + box + (product['name'], mark))


def main():
    for key, product in PRODUCTS.items():
        folder = os.path.join(HERE, key, 'svg')
        os.makedirs(folder, exist_ok=True)
        files = {'%s_logo_%s.svg' % (key, theme): logo(product, theme) for theme in product['themes']}
        for lang in product['lines']:
            for theme in product['themes']:
                files['%s_banniere_%s_%s.svg' % (key, lang, theme)] = banner(product, theme, lang)
        for name, svg in files.items():
            with open(os.path.join(folder, name), 'w', encoding='utf-8', newline='\n') as f:
                f.write(svg)
            print(os.path.join(key, 'svg', name))


if __name__ == '__main__':
    main()
