"""Dessine les blasons d'Équipage ajoutés : python -I .pourclaude/blasons.py [planche.png]

Même style que ceux du mod : une seule couleur (gris), dégradé vertical, arête claire en haut à gauche et sombre
en bas à droite. Le jeu teinte la couleur et ajoute le contour.
"""
import math
import os
import sys

from PIL import Image, ImageChops, ImageDraw, ImageFilter

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'config', 'skyzer_beyond', 'crests')
S = 4  # suréchantillonnage


def pts(*p):
    return [(x * S, y * S) for x, y in p]


def box(cx, cy, rx, ry):
    return [(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S]


def bez(*p, n=24):
    """Courbe de Bézier (de Casteljau) en points."""
    out = []
    for i in range(n + 1):
        t, q = i / n, list(p)
        while len(q) > 1:
            q = [((1 - t) * a[0] + t * b[0], (1 - t) * a[1] + t * b[1]) for a, b in zip(q, q[1:])]
        out.append(q[0])
    return out


def poly(d, p, f=255):
    d.polygon(pts(*p), fill=f)


def disc(d, cx, cy, r, f=255):
    d.ellipse(box(cx, cy, r, r), fill=f)


def line(d, p, w, f=255):
    d.line(pts(*p), fill=f, width=w * S, joint='curve')
    for x, y in (p[0], p[-1]):
        disc(d, x, y, w / 2, f)


def star(cx, cy, r1, r2, n, a0=-90):
    return [(cx + (r1 if i % 2 == 0 else r2) * math.cos(math.radians(a0 + i * 180 / n)),
             cy + (r1 if i % 2 == 0 else r2) * math.sin(math.radians(a0 + i * 180 / n))) for i in range(2 * n)]


def gear(d, cx, cy, r, teeth, depth, half):
    disc(d, cx, cy, r - depth)
    for i in range(teeth):
        a = 2 * math.pi * i / teeth
        c, s = math.cos(a), math.sin(a)
        poly(d, [(cx + c * x - s * y, cy + s * x + c * y)
                 for x, y in ((r - depth - 4, -half - 5), (r, -half), (r, half), (r - depth - 4, half + 5))])


# ------------------------------------------------------------------ formes (l'écusson)
def ogive(d):
    poly(d, bez((32, 120), (32, 50), (128, 4)) + bez((128, 4), (224, 50), (224, 120)) + [(224, 250), (32, 250)])


def heart(d):
    poly(d, bez((128, 60), (170, -8), (250, 24), (244, 98)) + bez((244, 98), (238, 160), (160, 214), (128, 252))
         + bez((128, 252), (96, 214), (18, 160), (12, 98)) + bez((12, 98), (6, 24), (86, -8), (128, 60)))


def drop(d):
    poly(d, bez((128, 4), (156, 70), (226, 106), (226, 160)) + bez((226, 160), (226, 282), (30, 282), (30, 160))
         + bez((30, 160), (30, 106), (100, 70), (128, 4)))


def crystal(d):
    poly(d, [(128, 2), (218, 62), (218, 194), (128, 254), (38, 194), (38, 62)])


def cogwheel(d):
    gear(d, 128, 128, 127, 14, 18, 13)


def pennant(d):
    poly(d, [(22, 8), (234, 8), (234, 250), (128, 176), (22, 250)])


def square(d):
    d.rounded_rectangle(box(128, 128, 114, 114), radius=34 * S, fill=255)


def leafshield(d):
    poly(d, bez((128, 2), (250, 60), (262, 196), (128, 254)) + bez((128, 254), (-6, 196), (6, 60), (128, 2)))


def pavise(d):
    poly(d, bez((28, 22), (80, -2), (176, -2), (228, 22)) + [(214, 232)]
         + bez((214, 232), (164, 258), (92, 258), (42, 232)))


def sunburst(d):
    poly(d, star(128, 128, 127, 104, 16))


# ------------------------------------------------------------------ motifs (posés au centre)
def anvil(d):
    poly(d, [(62, 88), (200, 88), (200, 108)] + bez((200, 108), (160, 112), (150, 130), (152, 150))
         + [(180, 172), (180, 190), (76, 190), (76, 172), (104, 150)]
         + bez((104, 150), (104, 128), (62, 128), (40, 96)) + [(62, 96)])


def key(d):
    disc(d, 128, 74, 38)
    disc(d, 128, 74, 17, 0)
    poly(d, [(117, 104), (139, 104), (139, 214), (117, 214)])
    poly(d, [(139, 166), (170, 166), (170, 182), (139, 182)])
    poly(d, [(139, 196), (162, 196), (162, 214), (139, 214)])


def wolf(d):
    poly(d, [(60, 44), (96, 82), (128, 74), (160, 82), (196, 44), (198, 112), (212, 138), (178, 156), (150, 196),
             (128, 208), (106, 196), (78, 156), (44, 138), (58, 112)])
    poly(d, [(84, 118), (114, 130), (92, 136)], 0)
    poly(d, [(172, 118), (142, 130), (164, 136)], 0)
    poly(d, [(112, 176), (144, 176), (128, 192)], 0)


def wing(d):
    poly(d, bez((52, 190), (56, 70), (140, 40), (218, 52)) + bez((218, 52), (186, 72), (184, 98), (198, 118))
         + bez((198, 118), (164, 104), (142, 118), (142, 150)) + bez((142, 150), (118, 130), (92, 146), (92, 180))
         + bez((92, 180), (78, 168), (62, 172), (52, 190)))


def skull(d):
    disc(d, 128, 112, 62)
    d.rounded_rectangle(box(128, 168, 36, 30), radius=12 * S, fill=255)
    for x in (104, 152):
        disc(d, x, 120, 17, 0)
    poly(d, [(128, 138), (118, 158), (138, 158)], 0)
    for x in (114, 128, 142):
        poly(d, [(x - 2, 176), (x + 2, 176), (x + 2, 198), (x - 2, 198)], 0)


def tree(d):
    for x, y, r in ((128, 78, 42), (90, 104, 32), (166, 104, 32), (128, 112, 38)):
        disc(d, x, y, r)
    poly(d, [(116, 130), (140, 130), (146, 190), (168, 206), (88, 206), (110, 190)])


def mountain(d):
    poly(d, [(34, 192), (104, 68), (134, 118), (160, 88), (222, 192)])
    line(d, [(72, 126), (92, 114), (104, 128), (118, 112), (134, 120)], 9, 0)


def anchor(d):
    disc(d, 128, 60, 20)
    disc(d, 128, 60, 9, 0)
    line(d, [(128, 78), (128, 198)], 18)
    line(d, [(94, 102), (162, 102)], 16)
    line(d, bez((64, 144), (70, 214), (186, 214), (192, 144)), 18)
    poly(d, [(44, 158), (66, 122), (86, 160)])
    poly(d, [(212, 158), (190, 122), (170, 160)])


def hammers(d):
    line(d, [(72, 198), (178, 80)], 16)
    line(d, [(184, 198), (86, 90)], 16)
    poly(d, [(52, 88), (86, 56), (118, 88), (102, 104), (90, 92), (76, 106)])
    line(d, bez((138, 62), (184, 52), (204, 100), (202, 128), n=20), 17)


def rocket(d):
    poly(d, bez((128, 40), (172, 74), (164, 140), (156, 170)) + [(100, 170)]
         + bez((100, 170), (92, 140), (84, 74), (128, 40)))
    poly(d, [(100, 130), (66, 184), (102, 174)])
    poly(d, [(156, 130), (190, 184), (154, 174)])
    poly(d, [(108, 178), (148, 178), (128, 218)])
    disc(d, 128, 100, 16, 0)


def planet(d):
    disc(d, 128, 128, 48)
    ring = Image.new('L', d._image.size, 0)
    r = ImageDraw.Draw(ring)
    r.ellipse(box(128, 128, 96, 30), outline=255, width=13 * S)
    r.rectangle([0, 0, 256 * S, 112 * S], fill=0)
    gap = Image.new('L', d._image.size, 0)
    ImageDraw.Draw(gap).ellipse(box(128, 128, 96, 30), outline=255, width=25 * S)
    gap.paste(0, [0, 0, 256 * S, 128 * S])
    img = ImageChops.subtract(d._image, gap)
    d._image.paste(ImageChops.lighter(img, ring.rotate(0)))
    d.arc(box(128, 128, 96, 30), 150, 210, fill=255, width=13 * S)
    d.arc(box(128, 128, 96, 30), -30, 30, fill=255, width=13 * S)


def eye(d):
    poly(d, bez((38, 128), (84, 64), (172, 64), (218, 128)) + bez((218, 128), (172, 192), (84, 192), (38, 128)))
    disc(d, 128, 128, 36, 0)
    disc(d, 128, 128, 18)


def arrows(d):
    for a, b in (((64, 192), (192, 64)), ((192, 192), (64, 64))):
        line(d, [a, b], 11)
        sx = 1 if b[0] > a[0] else -1
        poly(d, [(b[0] + 16 * sx, b[1] - 16), (b[0] - 22 * sx, b[1] - 6), (b[0] + 6 * sx, b[1] + 22)])
        for k in (6, 24):
            x, y = a[0] + k * sx, a[1] - k
            line(d, [(x - 18 * sx, y), (x, y), (x, y + 18)], 8)


def flower(d):
    for i in range(6):
        a = math.radians(60 * i - 90)
        disc(d, 128 + 48 * math.cos(a), 128 + 48 * math.sin(a), 29)
    disc(d, 128, 128, 30, 0)
    disc(d, 128, 128, 18)


def sun(d):
    poly(d, star(128, 128, 92, 54, 12))
    disc(d, 128, 128, 44, 0)
    disc(d, 128, 128, 32)


def lantern(d):
    line(d, bez((104, 74), (104, 30), (152, 30), (152, 74)), 9)
    poly(d, [(90, 70), (166, 70), (178, 88), (78, 88)])
    poly(d, [(88, 92), (168, 92), (160, 178), (96, 178)])
    d.rounded_rectangle(box(128, 134, 20, 30), radius=18 * S, fill=0)
    poly(d, bez((128, 114), (148, 138), (142, 156), (128, 158)) + bez((128, 158), (114, 156), (108, 138), (128, 114)))
    poly(d, [(80, 182), (176, 182), (184, 204), (72, 204)])


SHAPES = (ogive, heart, drop, crystal, cogwheel, pennant, square, leafshield, pavise, sunburst)
PATTERNS = (anvil, key, wolf, wing, skull, tree, mountain, anchor, hammers, rocket, planet, eye, arrows, flower,
            sun, lantern)


def render(draw):
    big = Image.new('L', (256 * S, 256 * S), 0)
    draw(ImageDraw.Draw(big))
    mask = big.resize((256, 256), Image.LANCZOS)
    top, bottom = mask.getbbox()[1], mask.getbbox()[3]
    base = Image.new('L', (256, 256))
    ImageDraw.Draw(base).point((0, 0))
    grad = base.load()
    for y in range(256):
        v = int(152 - 50 * min(max((y - top) / max(bottom - top, 1), 0), 1))
        for x in range(256):
            grad[x, y] = v
    soft = mask.filter(ImageFilter.GaussianBlur(2))
    light = ImageChops.subtract(mask, ImageChops.offset(soft, 5, 5)).point(lambda a: a * 70 // 255)
    shade = ImageChops.subtract(mask, ImageChops.offset(soft, -5, -5)).point(lambda a: a * 50 // 255)
    grey = ImageChops.subtract(ImageChops.add(base, light), shade)
    return Image.merge('RGBA', (grey, grey, grey, mask))


if __name__ == '__main__':
    sheet = Image.new('RGBA', (128 * 8, 128 * 4), (40, 40, 48, 255))
    n = 0
    for folder, items in (('shapes', SHAPES), ('patterns', PATTERNS)):
        os.makedirs(os.path.join(OUT, folder), exist_ok=True)
        for draw in items:
            im = render(draw)
            im.save(os.path.join(OUT, folder, draw.__name__ + '.png'))
            sheet.alpha_composite(im.resize((128, 128), Image.LANCZOS), ((n % 8) * 128, (n // 8) * 128))
            n += 1
    if len(sys.argv) > 1:
        sheet.save(sys.argv[1])
    print(len(SHAPES), 'formes,', len(PATTERNS), 'motifs')
