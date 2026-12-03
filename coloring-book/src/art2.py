"""Style 2: natural poses (standing quadrupeds, real sitting legs), fur tufts and happy open mouths.
Overrides selected animals from art.py; the rest keep their art.py drawing with the style-2 face."""
import math

import art
from art import C, E, P, R, scallop_d, tufts_d, heart_d, star_d, spikes_d


def leg(c, x, top, bottom, w, hoof=False, nails=False, toes=False, fill="body"):
    l, r, bl, br, m = x - w / 2, x + w / 2, x - w * 0.45, x + w * 0.45, (top + bottom) / 2
    g = P(f"M{l:.1f},{top} L{r:.1f},{top} C{r+4:.1f},{m:.1f} {br:.1f},{bottom-w*0.6:.1f} {br+3:.1f},{bottom-w*0.3:.1f} "
          f"Q{br+2:.1f},{bottom} {x:.1f},{bottom} Q{bl-2:.1f},{bottom} {bl-3:.1f},{bottom-w*0.3:.1f} "
          f"C{bl:.1f},{bottom-w*0.6:.1f} {l-4:.1f},{m:.1f} {l:.1f},{top}Z")
    c.draw(g, fill)
    if hoof:
        c.clip_begin(g)
        c.draw(R(x - w, bottom - w * 0.42, w * 2, w), "hoof", c.DW)
        c.clip_end()
        c.outline(g)
    if nails:
        for k in (-1, 0, 1):
            nx = x + k * w * 0.27
            c.line(f"M{nx-11},{bottom-2} Q{nx},{bottom-22} {nx+11},{bottom-2}", c.DW * 0.8)
    if toes:
        for k in (-1, 1):
            c.line(f"M{x+k*w*0.17},{bottom-2} L{x+k*w*0.17},{bottom-24}", c.DW * 0.8)


def sitter2(c, cx=500, chest="light", haunch=True, legw=82):
    """Natural sitting pose: haunches, back feet, torso, straight front legs."""
    if haunch:
        for sx in (-1, 1):
            c.draw(E(cx + sx * 150, 830, 115, 105))
            c.line(f"M{cx+sx*150},{760} Q{cx+sx*215},{820} {cx+sx*170},{905}", c.DW * 0.8)
        for sx in (-1, 1):
            c.draw(E(cx + sx * 205, 915, 78, 36))
            for k in (0, 1):
                c.line(f"M{cx+sx*(235+k*22)},{940} L{cx+sx*(235+k*22)},{922}", c.DW * 0.8)
    torso = E(cx, 720, 168, 200)
    c.draw(torso)
    if chest:
        c.clip_begin(torso)
        c.draw(P(tufts_d(cx, 600, 95, 90, 9, 26, a0=0)), chest, c.DW)
        c.clip_end()
        c.outline(torso)
    for sx in (-1, 1):
        x = cx + sx * 62
        leg(c, x, 690, 935, legw, toes=True)
    c.fill(E(cx, 650, 150, 125))
    if chest:
        c.clip_begin(E(cx, 650, 150, 125))
        c.draw(P(tufts_d(cx, 600, 95, 90, 9, 26, a0=0)), chest, c.DW)
        c.clip_end()


def fluffy_head(c, cx, cy, rx, ry, fill="body"):
    g = E(cx, cy, rx, ry)
    c.draw(g, fill)
    return g


def mane_strands(c, cx, cy, r, n=10, a0=200, a1=340):
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * i / (n - 1))
        x1, y1 = cx + r * 0.78 * math.cos(a), cy + r * 0.78 * math.sin(a)
        x2, y2 = cx + r * 0.92 * math.cos(a + 0.05), cy + r * 0.92 * math.sin(a + 0.05)
        c.line(f"M{x1:.1f},{y1:.1f} Q{(x1+x2)/2+8:.1f},{(y1+y2)/2:.1f} {x2:.1f},{y2:.1f}", c.DW * 0.8)


# ---------------- sitting animals ----------------

def lion(c):
    c.tube("M680,900 C820,920 860,800 830,700", 30)
    c.draw(P(tufts_d(830, 690, 34, 34, 6, 22)), "dark")
    sitter2(c)
    c.draw(P(tufts_d(500, 400, 265, 250, 15, 55)), "dark")
    mane_strands(c, 500, 400, 300, 12, 150, 390)
    for sx in (-1, 1):
        c.draw(C(500 + sx * 150, 250, 52))
        c.draw(C(500 + sx * 150, 255, 26), "pink", c.DW)
    fluffy_head(c, 500, 420, 195, 172)
    c.draw(E(500, 500, 88, 60), "light", c.DW)
    c.line("M470,262 Q485,240 500,262 Q515,240 530,262", c.DW)
    c.face(500, 410, sp=88, ny=60, nose=(20, 14), mouth="w", mouth_s=1.0)


def kitten(c):
    c.tube("M660,900 C820,900 850,760 790,680", 46)
    c.draw(C(190, 900, 70), "extra")
    for d in ("M135,875 Q190,840 245,880", "M128,915 Q190,875 258,918", "M160,960 Q215,925 255,945", "M165,840 Q205,880 200,965"):
        c.line(d, c.DW * 0.8)
    c.line("M255,880 C300,850 330,880 360,860", c.DW * 0.8)
    sitter2(c)
    for sx in (-1, 1):
        c.draw(P(f"M{500+sx*185},350 L{500+sx*170},150 L{500+sx*55},250 Z"))
        c.draw(P(f"M{500+sx*160},300 L{500+sx*155},205 L{500+sx*95},255 Z"), "pink", c.DW)
    fluffy_head(c, 500, 425, 210, 182)
    for x, h in ((470, 50), (500, 62), (530, 50)):
        c.draw(P(f"M{x-10},252 Q{x},{252+h} {x+10},252 Z"), "dark", c.DW * 0.8)
    c.face(500, 425, sp=92, ny=55, nose=(14, 10), nose_fill="pink")
    for sx in (-1, 1):
        for k in (-1, 0, 1):
            c.line(f"M{500+sx*185},{495+k*24} L{500+sx*262},{488+k*34}", c.DW * 0.8)


def puppy(c):
    c.tube("M650,860 C730,840 770,780 770,720", 40)
    sitter2(c)
    c.tube("M380,600 Q500,660 620,600", 34, "extra")
    c.draw(P(heart_d(500, 668, 64)), "extra2", c.DW)
    c.draw(E(500, 410, 212, 190))
    c.draw(E(588, 395, 70, 60, 15), "dark", c.DW)
    for sx in (-1, 1):
        c.draw(P(f"M{500+sx*165},270 C{500+sx*255},270 {500+sx*280},420 {500+sx*258},520 "
                 f"C{500+sx*246},585 {500+sx*188},580 {500+sx*178},520 C{500+sx*168},440 {500+sx*156},360 {500+sx*165},270Z"), "dark")
    c.draw(E(500, 495, 92, 62), "light", c.DW)
    c.face(500, 400, sp=90, ny=62, nose=(26, 18))


def fox(c):
    tail = P("M420,900 C230,950 110,860 125,720 C135,630 205,575 255,600 C215,660 220,780 300,820 C340,840 380,840 420,830Z")
    c.draw(tail)
    c.clip_begin(tail)
    c.draw(P(tufts_d(185, 625, 95, 85, 7, 22)), "light", c.DW)
    c.clip_end()
    c.outline(tail)
    c.line("M200,760 Q220,820 280,860", c.DW * 0.8)
    sitter2(c, haunch=True)
    for sx in (-1, 1):
        c.draw(P(f"M{500+sx*195},360 L{500+sx*205},140 Q{500+sx*190},128 {500+sx*172},140 L{500+sx*62},255 Z"))
        c.draw(P(f"M{500+sx*172},320 L{500+sx*182},195 L{500+sx*105},258 Z"), "dark", c.DW)
    head = P("M500,620 C410,620 265,565 255,455 C250,320 380,235 500,235 C620,235 750,320 745,455 C735,565 590,620 500,620Z")
    c.draw(head)
    c.clip_begin(head)
    c.draw(P(tufts_d(500, 600, 255, 140, 14, 18, a0=180)), "light", c.DW)
    c.clip_end()
    c.outline(head)
    c.face(500, 420, sp=92, ny=100, nose=(18, 12))


# ---------------- standing animals ----------------

def elephant(c):
    c.tube("M820,600 C850,640 860,690 855,740", 16)
    c.draw(P(tufts_d(856, 752, 18, 18, 6, 14)), "dark")
    for x in (540, 790):
        leg(c, x, 620, 905, 100, nails=True)
    for x in (440, 690):
        leg(c, x, 640, 935, 110, nails=True)
    c.draw(E(620, 600, 240, 185))
    c.line("M700,470 Q760,520 760,600", c.DW * 0.7)
    c.draw(E(470, 430, 135, 168, -8))
    c.draw(E(480, 440, 88, 120, -8), "pink", c.DW)
    c.draw(C(320, 420, 180))
    c.tube("M295,480 C250,560 170,560 140,480 C118,420 130,350 165,300", 70)
    for (x, y) in ((205, 520), (160, 470), (148, 410)):
        c.line(f"M{x-22},{y-14} Q{x},{y+6} {x+22},{y-10}", c.DW * 0.8)
    c.eye(255, 400, 27, 35)
    c.eye(360, 400, 27, 35)
    c.mouth(375, 488, "open", 0.75)
    c.line("M300,250 Q290,215 312,205 M322,246 Q326,210 348,206", c.DW)


def giraffe(c):
    c.tube("M235,560 C205,600 198,660 202,720", 14)
    c.draw(P(tufts_d(202, 735, 22, 26, 6, 16)), "dark")
    for x in (330, 560):
        leg(c, x, 600, 905, 52, hoof=True)
    for x in (270, 490):
        leg(c, x, 620, 935, 58, hoof=True)
    body = E(420, 600, 205, 120)
    neck = P("M500,600 C555,470 575,360 590,250 L700,275 C690,380 665,500 640,620 Z")
    c.union([body, neck])

    def spots():
        for (x, y, r) in ((300, 570, 34), (390, 545, 30), (480, 580, 34), (360, 640, 28), (560, 650, 26),
                          (250, 640, 22), (450, 670, 22), (600, 560, 24), (620, 470, 24), (645, 380, 22), (600, 520, 18), (668, 300, 18)):
            c.draw(C(x, y, r), "dark", c.DW * 0.9)
    c.clip_begin(body); spots(); c.clip_end()
    c.clip_begin(neck); spots(); c.clip_end()
    for i in range(7):
        y = 300 + i * 48
        x = 700 - i * 8 - (i * i * 0.6)
        c.line(f"M{x:.0f},{y} L{x+22:.0f},{y+14}", c.DW * 0.9)
    for sx, x in ((-1, 625), (1, 690)):
        c.tube(f"M{x},170 L{x+sx*8},90", 18)
        c.draw(C(x + sx * 8, 84, 24), "dark")
    c.draw(E(555, 215, 60, 27, 20))
    c.draw(E(770, 215, 60, 27, -20))
    c.draw(E(660, 245, 115, 100))
    c.draw(E(690, 305, 88, 60), "light")
    c.fill(E(665, 292, 9, 7), "ink")
    c.fill(E(715, 292, 9, 7), "ink")
    c.eye(615, 230, 25, 32)
    c.eye(705, 230, 25, 32)
    c.mouth(690, 318, "open", 0.7)


def zebra(c):
    c.tube("M235,560 C205,600 198,660 202,720", 14)
    c.draw(P(tufts_d(202, 735, 22, 26, 6, 16)), "dark")
    far = [(345, 600, 905), (580, 600, 905)]
    near = [(275, 620, 935), (505, 620, 935)]

    def leg_striped(x, t, b):
        g = R(x - 32, t, 64, b - t, 29)
        c.draw(g)
        c.clip_begin(g)
        for y in range(t + 90, b - 40, 45):
            c.draw(R(x - 40, y, 80, 18), "dark", c.DW * 0.7)
        c.draw(R(x - 40, b - 27, 80, 40), "hoof", c.DW)
        c.clip_end()
        c.outline(g)
    for x, t, b in far + near:
        leg_striped(x, t, b)
    body = E(430, 600, 210, 130)
    neck = P("M520,600 C570,500 590,430 600,350 L715,375 C710,450 690,520 650,640 Z")
    c.union([body, neck])

    def bstripes():
        for i, x in enumerate(range(270, 620, 75)):
            depth = 640 if i % 2 else 690
            c.draw(P(f"M{x-24},460 Q{x+10},{depth-80} {x+2},{depth} Q{x+30},{depth-80} {x+24},460Z"), "dark", c.DW * 0.7)
        c.draw(P("M230,560 Q300,580 330,600 Q290,610 228,600Z"), "dark", c.DW * 0.7)

    def nstripes():
        for y in range(395, 640, 62):
            c.draw(P(f"M540,{y} Q620,{y+30} 680,{y+6} Q620,{y+48} 540,{y+26}Z"), "dark", c.DW * 0.7)
    c.clip_begin(body); bstripes(); c.clip_end()
    c.clip_begin(neck); nstripes(); c.clip_end()
    c.outline(body)
    c.outline(neck)
    for sx, x in ((-1, 610), (1, 760)):
        c.draw(E(x, 245, 32, 70, sx * 22))
        c.draw(E(x, 250, 14, 42, sx * 22), "pink", c.DW)
    head = E(690, 330, 110, 100)

    def hstripes():
        for i, y in enumerate((262, 302)):
            c.draw(P(f"M600,{y} Q690,{y+20} 780,{y} L780,{y+14} Q690,{y+36} 600,{y+14}Z"), "dark", c.DW * 0.7)
    c.draw(head)
    c.draw(P("M640,240 Q650,190 680,215 Q695,175 715,215 Q740,195 745,245Z"), "dark", c.DW)
    c.draw(E(720, 405, 88, 62), "light")
    c.fill(E(695, 390, 10, 8), "ink")
    c.fill(E(745, 390, 10, 8), "ink")
    c.eye(645, 330, 25, 32)
    c.eye(735, 330, 25, 32)
    c.mouth(720, 420, "open", 0.7)


def deer(c):
    c.draw(P("M245,540 C215,520 205,480 225,470 C245,480 260,510 265,535Z"), "light")
    for x in (335, 565):
        leg(c, x, 600, 905, 46, hoof=True)
    for x in (275, 505):
        leg(c, x, 620, 935, 50, hoof=True)
    body = E(430, 600, 200, 118)
    neck = P("M520,600 C560,520 575,470 585,420 L690,440 C680,500 650,560 620,640 Z")
    c.union([body, neck])
    c.clip_begin(body)
    for (x, y) in ((320, 540), (380, 520), (450, 530), (350, 590), (420, 580), (500, 560), (290, 600)):
        c.draw(C(x, y, 15), "light", c.DW * 0.8)
    c.clip_end()
    c.outline(body)
    c.draw(E(560, 650, 70, 50), "light", c.DW)
    for sx, x in ((-1, 560), (1, 790)):
        c.draw(E(x, 320, 95, 45, sx * -25))
        c.draw(E(x + sx * 5, 322, 58, 22, sx * -25), "pink", c.DW)
    c.draw(E(675, 380, 125, 112))
    c.draw(E(690, 445, 70, 48), "light", c.DW)
    c.fill(E(690, 425, 18, 12), "ink")
    c.eye(625, 375, 27, 36, lashes=True, side=-1)
    c.eye(725, 375, 27, 36, lashes=True, side=1)
    c.mouth(690, 448, "open", 0.65)
    for i, (x, y) in enumerate(((600, 280), (650, 262), (705, 262), (755, 280))):
        fl = "extra" if i % 2 == 0 else "extra2"
        for k in range(5):
            a = math.radians(k * 72 - 90)
            c.draw(C(x + 17 * math.cos(a), y + 17 * math.sin(a), 13), fl, c.DW * 0.8)
        c.draw(C(x, y, 9), "light", c.DW * 0.8)


def pony(c):
    c.draw(P("M240,540 C160,560 140,680 170,780 C185,830 220,840 230,800 C215,740 220,640 270,580Z"), "dark")
    c.line("M200,620 C185,680 190,740 205,790", c.DW * 0.7)
    for x in (340, 575):
        leg(c, x, 600, 905, 62, hoof=True)
    for x in (275, 505):
        leg(c, x, 620, 935, 66, hoof=True)
    body = E(430, 600, 212, 132)
    neck = P("M500,600 C545,520 565,460 575,400 L715,420 C715,490 690,560 650,650 Z")
    c.union([body, neck])
    c.draw(P("M585,300 C540,360 540,460 560,560 C575,610 610,600 600,540 C590,470 600,400 640,330Z"), "dark")
    c.line("M575,380 C565,440 570,500 585,560", c.DW * 0.7)
    for sx, x in ((-1, 620), (1, 760)):
        c.draw(E(x, 215, 30, 66, sx * 22))
        c.draw(E(x, 220, 13, 40, sx * 22), "pink", c.DW)
    c.draw(E(690, 345, 120, 115))
    c.draw(E(720, 420, 92, 66), "light")
    c.fill(E(695, 410, 10, 8), "ink")
    c.fill(E(745, 410, 10, 8), "ink")
    c.draw(P("M600,250 C620,190 700,180 740,215 C720,215 712,240 715,262 C695,235 670,235 660,268 C650,240 625,240 600,250Z"), "dark")
    c.eye(645, 335, 26, 34, lashes=True, side=-1)
    c.eye(740, 335, 26, 34, lashes=True, side=1)
    c.mouth(720, 438, "open", 0.7)
    c.draw(P(star_d(780, 250, 22, 10)), "extra", c.DW * 0.8)


def cow(c):
    c.tube("M820,560 C860,600 870,660 865,720", 16)
    c.draw(P(tufts_d(866, 732, 20, 22, 6, 16)), "dark")
    for x in (540, 790):
        leg(c, x, 620, 905, 72, hoof=True)
    for x in (450, 700):
        leg(c, x, 640, 935, 76, hoof=True)
    body = E(620, 600, 240, 150)

    def patches():
        c.draw(P(scallop_d(560, 520, 80, 60, 8, 1.3)), "dark", c.DW)
        c.draw(P(scallop_d(760, 650, 70, 75, 8, 1.3)), "dark", c.DW)
        c.draw(P(scallop_d(450, 680, 45, 40, 6, 1.3)), "dark", c.DW)
    c.patterned(body, "body", patches)
    for sx in (-1, 1):
        c.draw(P(f"M{320+sx*90},270 C{320+sx*110},200 {320+sx*160},190 {320+sx*170},215 C{320+sx*140},225 {320+sx*130},260 {320+sx*130},290Z"), "horn")
        c.draw(E(320 + sx * 200, 350, 75, 34, sx * 18))
        c.draw(E(320 + sx * 205, 352, 44, 16, sx * 18), "pink", c.DW)
    c.tube("M230,540 Q320,590 410,540", 26, "extra")
    c.draw(P("M290,565 L350,565 L368,630 L272,630Z"), "extra2")
    c.draw(C(320, 638, 12), "extra2", c.DW * 0.8)
    head = E(320, 390, 180, 160)
    c.patterned(head, "body", lambda: c.draw(P(scallop_d(410, 340, 75, 70, 8, 1.3)), "dark", c.DW))
    c.draw(P(tufts_d(320, 238, 40, 22, 5, 16)), "dark", c.DW)
    c.draw(E(320, 505, 150, 86), "pink")
    c.fill(E(270, 492, 17, 13), "ink")
    c.fill(E(370, 492, 17, 13), "ink")
    c.mouth(320, 528, "open", 0.75)
    c.eye(245, 380, 28, 36)
    c.eye(395, 380, 28, 36)


def tiger(c):
    c.tube("M820,580 C900,560 920,470 880,420", 36)
    c.fill(E(882, 425, 20, 20), "dark")
    for x in (540, 790):
        leg(c, x, 620, 905, 86, toes=True)
    for x in (450, 700):
        g = R(x - 46, 640, 92, 295, 41)
        c.draw(g)
        c.clip_begin(g)
        c.draw(R(x - 50, 770, 50, 16, 8), "dark", c.DW * 0.7)
        c.draw(R(x + 10, 810, 50, 16, 8), "dark", c.DW * 0.7)
        c.clip_end()
        c.outline(g)
        for k in (-1, 1):
            c.line(f"M{x+k*15},933 L{x+k*15},910", c.DW * 0.8)
    body = E(620, 610, 240, 145)

    def stripes():
        for x in range(470, 880, 70):
            c.draw(P(f"M{x-20},460 Q{x+5},560 {x-5},600 Q{x+18},560 {x+18},460Z"), "dark", c.DW * 0.7)
    c.patterned(body, "body", stripes)
    c.clip_begin(body)
    c.draw(E(600, 740, 170, 70), "light", c.DW)
    c.clip_end()
    c.outline(body)
    for sx in (-1, 1):
        c.draw(C(320 + sx * 140, 300, 52))
        c.draw(C(320 + sx * 140, 305, 27), "pink", c.DW)
    head = E(320, 450, 200, 172)

    def hstripes():
        for x, h in ((280, 70), (320, 88), (360, 70)):
            c.draw(P(f"M{x-13},270 Q{x},{270+h} {x+13},270Z"), "dark", c.DW * 0.8)
        for sx in (-1, 1):
            for y in (440, 500):
                c.draw(P(f"M{320+sx*230},{y-18} Q{320+sx*160},{y} {320+sx*230},{y+18}Z"), "dark", c.DW * 0.8)
    c.patterned(head, "body", hstripes)
    c.draw(E(320, 540, 95, 62), "light", c.DW)
    c.face(320, 450, sp=85, ny=68, nose=(20, 14))


def sheep(c):
    for x in (380, 610):
        leg(c, x, 700, 905, 48, hoof=True, fill="skin")
    c.draw(P(scallop_d(520, 620, 290, 190, 20, 1.12)), "light")
    c.line("M380,560 Q400,540 420,560 M560,520 Q580,500 600,520 M650,650 Q670,630 690,650 M470,690 Q490,670 510,690", c.DW * 0.8)
    for x in (340, 570):
        leg(c, x, 720, 935, 52, hoof=True, fill="skin")
    c.tube("M800,560 C840,560 850,590 840,610", 30, "light")
    for sx in (-1, 1):
        c.draw(E(280 + sx * 140, 400, 72, 32, sx * 22), "skin")
        c.draw(E(280 + sx * 145, 402, 42, 14, sx * 22), "pink", c.DW)
    c.draw(E(280, 420, 140, 160), "skin")
    c.draw(P(scallop_d(280, 285, 135, 62, 9, 1.15)), "light")
    c.eye(220, 425, 26, 34)
    c.eye(340, 425, 26, 34)
    c.fill(E(258, 500, 9, 7), "ink")
    c.fill(E(302, 500, 9, 7), "ink")
    c.mouth(280, 520, "open", 0.7)


def turtle(c):
    c.tube("M155,720 L110,745", 30)
    for x in (230, 600):
        c.draw(R(x - 50, 700, 100, 110, 45), "skin")
        for k in (-1, 0, 1):
            c.line(f"M{x+k*22-8},808 Q{x+k*22},792 {x+k*22+8},808", c.DW * 0.8)
    c.tube("M640,690 C700,650 730,620 760,580", 92, "skin")
    shell = P("M140,720 C140,420 680,420 680,720 Z")

    def hexes():
        hx = "M330,560 L410,520 L490,560 L490,640 L410,680 L330,640Z"
        c.draw(P(hx), "light", c.DW)
        for d in ("M330,560 L250,520", "M490,560 L570,520", "M410,520 L410,440", "M330,640 L250,720",
                  "M490,640 L570,720", "M410,680 L410,730", "M250,520 L200,600", "M570,520 L620,600"):
            c.line(d)
    c.patterned(shell, "body", hexes)
    c.draw(R(115, 690, 590, 58, 29), "light")
    for x in range(150, 690, 45):
        c.line(f"M{x},696 L{x},742", c.DW * 0.6)
    for x in (320, 480):
        c.draw(R(x - 52, 740, 104, 110, 45), "skin")
        for k in (-1, 0, 1):
            c.line(f"M{x+k*22-8},848 Q{x+k*22},832 {x+k*22+8},848", c.DW * 0.8)
    c.draw(E(790, 520, 135, 125), "skin")
    c.line("M720,440 Q735,430 750,440 M760,425 Q775,415 790,425", c.DW * 0.7)
    c.face(790, 515, sp=55, er=(26, 34), nose=None, mouth="smile", ny=55, mouth_s=0.9)


def bunny(c):
    """Side-sitting bunny with a carrot on the ground beside it."""
    c.draw(P(tufts_d(700, 790, 48, 48, 8, 16)), "light")
    c.draw(E(560, 760, 190, 175))
    c.draw(E(640, 850, 120, 95))
    c.line("M600,780 Q680,770 720,840", c.DW * 0.8)
    c.draw(E(640, 935, 115, 32))
    c.line("M560,935 L560,915 M590,936 L590,916", c.DW * 0.8)
    for sx, rot in ((-1, -12), (1, 14)):
        c.draw(E(450 + sx * 70, 170, 52, 150, rot))
        c.draw(E(450 + sx * 70, 185, 26, 110, rot), "pink", c.DW)
    c.draw(E(455, 730, 140, 185))
    for x in (420, 495):
        leg(c, x, 720, 935, 68, toes=True)
    c.fill(E(455, 700, 128, 110))
    c.draw(P(tufts_d(455, 640, 70, 55, 7, 18, a0=0)), "light", c.DW)
    fluffy_head(c, 450, 415, 190, 172)
    c.face(450, 415, sp=85, ny=52, nose=(15, 11), nose_fill="pink")
    for sx in (-1, 1):
        for k in (-1, 1):
            c.line(f"M{450+sx*120},{480+k*18} L{450+sx*200},{470+k*30}", c.DW * 0.8)
    carrot = P("M120,900 Q118,860 150,850 L330,905 Q340,915 325,925 L150,940 Q122,935 120,900Z")
    for r, dx in ((-30, 0), (0, 10), (30, 20)):
        c.draw(E(100 + dx * 0.3, 860 - dx, 18, 44, r - 60), "leaf", c.DW)
    c.draw(carrot, "extra")
    c.line("M180,870 L190,895 M230,885 L238,912 M275,898 L282,920", c.DW * 0.8)


OVERRIDES = {"Baby Lion": lion, "Kitten": kitten, "Puppy": puppy, "Fox": fox, "Baby Elephant": elephant,
             "Baby Giraffe": giraffe, "Zebra": zebra, "Baby Deer": deer, "Pony": pony, "Cow": cow,
             "Baby Tiger": tiger, "Sheep": sheep, "Turtle": turtle, "Bunny": bunny}

ANIMALS = [(n, OVERRIDES.get(n, fn)) for n, fn in art.ANIMALS]
draw_animal = art.draw_animal
