"""Build interior.html and cover.html (then printed to PDF by print.js).

Units: 1 SVG unit = 0.01 inch. Interior page = 850 x 1100 (8.5 x 11 in).
"""
import math
import os
import random

from art import Canvas, C, E, P, R, heart_d, scallop_d, star_d, waves_d
from art2 import ANIMALS, draw_animal
import art

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "build")
FONT = os.path.abspath(os.path.join(HERE, "..", "fonts", "Fredoka.ttf"))

TITLE = "Cute Animals Coloring Book"
SUBTITLE = "Fun and Easy Coloring for Kids Ages 4–8"
AUTHOR = "Zayan Design"

# KDP cover maths: 64 pages, B&W interior, white paper -> 0.002252 in per page
PAGES = 64
SPINE_IN = PAGES * 0.002252          # 0.144128 in
BLEED_IN = 0.125
TRIM_W, TRIM_H = 8.5, 11.0
COVER_W_IN = BLEED_IN + TRIM_W + SPINE_IN + TRIM_W + BLEED_IN   # 17.394128
COVER_H_IN = BLEED_IN + TRIM_H + BLEED_IN                        # 11.25

INK = "#000"

from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

_FONTS = {}


def text_d(text, x, y, size, anchor="middle", weight=600, ls=0):
    """Return SVG path data for text, converted to outlines (no font needed in the PDF)."""
    if weight not in _FONTS:
        _FONTS[weight] = TTFont(FONT[:-4] + f"-{weight}.ttf")
    font = _FONTS[weight]
    gs = font.getGlyphSet()
    cmap = font.getBestCmap()
    upm = font["head"].unitsPerEm
    k = size / upm
    names = [cmap[ord(ch)] for ch in text]
    width = sum(gs[n].width * k for n in names) + ls * (len(names) - 1)
    cx = x - width / 2 if anchor == "middle" else x
    pen = SVGPathPen(gs)
    for n in names:
        gs[n].draw(TransformPen(pen, (k, 0, 0, -k, cx, y)))
        cx += gs[n].width * k + ls
    return pen.getCommands()



# ---------------- decorations (page units) ----------------

def deco(c, kind, x, y, s=1.0, fill="white"):
    sw = c.SW
    if kind == "star":
        c.draw(P(star_d(x, y, 30 * s, 15 * s)), fill, sw)
    elif kind == "heart":
        c.draw(P(heart_d(x, y, 56 * s)), fill, sw)
    elif kind == "cloud":
        c.union([C(x - 38 * s, y + 8 * s, 28 * s), C(x, y - 8 * s, 40 * s), C(x + 40 * s, y + 6 * s, 30 * s),
                 R(x - 66 * s, y + 4 * s, 136 * s, 32 * s, 16 * s)], fill, sw)
    elif kind == "flower":
        for k in range(5):
            a = math.radians(k * 72 - 90)
            c.draw(C(x + 17 * s * math.cos(a), y + 17 * s * math.sin(a), 13 * s), fill, sw)
        c.draw(C(x, y, 10 * s), fill, sw)
    elif kind == "sparkle":
        r, q = 22 * s, 5 * s
        c.draw(P(f"M{x},{y-r} Q{x+q},{y-q} {x+r},{y} Q{x+q},{y+q} {x},{y+r} Q{x-q},{y+q} {x-r},{y} Q{x-q},{y-q} {x},{y-r}Z"), fill, sw)
    elif kind == "bubble":
        c.draw(C(x, y, 18 * s), fill, sw)
        c.line(f"M{x-9*s},{y-4*s} Q{x-7*s},{y-9*s} {x-2*s},{y-11*s}", sw * 0.7)
    elif kind == "moon":
        c.draw(P(f"M{x+10*s},{y-40*s} A40,40 0 1 0 {x+10*s},{y+40*s} A30,30 0 1 1 {x+10*s},{y-40*s}Z".replace("A40,40", f"A{40*s},{40*s}").replace("A30,30", f"A{30*s},{30*s}")), fill, sw)
    elif kind == "sun":
        for k in range(8):
            a = math.radians(k * 45)
            c.line(f"M{x+44*s*math.cos(a):.1f},{y+44*s*math.sin(a):.1f} L{x+60*s*math.cos(a):.1f},{y+60*s*math.sin(a):.1f}", sw)
        c.draw(C(x, y, 32 * s), fill, sw)
    elif kind == "snow":
        for k in range(3):
            a = math.radians(k * 60 + 90)
            dx, dy = 20 * s * math.cos(a), 20 * s * math.sin(a)
            c.line(f"M{x-dx:.1f},{y-dy:.1f} L{x+dx:.1f},{y+dy:.1f}", sw * 0.8)
        c.draw(C(x, y, 5 * s), fill, sw * 0.6)
    elif kind == "cactus":
        c.union([R(x - 16 * s, y - 60 * s, 32 * s, 110 * s, 16 * s)], fill, sw)
        c.tube(f"M{x-14*s},{y} L{x-34*s},{y} L{x-34*s},{y-26*s}", 18 * s, fill, sw)
        c.tube(f"M{x+14*s},{y-14*s} L{x+32*s},{y-14*s} L{x+32*s},{y-40*s}", 18 * s, fill, sw)
        c.fill(R(x - 14 * s, y - 58 * s, 28 * s, 106 * s, 14 * s), fill)
    elif kind == "leafsprig":
        c.line(f"M{x},{y+30*s} Q{x+5*s},{y} {x},{y-30*s}", sw)
        for k, (dx, dy, r) in enumerate(((-16, 0, -40), (16, -12, 40), (-14, -26, -40))):
            c.draw(E(x + dx * s, y + dy * s, 9 * s, 18 * s, r), fill, sw)


DEFAULT_SETS = [
    [("cloud", 150, 140, 1.0), ("star", 715, 120, 1.0), ("sparkle", 770, 200, 0.8), ("heart", 95, 270, 0.6)],
    [("cloud", 700, 140, 1.0), ("star", 120, 120, 1.0), ("heart", 760, 250, 0.6), ("sparkle", 90, 220, 0.8)],
    [("heart", 120, 130, 0.9), ("cloud", 700, 130, 0.9), ("star", 760, 250, 0.7), ("sparkle", 90, 250, 0.8)],
    [("star", 130, 130, 1.1), ("cloud", 690, 145, 1.0), ("heart", 85, 260, 0.6), ("star", 770, 260, 0.6)],
]

SPECIAL = {
    "Owl": [("moon", 130, 150, 1.1), ("star", 730, 120, 0.9), ("star", 780, 230, 0.6), ("sparkle", 90, 270, 0.8)],
    "Penguin": [("snow", 120, 130, 1.4), ("snow", 740, 140, 1.4), ("snow", 90, 330, 1.0), ("snow", 770, 330, 1.0), ("snow", 95, 560, 1.1), ("snow", 760, 560, 1.1)],
    "Baby Camel": [("sun", 720, 150, 1.0), ("cactus", 110, 690, 0.9), ("cloud", 140, 140, 0.8)],
    "Dolphin": [("sun", 720, 140, 0.9), ("cloud", 160, 140, 0.8)],
    "Octopus": [("bubble", 120, 150, 1.2), ("bubble", 160, 240, 0.8), ("bubble", 740, 130, 1.0), ("star", 760, 330, 0.8), ("star", 95, 400, 0.7)],
    "Turtle": [("sun", 720, 150, 0.9), ("cloud", 160, 160, 1.0), ("flower", 120, 720, 0.9), ("flower", 735, 720, 0.9)],
    "Butterfly": [("flower", 110, 140, 1.0), ("flower", 740, 140, 1.0), ("sparkle", 90, 240, 0.8), ("sparkle", 770, 240, 0.8)],
    "Duckling": [("sun", 720, 140, 0.9), ("cloud", 150, 150, 0.9)],
    "Hippopotamus": [("cloud", 150, 140, 0.9), ("sun", 720, 140, 0.9)],
    "Bear": [("cloud", 150, 140, 1.0), ("heart", 95, 270, 0.6), ("flower", 760, 330, 0.8)],
    "Kitten": [("cloud", 690, 140, 1.0), ("star", 130, 130, 1.0), ("heart", 765, 270, 0.6), ("sparkle", 95, 250, 0.8)],
    "Squirrel": [("leafsprig", 120, 160, 1.4), ("cloud", 700, 130, 0.8), ("star", 110, 300, 0.6)],
}

BOTTOM = [("flower", 110, 910, 0.9), ("flower", 740, 910, 0.9)]


def frame(c):
    c.draw(R(50, 50, 750, 1000, 42), "none", 4)
    c.draw(R(62, 62, 726, 976, 34), "none", 1.6)


def banner(c, name, y=905):
    sw = 4.5
    for sx in (-1, 1):
        x0 = 425 + sx * 225
        c.draw(P(f"M{x0},{y-30} L{x0+sx*70},{y-30} L{x0+sx*48},{y+5} L{x0+sx*70},{y+40} L{x0},{y+40}Z"), "white", sw)
    c.draw(R(195, y - 52, 460, 100, 30), "white", sw)
    size = 60 if len(name) <= 10 else 52 if len(name) <= 12 else 46
    c.out.append(f'<path d="{text_d(name, 425, y + size * 0.36, size, ls=2)}" fill="#fff" stroke="#000" stroke-width="3" stroke-linejoin="round"/>')


def grass(c, x, y, s=1.0):
    for dx, h, lean in ((-14, 30, -10), (-4, 44, -3), (8, 38, 6), (18, 26, 12)):
        c.line(f"M{x+dx*s:.1f},{y} Q{x+(dx+lean*0.3)*s:.1f},{y-h*0.6*s:.1f} {x+(dx+lean)*s:.1f},{y-h*s:.1f}", 3.6)


def stone(c, x, y, s=1.0):
    c.draw(P(f"M{x-34*s},{y} C{x-34*s},{y-26*s} {x-6*s},{y-30*s} {x+8*s},{y-22*s} C{x+30*s},{y-26*s} {x+38*s},{y-8*s} {x+36*s},{y} Z"), "white", 4)
    c.draw(E(x + 26 * s, y - 2 * s, 16 * s, 10 * s), "white", 3.5)


def bush(c, x, y, s=1.0):
    c.union([C(x - 40 * s, y - 20 * s, 34 * s), C(x, y - 40 * s, 42 * s), C(x + 42 * s, y - 22 * s, 32 * s),
             R(x - 74 * s, y - 24 * s, 148 * s, 24 * s, 4)], "white", 4)
    c.line(f"M{x-74*s:.0f},{y} L{x+74*s:.0f},{y}", 4)


def tree(c):
    c.tube("M120,1100 C125,900 105,700 130,420", 70, "white", 4.5)
    c.union([C(70, 330, 95), C(170, 250, 100), C(250, 330, 80), C(140, 400, 80)], "white", 4.5)
    for (x, y, r) in ((90, 300, -30), (190, 240, 20), (230, 330, 40), (130, 380, -10)):
        c.line(f"M{x-18},{y+10} Q{x},{y-10} {x+20},{y-4}", 3.2)


def sky(c, i, sun=False):
    sets = [((150, 135, 1.0), (680, 115, 0.75)), ((690, 130, 1.0), (165, 110, 0.7)),
            ((420, 110, 0.9), (720, 170, 0.6)), ((160, 120, 0.85), (560, 100, 0.65))]
    for x, y, sc in sets[i % len(sets)]:
        deco(c, "cloud", x, y, sc)
    if sun:
        deco(c, "sun", 730, 130, 0.9)


def meadow(c, i, bushes=True):
    rnd = random.Random(i * 13 + 5)
    if bushes and i % 3 == 0:
        bush(c, 120, 870, 0.9)
    if bushes and i % 3 == 1:
        bush(c, 735, 880, 0.8)
    spots = [(100, 900), (760, 915), (230, 1000), (610, 1010), (420, 1015)]
    if bushes and i % 3 == 0:
        spots[0] = (250, 905)
    if bushes and i % 3 == 1:
        spots[1] = (600, 915)
    for x, y in spots:
        grass(c, x + rnd.uniform(-15, 15), y, rnd.uniform(0.9, 1.25))
    stone(c, 690, 990, 1.0)
    stone(c, 150, 985, 0.8)


SCENES = {
    "Baby Giraffe": "tree", "Bunny": "meadow", "Hippopotamus": "water", "Duckling": "water", "Dolphin": "water",
    "Octopus": "sea", "Owl": "night", "Penguin": "snow", "Baby Camel": "desert", "Butterfly": "flowers",
    "Turtle": "meadow", "Chick": "farm", "Cow": "farm", "Sheep": "farm", "Pony": "farm",
}


def fence(c, x0, x1, y=820):
    for x in range(x0, x1 + 1, 70):
        c.draw(P(f"M{x-14},{y+130} L{x-14},{y} L{x},{y-18} L{x+14},{y} L{x+14},{y+130}Z"), "white", 4)
    c.draw(R(x0 - 30, y + 25, x1 - x0 + 60, 22, 4), "white", 4)
    c.draw(R(x0 - 30, y + 80, x1 - x0 + 60, 22, 4), "white", 4)


def coloring_page(i, name, fn):
    c = Canvas({"line": INK, "ink": INK}, sw=4.5, dw=3.5)
    kind = SCENES.get(name, "meadow")
    c.clip_begin(R(47, 47, 756, 1006, 40))
    # background
    if kind == "tree":
        tree(c)
        deco(c, "cloud", 650, 120, 0.85)
    elif kind == "night":
        deco(c, "moon", 140, 150, 1.1)
        for x, y, s in ((720, 120, 0.9), (780, 240, 0.6), (300, 110, 0.55), (90, 330, 0.6), (600, 90, 0.5)):
            deco(c, "star", x, y, s)
    elif kind == "snow":
        c.draw(P("M-20,900 C200,840 600,860 900,880 L900,1100 L-20,1100Z"), "white", 4.5)
        for x, y, s in ((120, 130, 1.4), (740, 140, 1.4), (90, 360, 1.0), (770, 360, 1.0), (100, 620, 1.1),
                        (750, 620, 1.1), (420, 100, 1.0), (250, 990, 1.0), (620, 1000, 1.0)):
            deco(c, "snow", x, y, s)
    elif kind == "desert":
        deco(c, "sun", 720, 140, 1.0)
        deco(c, "cloud", 160, 130, 0.8)
        c.line("M-20,940 C150,890 300,900 420,950 C550,900 700,890 900,940", 4)
        deco(c, "cactus", 110, 840, 1.0)
        deco(c, "cactus", 760, 990, 0.7)
    elif kind == "sea":
        for x in (95, 760):
            c.tube(f"M{x},1100 C{x-30},1000 {x+30},930 {x},850 C{x-25},790 {x+20},740 {x},690", 34, "white", 4)
        c.draw(P("M-20,960 C200,930 600,940 900,960 L900,1100 L-20,1100Z"), "white", 4.5)
        deco(c, "star", 640, 1010, 0.9)
        c.draw(P("M220,1010 Q250,970 280,1010Z"), "white", 4)
        for x, y, s in ((120, 150, 1.2), (170, 240, 0.8), (730, 130, 1.0), (690, 220, 0.6)):
            deco(c, "bubble", x, y, s)
    elif kind == "water":
        sky(c, i, sun=True)
    elif kind == "flowers":
        sky(c, i)
        for x, h, col in ((110, 170, 0), (230, 120, 1), (620, 130, 0), (750, 180, 1)):
            c.line(f"M{x},1060 Q{x+12},{1000-h/2} {x},{960-h}", 4)
            c.draw(E(x + 18, 1000 - h / 2, 22, 10, -30), "white", 3.5)
            deco(c, "flower", x, 950 - h, 1.2)
        for x in (330, 480):
            grass(c, x, 1010, 1.2)
    elif kind == "farm":
        sky(c, i, sun=(i % 2 == 0))
        fence(c, 70, 210 if name != "Chick" else 280, 760)
        meadow(c, i, bushes=False)
    else:
        sky(c, i, sun=(i % 4 == 2))
        meadow(c, i, bushes=name not in ("Bunny",))
    c.out.append(f'<g transform="translate(70 175) scale(0.72)">{draw_animal(fn)}</g>')
    c.clip_end()
    c.draw(R(45, 45, 760, 1010, 40), "none", 5)
    return c.svg()


def hollow(text, x, y, size, sw=4, anchor="middle", weight=600, ls=2):
    return f'<path d="{text_d(text, x, y, size, anchor, weight, ls)}" fill="#fff" stroke="#000" stroke-width="{sw}" stroke-linejoin="round"/>'


def solid(text, x, y, size, anchor="middle", weight=500, fill="#000", ls=0, style=""):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Fredoka" font-weight="{weight}" '
            f'font-size="{size}" fill="{fill}" letter-spacing="{ls}" {style}>{text}</text>')


def title_page():
    c = Canvas({"line": INK, "ink": INK}, sw=4.5, dw=3.5)
    frame(c)
    for k, x, y, s in [("cloud", 160, 150, 1.0), ("cloud", 690, 150, 1.0), ("star", 425, 120, 0.9),
                       ("heart", 110, 560, 0.6), ("heart", 740, 560, 0.6), ("sparkle", 290, 110, 0.7), ("sparkle", 560, 110, 0.7),
                       ("flower", 110, 990, 0.8), ("flower", 740, 990, 0.8)]:
        deco(c, k, x, y, s)
    c.out.append(hollow("Cute Animals", 425, 300, 104, 5))
    c.out.append(hollow("Coloring Book", 425, 420, 92, 5))
    c.out.append(solid(SUBTITLE, 425, 495, 30, weight=500))
    order = [("Baby Giraffe", 330, 520, 0.30), ("Baby Lion", 140, 640, 0.30), ("Baby Elephant", 455, 640, 0.30),
             ("Panda", 250, 720, 0.27), ("Bunny", 480, 712, 0.27)]
    fns = dict(ANIMALS)
    for n, x, y, s in order:
        c.out.append(f'<g transform="translate({x} {y}) scale({s})">{draw_animal(fns[n], sw=14, dw=10)}</g>')
    c.out.append(solid(AUTHOR, 425, 1010, 34, weight=600, ls=1))
    return c.svg()


def copyright_page():
    lines = [
        (TITLE, 30, 600), (SUBTITLE, 20, 400), ("", 14, 400),
        (f"Copyright © 2026 {AUTHOR}. All rights reserved.", 18, 400), ("", 14, 400),
        ("No part of this book may be reproduced, stored or transmitted in any form", 15, 400),
        ("or by any means without written permission from the publisher, except", 15, 400),
        ("for brief quotations in a review. Coloring pages may be copied for", 15, 400),
        ("the purchaser’s personal, non-commercial use only.", 15, 400), ("", 14, 400),
        (f"All illustrations and design by {AUTHOR}.", 15, 400),
        ("First Edition", 15, 400), ("", 14, 400),
        ("Coloring tip for grown-ups: slip a sheet of paper behind the page", 15, 400),
        ("you are coloring to protect the next illustration.", 15, 400),
    ]
    out = []
    y = 640
    for t, s, w in lines:
        if t:
            out.append(solid(t, 425, y, s, weight=w))
        y += s * 1.75
    c = Canvas({"line": INK, "ink": INK}, sw=3.5, dw=3)
    deco(c, "heart", 425, 560, 0.7)
    return c.svg() + "\n".join(out)


def belongs_page():
    c = Canvas({"line": INK, "ink": INK}, sw=4.5, dw=3.5)
    frame(c)
    c.draw(P(scallop_d(425, 625, 330, 220, 26, 1.12)), "white", 4.5)
    c.out.append(hollow("This Book", 425, 245, 92, 5))
    c.out.append(hollow("Belongs To", 425, 355, 92, 5))
    for k, x, y, s in [("star", 120, 130, 1.0), ("star", 730, 130, 1.0), ("heart", 425, 990, 0.8),
                       ("sparkle", 170, 230, 0.8), ("sparkle", 680, 230, 0.8)]:
        deco(c, k, x, y, s)
    c.line("M200,600 L650,600", 4)
    c.line("M200,700 L650,700", 4)
    c.out.append(solid("my name", 425, 640, 22, weight=500, fill="#000"))
    c.out.append(solid("my age", 425, 740, 22, weight=500))
    fns = dict(ANIMALS)
    c.out.append(f'<g transform="translate(80 855) scale(0.19)">{draw_animal(fns["Bunny"], sw=16, dw=11)}</g>')
    c.out.append(f'<g transform="translate(580 855) scale(0.19)">{draw_animal(fns["Kitten"], sw=16, dw=11)}</g>')
    return c.svg()


def page(svg_inner):
    return (f'<div class="pg"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 1100" width="8.5in" height="11in">'
            f'{svg_inner}</svg></div>')


CSS_FONT = "".join(f"@font-face{{font-family:'Fredoka';src:url('file://{FONT[:-4]}-{w}.ttf') format('truetype');font-weight:{w};}}" for w in (500, 600, 700))


def build_interior():
    pages = [page(title_page()), page(copyright_page()), page(belongs_page()), page("")]
    for i, (name, fn) in enumerate(ANIMALS):
        pages.append(page(coloring_page(i, name, fn)))
        pages.append(page(""))
    assert len(pages) == PAGES, len(pages)
    html = (f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS_FONT}"
            "@page{size:8.5in 11in;margin:0} html,body{margin:0;padding:0;background:#fff}"
            ".pg{width:8.5in;height:11in;overflow:hidden;page-break-after:always;break-after:page} .pg:last-child{page-break-after:auto;break-after:auto}"
            "svg{display:block}</style></head><body>" + "".join(pages) + "</body></html>")
    open(os.path.join(OUT, "interior.html"), "w").write(html)


# ---------------- cover ----------------

BASE = {"line": "#3b2d3f", "ink": "#3b2d3f", "pink": "#ffb6c9", "mouthc": "#d9577a", "tongue": "#ff9db4",
        "white": "#fff", "light": "#fff6e6", "leaf": "#93d67f", "hoof": "#8a6a5a", "water": "#9fdcf5"}
PAL = {
    "Baby Lion": {"body": "#ffd36e", "light": "#fff1cf", "dark": "#f59e4c"},
    "Baby Elephant": {"body": "#b8c9ec", "light": "#e7eefb", "pink": "#ffc4d6"},
    "Baby Giraffe": {"body": "#ffdc7a", "light": "#fff2cf", "dark": "#f3a25b", "hoof": "#a87551"},
    "Panda": {"body": "#ffffff", "light": "#ffffff", "dark": "#4b4459"},
    "Bunny": {"body": "#fbf3ff", "light": "#ffffff", "extra": "#ff9f45"},
    "Koala": {"body": "#c4c4d4", "light": "#f3f0fa"},
    "Owl": {"body": "#c9a3e8", "light": "#fff3dc", "extra": "#ffb14e", "branch": "#b98a66"},
    "Penguin": {"body": "#5d6d8e", "dark": "#5d6d8e", "light": "#ffffff", "extra": "#ffb14e", "extra2": "#ff7f9e"},
    "Fox": {"body": "#ffa45c", "light": "#fff7ee", "dark": "#7c5a4c"},
}


def pal(name):
    p = dict(BASE)
    p.update(PAL.get(name, {}))
    return p


def color_animal(name, x, y, s):
    fns = dict(ANIMALS)
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">{draw_animal(fns[name], pal(name), sw=11, dw=8)}</g>'


def title_text(text, x, y, size, colors):
    """Multicolour bubble title, converted to outlines: dark outer ring, white ring, coloured letters."""
    out_dark, out_white, out_fill = [], [], []
    if 700 not in _FONTS:
        text_d("a", 0, 0, 10, weight=700)
    font = _FONTS[700]
    gs, cmap, k = font.getGlyphSet(), font.getBestCmap(), size / font["head"].unitsPerEm
    ls = 3
    names = [cmap[ord(ch)] for ch in text]
    width = sum(gs[n].width * k for n in names) + ls * (len(names) - 1)
    cx = x - width / 2
    ci = 0
    for ch, n in zip(text, names):
        pen = SVGPathPen(gs)
        gs[n].draw(TransformPen(pen, (k, 0, 0, -k, cx, y)))
        d = pen.getCommands()
        cx += gs[n].width * k + ls
        if not d:
            continue
        out_dark.append(f'<path d="{d}" fill="#3b2d3f" stroke="#3b2d3f" stroke-width="{size*0.2:.1f}" stroke-linejoin="round"/>')
        out_white.append(f'<path d="{d}" fill="#fff" stroke="#fff" stroke-width="{size*0.09:.1f}" stroke-linejoin="round"/>')
        out_fill.append(f'<path d="{d}" fill="{colors[ci % len(colors)]}"/>')
        ci += 1
    return "".join(out_dark + out_white + out_fill)


def build_cover():
    W = COVER_W_IN * 100
    H = COVER_H_IN * 100
    b = BLEED_IN * 100
    spine_x = b + 850
    fx = spine_x + SPINE_IN * 100   # front trim left
    rnd = random.Random(7)
    out = []
    out.append('<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'
               '<stop offset="0" stop-color="#cdeefd"/><stop offset="0.55" stop-color="#e9e0ff"/><stop offset="1" stop-color="#ffe0ec"/></linearGradient>'
               '<linearGradient id="hill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfeab0"/><stop offset="1" stop-color="#9edb8e"/></linearGradient></defs>')
    out.append(f'<rect x="0" y="0" width="{W:.3f}" height="{H}" fill="url(#sky)"/>')
    # soft polka dots across the whole wrap
    for _ in range(70):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rnd.uniform(6, 14):.1f}" fill="#ffffff" opacity="0.45"/>')
    # front hill
    out.append(f'<path d="M{fx-20},{H-260} C{fx+200},{H-360} {fx+600},{H-330} {W+5},{H-280} L{W+5},{H+5} L{fx-20},{H+5}Z" fill="url(#hill)"/>')
    # back hill
    out.append(f'<path d="M-5,{H-150} C220,{H-220} 600,{H-270} {spine_x+20},{H-262} L{spine_x+20},{H+5} L-5,{H+5}Z" fill="url(#hill)"/>')

    deco_c = Canvas(dict(BASE), sw=4, dw=3.2)
    front_deco = [("cloud", 110, 120, 1.0, "#ffffff"), ("cloud", 760, 110, 0.9, "#ffffff"), ("star", 430, 60, 0.8, "#ffe27a"),
                  ("star", 60, 470, 0.7, "#ffe27a"), ("star", 795, 470, 0.7, "#ffd0e0"), ("heart", 800, 600, 0.6, "#ff9fbd"),
                  ("heart", 55, 620, 0.6, "#ffb3cf"), ("sparkle", 270, 70, 0.7, "#ffffff"), ("sparkle", 600, 62, 0.7, "#ffffff"),
                  ("flower", 70, 1000, 0.9, "#ffd36e"), ("flower", 790, 1000, 0.9, "#ff9fbd"), ("flower", 140, 1060, 0.7, "#c9a3e8"),
                  ("flower", 720, 1065, 0.7, "#9fdcf5")]
    for k, x, y, s, col in front_deco:
        deco(deco_c, k, fx + x, b + y, s, col)
    back_deco = [("cloud", 120, 90, 0.9, "#ffffff"), ("cloud", 730, 100, 0.8, "#ffffff"), ("star", 60, 360, 0.6, "#ffe27a"),
                 ("heart", 800, 360, 0.55, "#ff9fbd"), ("sparkle", 430, 50, 0.6, "#ffffff"),
                 ("flower", 430, 1040, 0.7, "#ffd36e")]
    for k, x, y, s, col in back_deco:
        deco(deco_c, k, b + x, b + y, s, col)
    out.append(deco_c.svg())

    # ---- front cover ----
    cx = fx + 425
    out.append(title_text("Cute Animals", cx, b + 205, 108, ["#ff7aa2", "#ffa53f", "#ffcf3f", "#5fc98a", "#4fb3f0", "#a07af0"]))
    out.append(title_text("Coloring Book", cx, b + 330, 100, ["#4fb3f0", "#a07af0", "#ff7aa2", "#ffa53f", "#5fc98a", "#ffcf3f"]))
    # subtitle ribbon
    ry = b + 420
    for sx in (-1, 1):
        x0 = cx + sx * 330
        out.append(f'<path d="M{x0},{ry-22} L{x0+sx*60},{ry-22} L{x0+sx*40},{ry+10} L{x0+sx*60},{ry+42} L{x0},{ry+42}Z" '
                   f'fill="#ff8fb0" stroke="#3b2d3f" stroke-width="4" stroke-linejoin="round"/>')
    out.append(f'<rect x="{cx-345}" y="{ry-36}" width="690" height="70" rx="22" fill="#ffb3c9" stroke="#3b2d3f" stroke-width="4"/>')
    out.append(f'<text x="{cx}" y="{ry+11}" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="33" fill="#3b2d3f">{SUBTITLE}</text>')
    # animals
    out.append(color_animal("Baby Giraffe", fx + 255, b + 470, 0.36))
    out.append(color_animal("Baby Lion", fx + 25, b + 590, 0.37))
    out.append(color_animal("Baby Elephant", fx + 455, b + 585, 0.37))
    out.append(color_animal("Panda", fx + 160, b + 700, 0.31))
    out.append(color_animal("Bunny", fx + 385, b + 690, 0.31))
    # author pill
    out.append(f'<rect x="{cx-150}" y="{b+1012}" width="300" height="56" rx="28" fill="#ffffff" stroke="#3b2d3f" stroke-width="4"/>')
    out.append(f'<text x="{cx}" y="{b+1050}" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="30" fill="#3b2d3f" letter-spacing="1">{AUTHOR}</text>')

    # ---- back cover ----
    bx = b + 425
    out.append(title_text("Hours of Cute Coloring Fun!", bx, b + 190, 52, ["#ff7aa2", "#ffa53f", "#5fc98a", "#4fb3f0", "#a07af0"]))
    desc = ["Get ready for hours of creative fun! This adorable book is",
            "filled with 30 super-cute baby animals — from a cuddly panda",
            "and a playful puppy to a smiling dolphin and a sleepy owl."]
    for i, t in enumerate(desc):
        out.append(f'<text x="{bx}" y="{b+260+i*40}" text-anchor="middle" font-family="Fredoka" font-weight="500" font-size="27" fill="#3b2d3f">{t}</text>')
    # previews: real interior pages
    fns = dict(ANIMALS)
    previews = ["Koala", "Owl", "Penguin", "Fox"]
    idx = {n: i for i, (n, _) in enumerate(ANIMALS)}
    cw, ch = 180, 233
    gap = (850 - 4 * cw) / 5
    for i, n in enumerate(previews):
        x = b + gap + i * (cw + gap)
        y = b + 400
        rot = (-3, 2.5, -2, 3)[i]
        inner = coloring_page(idx[n], n, fns[n])
        out.append(f'<g transform="rotate({rot} {x+cw/2:.1f} {y+ch/2:.1f})">'
                   f'<rect x="{x-6:.1f}" y="{y-6:.1f}" width="{cw+12}" height="{ch+12}" rx="10" fill="#fff" stroke="#3b2d3f" stroke-width="3"/>'
                   f'<svg x="{x:.1f}" y="{y:.1f}" width="{cw}" height="{ch}" viewBox="0 0 850 1100">{inner}</svg></g>')
    bullets = ["30 original kawaii animals to color",
               "Bold, thick lines and big, easy spaces",
               "One illustration per page, blank backs",
               "Large 8.5 × 11 inch pages"]
    for i, t in enumerate(bullets):
        y = b + 690 + i * 50
        out.append(f'<path d="{heart_d(b+150, y-10, 34)}" fill="{["#ff8fb0", "#ffb14e", "#7fd08f", "#7fc4f5"][i]}" stroke="#3b2d3f" stroke-width="3"/>')
        out.append(f'<text x="{b+185}" y="{y}" font-family="Fredoka" font-weight="500" font-size="29" fill="#3b2d3f">{t}</text>')
    out.append(f'<text x="{bx}" y="{b+895}" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="26" fill="#d9577a" '
               f'>Perfect for ages 4–8 • A sweet gift for any day!</text>')
    out.append(f'<text x="{b+60}" y="{b+1050}" font-family="Fredoka" font-weight="600" font-size="26" fill="#3b2d3f">{AUTHOR}</text>')
    # barcode area: 2 x 1.2 in, 0.5 in from trim edges
    out.append(f'<rect x="{b+850-50-200}" y="{b+1100-50-120}" width="200" height="120" fill="#ffffff"/>')

    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.4f} {H}" width="{COVER_W_IN:.6f}in" height="{COVER_H_IN}in">'
           + "\n".join(out) + "</svg>")
    html = (f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS_FONT}"
            f"@page{{size:{COVER_W_IN:.6f}in {COVER_H_IN}in;margin:0}} html,body{{margin:0;padding:0}} svg{{display:block}}"
            "</style></head><body>" + svg + "</body></html>")
    open(os.path.join(OUT, "cover.html"), "w").write(html)
    return COVER_W_IN, COVER_H_IN


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    build_interior()
    w, h = build_cover()
    print(f"spine {SPINE_IN:.6f} in, cover {w:.6f} x {h} in")
