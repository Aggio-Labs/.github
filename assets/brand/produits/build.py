# build.py - the product banners of Aggio Labs, drawn from the brand kit
#
#   pip install fonttools uharfbuzz
#   python assets/brand/produits/build.py
#
# Writes, for each product of PRODUCTS, its logo and its banner in each language, for a light and
# a dark background, in assets/brand/produits/<product>/svg (transparent, the text as paths: no font
# needed). Never edit those files by hand: change this script and run it again.
#
# A product banner: the mark of the product (the Aggio Labs symbol set in a shape of its own),
# its word right after it (the "cad" of AggioCad), a thin rule, then one short line that says
# what it is ("Plugin .NET AutoCAD") over "by Aggio Labs". One colour for the whole banner.
#
# The mark of AggioCad: an A open at its base, its two legs each folded in two faces, the
# symbol cut out of it (the background shows through), its loop centred on the A; what leaves
# the A is drawn as a thin line along the symbol.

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


# --- The Aggio Labs symbol (as in the brand kit, a 64 x 64 box) --------------------------------
SYMBOL = ['M12 21 C12 7 26 7 32 21 C38 35 52 35 52 21 C52 7 38 7 32 21 C26 35 12 35 12 21 Z',
          'M19.75 10.5 C24 10.5 29 14 32 21 C35 28 40 31.5 44.25 31.5',
          'M52 21 L52 43 C52 53 45 57 35 55']
CROSSING = 'M26.34 13.13 C28.5 14.88 30.5 17.5 32 21 C33.5 24.5 35.5 27.13 37.66 28.88'
STROKE = 8              # its stroke
LOOP = (32, 21, 18)     # centre of its loop and half its height: x-height and baseline of "ag"


def symbol(color, w, box, crossing):
    """The symbol in box (x, y, size), its loop cut where the ribbon crosses (mask crossing)."""
    paths = ('<path d="%s" fill="none" stroke="%s" stroke-width="%g" stroke-linejoin="round" mask="url(#%s)"/>'
             % (SYMBOL[0], color, w, crossing))
    paths += ''.join('<path d="%s" fill="none" stroke="%s" stroke-width="%g" stroke-linecap="round"/>'
                     % (p, color, w) for p in SYMBOL[1:])
    return '<svg x="%g" y="%g" width="%g" height="%g" viewBox="0 0 64 64" overflow="visible">%s</svg>' % (box + box[2:] + (paths,))


def poly(*pts):
    return 'M' + ' L'.join('%g %g' % p for p in pts) + ' Z'


# --- The mark of AggioCad: an open A, 200 x 200 -----------------------------------------------
H, HW, LEG = 200, 95, 40                    # height, half width at the base, width of a leg there
_IX = HW - LEG                              # inner half width at the base
_IY = H - _IX * H / HW                      # where the inner edges meet
LEFT = [(100, 0), (100 - HW, H), (100 - _IX, H), (100, _IY)]
RIGHT = [(100, 0), (100 + HW, H), (100 + _IX, H), (100, _IY)]


def mark_a(pal, s=180, line=1.4, gap=4, r=10):
    """The open A, each leg folded in two faces, the symbol (size s, its loop centred on the A)
    cut out of it; what leaves the A is a line of width line, kept gap away from the A."""
    k = s / 64.0
    box = (100 - LOOP[0] * k, 125 - LOOP[1] * k, s)
    legs = poly(*LEFT) + ' ' + poly(*RIGHT)
    big = 'x="-100" y="-100" width="400" height="400"'
    defs = ('<defs><mask id="crossing" maskUnits="userSpaceOnUse" x="-8" y="-8" width="80" height="80">'
            '<rect x="-8" y="-8" width="80" height="80" fill="#fff"/>'
            '<path d="%s" fill="none" stroke="#000" stroke-width="16"/></mask>' % CROSSING)
    defs += ('<mask id="cut" maskUnits="userSpaceOnUse" %s><rect %s fill="#fff"/>%s</mask>'
             % (big, big, symbol('#000', STROKE, box, 'crossing')))
    defs += ('<mask id="outside" maskUnits="userSpaceOnUse" %s><rect %s fill="#fff"/>'
             '<path d="%s" fill="#000" stroke="#000" stroke-width="%g" stroke-linejoin="round"/></mask></defs>'
             % (big, big, legs, r + 2 * gap))
    L, R = LEFT, RIGHT
    faces = [(poly(L[0], L[1], L[2]), pal['face']), (poly(L[0], L[2], L[3]), pal['dark']),
             (poly(R[0], R[1], R[2]), pal['face']), (poly(R[0], R[2], R[3]), pal['light'])]
    body = '<g mask="url(#cut)">' + ''.join(
        '<path d="%s" fill="%s" stroke="%s" stroke-width="%g" stroke-linejoin="round"/>' % (d, c, c, r)
        for d, c in faces) + '</g>'
    body += '<g mask="url(#outside)">%s</g>' % symbol(pal['face'], line, box, 'crossing')
    return defs + body, (125 - LOOP[2] * k, 125 + LOOP[2] * k)


# --- The products ------------------------------------------------------------------------------
PRODUCTS = {
    'aggiocad': {
        'name': 'AggioCad',
        'word': 'cad',
        'mark': mark_a,
        'themes': {     # clair: on a light background, sombre: on a dark one
            'clair': {'face': '#C4161C', 'dark': '#8C0E13', 'light': '#E0373D', 'text': '#C4161C'},
            'sombre': {'face': '#E8383F', 'dark': '#B0161D', 'light': '#FF6A6F', 'text': '#F2545B'},
        },
        'lines': {
            'en': ('Plugin .NET AutoCAD', 'by Aggio Labs'),
            'fr': ('Extension .NET AutoCAD', 'par Aggio Labs'),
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
    x, y = 130, 300 - 200 * scale
    mark, (top, bottom) = product['mark'](pal)
    body = '<g transform="translate(%g %g) scale(%g)">%s</g>' % (x, y, scale, mark)
    xheight = size * _font(400)[1]['OS/2'].sxHeight / _font(400)[1]['head'].unitsPerEm
    base = y + (top + bottom) / 2 * scale + xheight / 2
    wx = x + 200 * scale + 16
    spacing = -size * 0.03
    body += text(product['word'], wx, base, size, 400, spacing, ink)
    rule = wx + width(product['word'], size, 400, spacing) + 80
    body += '<rect x="%g" y="150" width="2" height="200" fill="%s" opacity="0.35"/>' % (rule, ink)
    tx = rule + 80
    body += text(line, tx, 242.406, 40, 400, -0.4, ink) + text(small, tx, 287.406, 18, 400, 0.72, ink)
    x0, x1 = x - 2, tx + max(width(line, 40, 400, -0.4), width(small, 18, 400, 0.72)) + 2
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%g" height="210" viewBox="%g 147 %g 210">\n'
            '<title>%s — Aggio Labs</title>\n%s\n</svg>\n') % (x1 - x0, x0, x1 - x0, product['name'], body)


def logo(product, theme):
    """The mark alone, the official logo of the product, cropped to what it draws."""
    mark, _ = product['mark'](product['themes'][theme])
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="224" height="236" viewBox="-12 -6 224 236">\n'
            '<title>%s</title>\n%s\n</svg>\n') % (product['name'], mark)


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
