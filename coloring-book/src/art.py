"""Vector kawaii animal line art for the Cute Animals Coloring Book.

Every animal is drawn in a 1000 x 1000 local box. The same drawing code is
used for the black-and-white interior (all fills white) and the full-colour
cover (fills taken from a palette).
"""
import math

# ---------- geometry (unstyled SVG elements) ----------

def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def E(cx, cy, rx, ry, rot=0):
    t = f' transform="rotate({f(rot)} {f(cx)} {f(cy)})"' if rot else ""
    return f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}"{t}/>'


def C(cx, cy, r):
    return f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}"/>'


def P(d):
    return f'<path d="{d}"/>'


def R(x, y, w, h, r=0, rot=0):
    t = f' transform="rotate({f(rot)} {f(x + w / 2)} {f(y + h / 2)})"' if rot else ""
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{f(r)}"{t}/>'


def waves_d(y, x0=-150, x1=1150, amp=38, period=120, bottom=1300):
    d = f"M{x0},{y}"
    x = x0
    while x < x1:
        d += f" Q{x+period/4},{y-amp} {x+period/2},{y} Q{x+3*period/4},{y+amp*0.4} {x+period},{y}"
        x += period
    return d + f" L{x},{bottom} L{x0},{bottom}Z"


def tufts_d(cx, cy, rx, ry, n, depth, a0=-90):
    """Fur outline: swept, pointed tufts around an ellipse."""
    step = 2 * math.pi / n
    def pt(a, k):
        return cx + (rx + depth * k) * math.cos(a), cy + (ry + depth * k) * math.sin(a)
    a = math.radians(a0)
    x, y = pt(a, 0)
    d = f"M{f(x)},{f(y)}"
    for i in range(n):
        ai = a + i * step
        c1 = pt(ai + 0.15 * step, 0.75)
        tip = pt(ai + 0.7 * step, 1.0)
        c2 = pt(ai + 0.95 * step, 0.2)
        nx = pt(ai + step, 0)
        d += f" Q{f(c1[0])},{f(c1[1])} {f(tip[0])},{f(tip[1])} Q{f(c2[0])},{f(c2[1])} {f(nx[0])},{f(nx[1])}"
    return d + "Z"


def scallop_d(cx, cy, rx, ry, n, bulge=1.0, start=-90):
    pts = []
    for i in range(n):
        a = math.radians(start + 360 * i / n)
        pts.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
    d = f"M{f(pts[0][0])},{f(pts[0][1])}"
    for i in range(n):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % n]
        r = math.hypot(x2 - x1, y2 - y1) / 2 * bulge
        d += f" A{f(r)},{f(r)} 0 0 1 {f(x2)},{f(y2)}"
    return d + "Z"


def spikes_d(cx, cy, r1, r2, n, a0=0, a1=360, ry_scale=1.0):
    pts = []
    for i in range(n * 2 + 1):
        a = math.radians(a0 + (a1 - a0) * i / (n * 2))
        r = r2 if i % 2 else r1
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a) * ry_scale))
    return "M" + " L".join(f"{f(x)},{f(y)}" for x, y in pts) + "Z"


def star_d(x, y, R_, r_=None, n=5, rot=-90):
    r_ = r_ or R_ * 0.5
    pts = []
    for i in range(n * 2):
        a = math.radians(rot + 180 * i / n)
        rr = R_ if i % 2 == 0 else r_
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    return "M" + " L".join(f"{f(a)},{f(b)}" for a, b in pts) + "Z"


def heart_d(x, y, s):
    return (f"M{f(x)},{f(y+s*0.38)} C{f(x-s*0.12)},{f(y+s*0.28)} {f(x-s*0.55)},{f(y+s*0.02)} {f(x-s*0.52)},{f(y-s*0.28)} "
            f"C{f(x-s*0.48)},{f(y-s*0.6)} {f(x-s*0.06)},{f(y-s*0.6)} {f(x)},{f(y-s*0.3)} "
            f"C{f(x+s*0.06)},{f(y-s*0.6)} {f(x+s*0.48)},{f(y-s*0.6)} {f(x+s*0.52)},{f(y-s*0.28)} "
            f"C{f(x+s*0.55)},{f(y+s*0.02)} {f(x+s*0.12)},{f(y+s*0.28)} {f(x)},{f(y+s*0.38)}Z")


# ---------- canvas ----------

class Canvas:
    _uid = 0

    def __init__(self, palette=None, sw=10, dw=7):
        self.P = palette or {}
        self.out = []
        self.SW = sw
        self.DW = dw

    @property
    def line_col(self):
        return self.P.get("line", "#000")

    def col(self, name):
        if name in (None, "none"):
            return "none"
        if name.startswith("#"):
            return name
        if name == "white":
            return "#fff"
        if name == "ink":
            return self.P.get("ink", "#000")
        return self.P.get(name, "#fff")

    def _style(self, fill, w):
        if w:
            return (f' fill="{self.col(fill)}" stroke="{self.line_col}" stroke-width="{f(w)}"'
                    f' stroke-linejoin="round" stroke-linecap="round"')
        return f' fill="{self.col(fill)}" stroke="none"'

    def draw(self, g, fill="body", w=None):
        w = self.SW if w is None else w
        self.out.append(g.replace("/>", self._style(fill, w) + "/>", 1))

    def fill(self, g, fill="body"):
        self.draw(g, fill, 0)

    def line(self, d, w=None, color=None):
        w = self.DW if w is None else w
        self.out.append(f'<path d="{d}" fill="none" stroke="{color or self.line_col}" stroke-width="{f(w)}"'
                        f' stroke-linejoin="round" stroke-linecap="round"/>')

    def tube(self, d, width, fill="body", w=None):
        w = self.SW if w is None else w
        self.out.append(f'<path d="{d}" fill="none" stroke="{self.line_col}" stroke-width="{f(width + 2 * w)}"'
                        f' stroke-linejoin="round" stroke-linecap="round"/>')
        self.out.append(f'<path d="{d}" fill="none" stroke="{self.col(fill)}" stroke-width="{f(width)}"'
                        f' stroke-linejoin="round" stroke-linecap="round"/>')

    def union(self, geoms, fill="body", w=None):
        w = self.SW if w is None else w
        for g in geoms:
            self.draw(g, fill, w * 2)
        for g in geoms:
            self.fill(g, fill)

    def clip_begin(self, geom):
        Canvas._uid += 1
        cid = f"cl{Canvas._uid}"
        self.out.append(f'<clipPath id="{cid}">{geom}</clipPath><g clip-path="url(#{cid})">')

    def clip_end(self):
        self.out.append("</g>")

    def outline(self, g, w=None):
        self.draw(g, "none", w)

    def patterned(self, geom, fill, fn, w=None):
        """Draw a shape, then patterns clipped inside it, then its outline again."""
        self.draw(geom, fill, w)
        self.clip_begin(geom)
        fn()
        self.clip_end()
        self.outline(geom, w)

    def svg(self):
        return "\n".join(self.out)

    # ---------- face parts ----------

    def eye(self, x, y, rx=32, ry=40, lashes=False, side=1):
        self.fill(E(x, y, rx, ry), "ink")
        self.fill(C(x + rx * 0.28, y - ry * 0.34, rx * 0.42), "white")
        self.fill(C(x - rx * 0.32, y + ry * 0.42, rx * 0.17), "white")
        if lashes:
            for k in (0, 1):
                ax = x + side * rx * (0.55 + 0.35 * k)
                ay = y - ry * (0.75 - 0.35 * k)
                self.line(f"M{f(ax)},{f(ay)} L{f(ax + side*22)},{f(ay - 16 + k*6)}", self.DW * 0.9)

    def closed_eye(self, x, y, s=30):
        self.line(f"M{f(x-s)},{f(y)} Q{f(x)},{f(y-s*0.9)} {f(x+s)},{f(y)}", self.DW * 1.2)

    def cheeks(self, cx, y, dx, rx=30, ry=18):
        if getattr(self, "STYLE2", True):
            return
        self.draw(E(cx - dx, y, rx, ry), "pink", self.DW)
        self.draw(E(cx + dx, y, rx, ry), "pink", self.DW)

    def mouth(self, cx, my, kind="w", s=1.0):
        if getattr(self, "STYLE2", True) and kind in ("w", "smile"):
            kind, s = "open", s * 0.85
        if kind == "w":
            self.line(f"M{f(cx-30*s)},{f(my)} Q{f(cx-15*s)},{f(my+24*s)} {f(cx)},{f(my)} Q{f(cx+15*s)},{f(my+24*s)} {f(cx+30*s)},{f(my)}")
        elif kind == "smile":
            self.line(f"M{f(cx-34*s)},{f(my)} Q{f(cx)},{f(my+34*s)} {f(cx+34*s)},{f(my)}")
        elif kind == "open":
            g = P(f"M{f(cx-36*s)},{f(my)} Q{f(cx)},{f(my+8*s)} {f(cx+36*s)},{f(my)} Q{f(cx+30*s)},{f(my+58*s)} {f(cx)},{f(my+58*s)} Q{f(cx-30*s)},{f(my+58*s)} {f(cx-36*s)},{f(my)}Z")
            self.draw(g, "mouthc", self.DW)
            self.clip_begin(g)
            self.draw(E(cx, my + 56 * s, 26 * s, 22 * s), "tongue", self.DW)
            self.clip_end()
            self.outline(g, self.DW)

    def face(self, cx, cy, sp=90, er=(32, 40), ny=50, mouth="w", cheeks=True, cdx=None, cdy=62,
             nose=(17, 12), mouth_s=1.0, lashes=False, nose_fill="ink"):
        self.eye(cx - sp, cy, *er, lashes=lashes, side=-1)
        self.eye(cx + sp, cy, *er, lashes=lashes, side=1)
        if cheeks:
            self.cheeks(cx, cy + cdy, cdx or sp + 52)
        my = cy + ny
        if nose:
            self.draw(E(cx, cy + ny, nose[0], nose[1]), nose_fill, self.DW * 0.8 if nose_fill != "ink" else 0)
            my = cy + ny + nose[1] + 4
            if mouth == "w":
                self.line(f"M{f(cx)},{f(cy+ny)} L{f(cx)},{f(my)}")
        self.mouth(cx, my, mouth, mouth_s)

    # ---------- bodies ----------

    def sitter(self, cx=500, by=745, bw=185, bh=172, belly="light", arms=True, feet=True, pads=True,
               armf="body", footf="body", body="body", toes=False, hooves=False):
        self.draw(E(cx, by, bw, bh), body)
        if belly:
            self.draw(E(cx, by + 30, bw * 0.6, bh * 0.62), belly, self.DW)
        if feet:
            for sx in (-1, 1):
                fx = cx + sx * 92
                fy = by + bh - 20
                self.draw(E(fx, fy, 74, 50), footf)
                if pads:
                    self.draw(E(fx, fy + 10, 30, 20), "pink", self.DW)
                    for k in (-1, 0, 1):
                        self.draw(C(fx + k * 26, fy - 22 + abs(k) * 5, 9), "pink", self.DW * 0.8)
                if toes:
                    for k in (-1, 1):
                        self.line(f"M{f(fx+k*22)},{f(fy+48)} L{f(fx+k*22)},{f(fy+28)}")
                if hooves:
                    self.clip_begin(E(fx, fy, 74, 50))
                    self.draw(R(fx - 80, fy + 8, 160, 60), "hoof", self.DW)
                    self.clip_end()
                    self.outline(E(fx, fy, 74, 50))
        if arms:
            self.draw(E(cx - bw * 0.62, by + 5, 46, 72, -28), armf)
            self.draw(E(cx + bw * 0.62, by + 5, 46, 72, 28), armf)


# ---------- the 30 animals ----------
# Each function draws into a 1000 x 1000 box.

def lion(c):
    c.tube("M640,860 C760,880 820,820 820,730", 30)
    c.draw(P(scallop_d(822, 712, 46, 46, 7, 1.15)), "dark")
    c.sitter(by=750)
    c.draw(P(scallop_d(500, 395, 300, 280, 16, 1.1)), "dark")
    for sx in (-1, 1):
        c.draw(C(500 + sx * 160, 235, 58))
        c.draw(C(500 + sx * 160, 240, 30), "pink", c.DW)
    c.draw(E(500, 410, 228, 200))
    c.line("M470,240 Q485,215 500,240 Q515,215 530,240")  # little tuft
    c.draw(E(500, 495, 92, 62), "light", c.DW)
    c.face(500, 410, sp=98, ny=58, cdy=78, cdx=160)


def elephant(c):
    c.sitter(by=755, pads=False, toes=True, belly=None)
    for sx in (-1, 1):
        c.draw(E(500 + sx * 245, 395, 155, 178, sx * 14))
        c.draw(E(500 + sx * 255, 405, 100, 125, sx * 14), "pink", c.DW)
    c.draw(E(500, 400, 212, 195))
    c.tube("M500,470 C500,560 515,625 585,635 C640,642 665,598 640,572", 78)
    for y in (520, 565):
        c.line(f"M{470 if y < 550 else 478},{y} Q500,{y+8} {528 if y < 550 else 532},{y-2}", c.DW * 0.8)
    c.face(500, 395, sp=100, ny=0, nose=None, mouth="none", cdy=75, cdx=150)
    c.line("M405,540 Q430,565 455,545")
    c.line("M478,215 Q470,180 490,170 M500,213 Q505,175 525,172 M520,216 Q540,190 556,196")


def giraffe(c):
    c.tube("M650,830 C700,860 720,890 730,920", 18)
    c.draw(P(scallop_d(735, 930, 30, 30, 6, 1.2)), "dark")
    body = E(500, 790, 175, 140)
    neck = P("M440,720 C436,600 440,470 448,360 L552,360 C560,470 564,600 560,720 Z")
    c.draw(body)
    c.draw(neck)

    def spots():
        for (x, y, rx, ry, r) in [(400, 760, 38, 30, 20), (510, 735, 42, 32, -15), (610, 770, 40, 32, 30),
                                   (460, 850, 36, 26, 10), (580, 860, 40, 26, -10), (680, 820, 30, 30, 0),
                                   (330, 820, 26, 30, 0)]:
            c.draw(E(x, y, rx, ry, r), "dark", c.DW)
    c.clip_begin(body); spots(); c.clip_end()
    c.outline(body)
    c.fill(neck)
    c.clip_begin(neck)
    for (x, y, rx, ry, r) in [(470, 450, 26, 32, 15), (535, 520, 28, 34, -10), (470, 600, 28, 30, 20),
                               (540, 660, 26, 28, 0), (462, 690, 18, 22, 0)]:
        c.draw(E(x, y, rx, ry, r), "dark", c.DW)
    c.clip_end()
    c.outline(neck)
    c.draw(E(500, 715, 70, 28), "light", 0)
    for sx in (-1, 1):
        c.draw(R(500 + sx * 60 - 30, 820, 60, 130, 28))
        c.clip_begin(R(500 + sx * 60 - 30, 820, 60, 130, 28))
        c.draw(R(500 + sx * 60 - 40, 910, 80, 60), "hoof", c.DW)
        c.clip_end()
        c.outline(R(500 + sx * 60 - 30, 820, 60, 130, 28))
    for sx in (-1, 1):
        c.tube(f"M{500+sx*48},190 L{500+sx*62},95", 20)
        c.draw(C(500 + sx * 62, 88, 28), "dark")
        c.draw(E(500 + sx * 165, 225, 66, 30, sx * -22))
        c.draw(E(500 + sx * 170, 225, 38, 14, sx * -22), "pink", c.DW)
    c.draw(E(500, 285, 155, 138))
    c.draw(E(500, 365, 108, 72), "light", c.DW)
    c.fill(E(462, 350, 12, 8), "ink")
    c.fill(E(538, 350, 12, 8), "ink")
    c.face(500, 275, sp=68, er=(28, 36), nose=None, ny=110, mouth="smile", cdy=60, cdx=125, mouth_s=0.8)


def bunny(c):
    c.draw(P(scallop_d(690, 830, 52, 52, 8, 1.1)), "light")
    for sx in (-1, 1):
        c.draw(E(500 + sx * 85, 190, 58, 150, sx * 10))
        c.draw(E(500 + sx * 85, 205, 30, 112, sx * 10), "pink", c.DW)
    c.sitter(by=750, arms=False)
    c.draw(E(500, 410, 205, 185))
    c.face(500, 410, sp=88, ny=52, cdy=70, cdx=135, nose=(15, 11), nose_fill="pink")
    # carrot
    c.draw(E(470, 600, 22, 50, -40), "leaf", c.DW)
    c.draw(E(505, 590, 20, 52, 0), "leaf", c.DW)
    c.draw(E(540, 602, 22, 50, 40), "leaf", c.DW)
    carrot = P("M440,640 Q505,618 570,640 Q560,760 512,880 Q505,895 496,880 Q452,760 440,640Z")
    c.draw(carrot, "extra")
    for y, x1, x2 in ((690, 460, 500), (745, 520, 552), (800, 480, 508)):
        c.line(f"M{x1},{y} L{x2},{y+4}", c.DW * 0.8)
    c.draw(E(410, 720, 48, 66, -35))
    c.draw(E(590, 720, 48, 66, 35))


def panda(c):
    c.tube("M705,560 L735,960", 46, "leaf")
    for y in (650, 760, 870):
        c.line(f"M{694 + (y-560)*0.075},{y} L{744 + (y-560)*0.075},{y-4}")
    c.draw(E(735, 545, 26, 70, 35), "leaf", c.DW)
    c.draw(E(668, 548, 24, 64, -40), "leaf", c.DW)
    c.sitter(by=750, armf="dark", footf="dark", belly=None)
    for sx in (-1, 1):
        c.draw(C(500 + sx * 165, 245, 62), "dark")
    c.draw(E(500, 415, 228, 200))
    c.draw(E(412, 425, 58, 74, 35), "dark", c.DW)
    c.draw(E(588, 425, 58, 74, -35), "dark", c.DW)
    c.eye(415, 420, 28, 36)
    c.eye(585, 420, 28, 36)
    c.cheeks(500, 500, 150)
    c.fill(E(500, 480, 20, 13), "ink")
    c.mouth(500, 497, "w")
    c.line("M500,480 L500,497")


def kitten(c):
    c.tube("M650,860 C800,870 835,720 770,660", 50)
    c.draw(C(240, 870, 82), "extra")
    for d in ("M175,840 Q240,800 300,850", "M168,885 Q240,840 318,890", "M200,945 Q260,900 312,915", "M210,800 Q260,840 250,950"):
        c.line(d, c.DW * 0.8)
    c.line("M300,820 C340,780 360,800 380,780", c.DW * 0.8)
    c.sitter(by=750)
    for sx in (-1, 1):
        c.draw(P(f"M{500+sx*190},330 L{500+sx*175},150 L{500+sx*60},235 Z"))
        c.draw(P(f"M{500+sx*165},290 L{500+sx*160},200 L{500+sx*100},245 Z"), "pink", c.DW)
    c.draw(E(500, 415, 230, 198))
    for x, h in ((470, 50), (500, 62), (530, 50)):
        c.draw(P(f"M{x-10},222 Q{x},{222+h} {x+10},222 Z"), "dark", c.DW * 0.8)
    c.face(500, 415, sp=95, ny=52, cdy=70, cdx=150, nose=(14, 10), nose_fill="pink")
    for sx in (-1, 1):
        for k in (-1, 0, 1):
            c.line(f"M{500+sx*195},{485+k*24} L{500+sx*262},{478+k*34}", c.DW * 0.8)


def puppy(c):
    c.tube("M660,800 C720,780 750,730 750,680", 40)
    c.sitter(by=752)
    c.tube("M365,602 Q500,670 635,602", 34, "extra")
    c.draw(P(heart_d(500, 668, 70)), "extra2", c.DW)
    c.draw(E(500, 410, 218, 196))
    c.draw(E(590, 400, 72, 62, 15), "dark", c.DW)
    for sx in (-1, 1):
        c.draw(P(f"M{500+sx*170},270 C{500+sx*260},270 {500+sx*285},420 {500+sx*262},520 "
                 f"C{500+sx*250},585 {500+sx*190},580 {500+sx*182},520 C{500+sx*172},440 {500+sx*160},360 {500+sx*170},270Z"), "dark")
    c.draw(E(500, 495, 95, 64), "light", c.DW)
    c.face(500, 405, sp=92, ny=62, mouth="open", cdy=78, cdx=145, nose=(28, 19), mouth_s=0.8)


def tiger(c):
    body = E(560, 760, 330, 150)
    c.tube("M860,760 C930,720 930,620 880,600", 42)

    def body_stripes():
        for x in (255, 320, 780, 845):
            c.draw(P(f"M{x-24},600 Q{x},{760} {x+20},600Z"), "dark", c.DW * 0.8)
        for x in (330, 690):
            c.draw(P(f"M{x-22},920 Q{x},{800} {x+22},920Z"), "dark", c.DW * 0.8)
    c.patterned(body, "body", body_stripes)
    c.fill(E(888, 605, 24, 24), "dark")
    for sx in (-1, 1):
        c.draw(E(500 + sx * 110, 875, 85, 52))
        for k in (-1, 1):
            c.line(f"M{500+sx*110+k*24},{915} L{500+sx*110+k*24},{895}")
    for sx in (-1, 1):
        c.draw(C(500 + sx * 165, 315, 60))
        c.draw(C(500 + sx * 165, 320, 32), "pink", c.DW)
    head = E(500, 475, 228, 198)

    def head_stripes():
        for x, h in ((455, 70), (500, 88), (545, 70)):
            c.draw(P(f"M{x-14},270 Q{x},{270+h} {x+14},270Z"), "dark", c.DW * 0.8)
        for sx in (-1, 1):
            for y in (450, 510):
                c.draw(P(f"M{500+sx*240},{y-18} Q{500+sx*175},{y} {500+sx*240},{y+18}Z"), "dark", c.DW * 0.8)
    c.patterned(head, "body", head_stripes)
    c.draw(E(500, 560, 92, 58), "light", c.DW)
    c.face(500, 470, sp=95, ny=62, cdy=78, cdx=150, mouth="w")


def monkey(c):
    c.tube("M650,860 C790,870 840,720 760,690 C705,670 700,745 745,740", 34)
    c.sitter(by=752, pads=False)
    for sx in (-1, 1):
        c.draw(C(500 + sx * 222, 420, 72))
        c.draw(C(500 + sx * 222, 420, 42), "light", c.DW)
    c.draw(E(500, 400, 212, 198))
    c.union([E(440, 400, 82, 96), E(560, 400, 82, 96), E(500, 505, 132, 82)], "light", c.DW)
    c.line("M480,205 Q470,170 500,160 Q530,165 515,195", c.DW)
    c.face(500, 405, sp=62, er=(28, 37), ny=72, nose=None, mouth="smile", cdy=88, cdx=105)
    c.fill(E(488, 465, 7, 10), "ink")
    c.fill(E(512, 465, 7, 10), "ink")
    # banana
    banana = P("M520,640 C600,640 650,690 660,780 C640,740 590,710 520,700 C505,690 505,650 520,640Z")
    c.draw(banana, "extra")
    c.draw(P("M512,645 L495,628 L510,620 L525,640Z"), "leaf", c.DW)
    c.line("M560,668 C600,680 630,710 645,750", c.DW * 0.8)


def bear(c):
    # bee
    c.line("M760,270 C700,240 690,320 640,300", c.DW * 0.7)
    c.draw(E(820, 220, 48, 30, 35), "white", c.DW)
    c.draw(E(852, 220, 42, 28, -35), "white", c.DW)
    bee = E(830, 270, 52, 40)
    c.patterned(bee, "extra", lambda: [c.draw(R(x, 220, 16, 100), "ink", 0) for x in (812, 842)], c.DW)
    c.eye(800, 262, 8, 10)
    c.sitter(by=752, arms=False)
    for sx in (-1, 1):
        c.draw(C(500 + sx * 165, 240, 62))
        c.draw(C(500 + sx * 165, 245, 34), "pink", c.DW)
    c.draw(E(500, 410, 225, 198))
    c.draw(E(500, 495, 92, 66), "light", c.DW)
    c.face(500, 405, sp=95, ny=68, cdy=80, cdx=150, nose=(26, 17))
    # honey pot
    c.draw(P("M405,665 C380,700 380,830 430,880 L570,880 C620,830 620,700 595,665 Z"), "extra2")
    c.draw(R(390, 640, 220, 42, 20), "extra2")
    c.draw(P("M395,650 Q430,700 450,650 Q470,710 500,650 Q530,690 555,650 Q580,710 605,650 Z"), "extra", c.DW)
    c.draw(P(heart_d(500, 775, 70)), "pink", c.DW)
    c.draw(E(385, 760, 48, 68, -15))
    c.draw(E(615, 760, 48, 68, 15))


def fox(c):
    tail = E(735, 680, 125, 230, 32)
    c.draw(tail)
    c.clip_begin(tail)
    c.draw(P(scallop_d(860, 470, 140, 140, 7, 1.2)), "light", c.DW)
    c.clip_end()
    c.outline(tail)
    c.sitter(by=752, footf="dark", armf="dark", pads=False)
    for sx in (-1, 1):
        c.draw(P(f"M{500+sx*200},360 L{500+sx*205},150 Q{500+sx*190},140 {500+sx*175},150 L{500+sx*70},255 Z"))
        c.draw(P(f"M{500+sx*175},320 L{500+sx*182},200 L{500+sx*110},260 Z"), "dark", c.DW)
    head = P("M500,625 C410,625 268,570 268,450 C268,320 380,232 500,232 C620,232 732,320 732,450 C732,570 590,625 500,625Z")
    c.draw(head)
    c.clip_begin(head)
    c.draw(P("M260,465 Q350,455 430,520 Q460,480 500,470 Q540,480 570,520 Q650,455 740,465 L740,700 L260,700Z"), "light", c.DW)
    c.clip_end()
    c.outline(head)
    c.face(500, 420, sp=95, ny=100, cdy=95, cdx=150, nose=(18, 12))


def koala(c):
    c.sitter(by=752, arms=False)
    # eucalyptus sprig
    c.line("M560,900 C580,800 600,700 640,600", c.DW * 1.1)
    for (x, y, r) in ((585, 790, -40), (625, 700, 40), (600, 740, -50), (645, 620, -30), (565, 840, 40)):
        c.draw(E(x + (28 if r > 0 else -28), y, 22, 42, r), "leaf", c.DW)
    for sx in (-1, 1):
        c.draw(P(scallop_d(500 + sx * 205, 300, 100, 100, 10, 1.1)))
        c.draw(P(scallop_d(500 + sx * 205, 305, 55, 55, 8, 1.1)), "light", c.DW)
    c.draw(E(500, 425, 218, 192))
    c.eye(405, 410, 28, 36)
    c.eye(595, 410, 28, 36)
    c.fill(E(500, 470, 46, 62), "ink")
    c.fill(E(488, 440, 12, 16), "white")
    c.cheeks(500, 495, 150)
    c.mouth(500, 548, "smile", 0.7)
    c.draw(E(410, 730, 46, 68, -30))
    c.draw(E(600, 715, 46, 68, 30))


def zebra(c):
    body = E(500, 755, 185, 170)

    def stripes():
        for sx in (-1, 1):
            for y in (640, 710, 780, 850):
                c.draw(P(f"M{500+sx*200},{y-22} Q{500+sx*95},{y+6} {500+sx*200},{y+24}Z"), "dark", c.DW * 0.8)
    c.patterned(body, "body", stripes)
    c.draw(E(500, 780, 110, 105), "light", c.DW)
    for sx in (-1, 1):
        fx, fy = 500 + sx * 92, 900
        c.draw(E(fx, fy, 74, 50))
        c.clip_begin(E(fx, fy, 74, 50))
        c.draw(R(fx - 80, fy + 10, 160, 60), "hoof", c.DW)
        c.clip_end()
        c.outline(E(fx, fy, 74, 50))
    for sx in (-1, 1):
        c.draw(E(500 + sx * 115, 190, 40, 82, sx * 25))
        c.draw(E(500 + sx * 115, 195, 18, 52, sx * 25), "pink", c.DW)
    head = E(500, 375, 175, 168)

    def hstripes():
        for sx in (-1, 1):
            for y in (290, 350, 410):
                c.draw(P(f"M{500+sx*190},{y-20} Q{500+sx*105},{y} {500+sx*190},{y+22}Z"), "dark", c.DW * 0.8)
    c.patterned(head, "body", hstripes)
    c.draw(E(500, 500, 132, 92), "light")
    c.fill(E(458, 490, 14, 10), "ink")
    c.fill(E(542, 490, 14, 10), "ink")
    c.mouth(500, 530, "smile", 0.9)
    c.draw(P("M420,225 Q430,140 470,170 Q490,110 520,165 Q560,130 575,215 Q500,250 420,225Z"), "dark")
    c.face(500, 360, sp=78, er=(28, 36), nose=None, mouth="none", cdy=55, cdx=118)


def hippo(c):
    c.draw(E(500, 800, 270, 165))
    c.union([E(500, 360, 190, 165), E(500, 535, 250, 150)], "body")
    for sx in (-1, 1):
        c.draw(E(500 + sx * 140, 215, 40, 30, sx * 20))
        c.draw(E(500 + sx * 140, 218, 20, 14, sx * 20), "pink", c.DW)
    c.fill(E(500, 360, 186, 160))
    c.line("M300,470 Q500,430 700,470", c.DW * 0.6, color="none")
    c.fill(E(440, 480, 20, 14), "ink")
    c.fill(E(560, 480, 20, 14), "ink")
    c.line("M370,570 Q500,650 630,570")
    c.draw(R(455, 600, 30, 30, 6), "white", c.DW * 0.8)
    c.draw(R(515, 600, 30, 30, 6), "white", c.DW * 0.8)
    c.face(500, 345, sp=78, er=(28, 36), nose=None, mouth="none", cdy=140, cdx=180)
    # water
    c.draw(P(waves_d(860)), "water")
    c.line("M170,920 Q210,900 250,920 M680,915 Q720,895 760,915 M430,940 Q470,920 510,940", c.DW * 0.8)
    c.draw(C(250, 780, 22), "white", c.DW * 0.8)
    c.draw(C(800, 760, 15), "white", c.DW * 0.8)


def rhino(c):
    c.sitter(by=755, pads=False, toes=True, belly=None)
    for sx in (-1, 1):
        c.draw(E(500 + sx * 150, 240, 40, 72, sx * 32))
        c.draw(E(500 + sx * 150, 245, 18, 45, sx * 32), "pink", c.DW)
    c.draw(E(500, 410, 220, 190))
    c.draw(E(500, 520, 142, 92), "light")
    c.draw(P("M455,470 Q465,330 525,295 Q515,400 548,470 Z"), "extra")
    c.draw(P("M478,330 Q488,270 515,258 Q512,300 525,325Z"), "extra", c.DW)
    c.fill(E(450, 530, 14, 10), "ink")
    c.fill(E(550, 530, 14, 10), "ink")
    c.mouth(500, 565, "smile", 1.0)
    c.face(500, 405, sp=110, nose=None, mouth="none", cdy=80, cdx=165)


def deer(c):
    body = E(500, 752, 185, 170)
    c.tube("M660,700 L700,670", 30)

    def spots():
        for x, y in ((360, 650), (330, 720), (640, 650), (670, 720), (600, 610), (400, 610)):
            c.draw(C(x, y, 16), "light", c.DW * 0.8)
    c.patterned(body, "body", spots)
    c.draw(E(500, 780, 110, 105), "light", c.DW)
    for sx in (-1, 1):
        fx, fy = 500 + sx * 92, 900
        c.draw(E(fx, fy, 74, 50))
        c.clip_begin(E(fx, fy, 74, 50))
        c.draw(R(fx - 80, fy + 10, 160, 60), "hoof", c.DW)
        c.clip_end()
        c.outline(E(fx, fy, 74, 50))
    for sx in (-1, 1):
        c.draw(E(500 + sx * 215, 300, 115, 52, sx * -28))
        c.draw(E(500 + sx * 220, 302, 72, 26, sx * -28), "pink", c.DW)
    c.draw(E(500, 410, 188, 172))
    c.draw(E(500, 500, 82, 58), "light", c.DW)
    c.face(500, 400, sp=80, er=(30, 40), ny=72, nose=(20, 14), cdy=72, cdx=125, lashes=True)
    # flower crown
    for i, (x, y) in enumerate(((345, 290), (420, 252), (500, 240), (580, 252), (655, 290))):
        fl = "extra" if i % 2 == 0 else "extra2"
        for k in range(5):
            a = math.radians(k * 72 - 90)
            c.draw(C(x + 20 * math.cos(a), y + 20 * math.sin(a), 15), fl, c.DW * 0.8)
        c.draw(C(x, y, 11), "light", c.DW * 0.8)


def squirrel(c):
    tail = P("M600,860 C800,900 900,720 800,580 C730,480 770,360 880,380 C860,260 690,260 670,400 "
             "C655,500 720,600 640,700 Z")
    c.draw(tail)
    c.line("M720,700 C780,640 760,560 730,500", c.DW * 0.8)
    c.line("M760,330 C720,330 700,380 710,420", c.DW * 0.8)
    c.sitter(cx=450, by=760, bw=170, bh=160, arms=False)
    for sx in (-1, 1):
        c.draw(P(f"M{450+sx*170},330 L{450+sx*160},190 L{450+sx*70},260 Z"))
        c.draw(P(f"M{450+sx*150},300 L{450+sx*148},220 L{450+sx*100},262 Z"), "pink", c.DW)
        c.line(f"M{450+sx*160},190 L{450+sx*175},158 M{450+sx*160},190 L{450+sx*150},156", c.DW * 0.8)
    c.draw(E(450, 430, 200, 180))
    c.draw(E(450, 510, 80, 52), "light", c.DW)
    c.face(450, 420, sp=85, ny=68, cdy=78, cdx=135, nose=(15, 10))
    # acorn
    c.draw(E(450, 735, 58, 68), "extra")
    c.draw(P("M385,700 Q450,640 515,700 Q450,690 385,700Z"), "extra2")
    c.draw(P("M385,705 C385,650 515,650 515,705 Z"), "extra2")
    c.line("M410,690 L425,665 M440,692 L450,662 M470,692 L478,664 M495,694 L500,672", c.DW * 0.7)
    c.tube("M450,648 Q455,630 470,622", 10, "extra2", c.DW * 0.8)
    c.draw(E(380, 745, 44, 60, -25))
    c.draw(E(520, 745, 44, 60, 25))


def hedgehog(c):
    c.draw(P(spikes_d(500, 540, 300, 380, 22, 150, 390)), "dark")
    c.draw(E(500, 560, 300, 300), "dark", 0)
    for a in range(170, 380, 22):
        r1, r2 = 200, 270
        x1, y1 = 500 + r1 * math.cos(math.radians(a)), 540 + r1 * math.sin(math.radians(a))
        x2, y2 = 500 + r2 * math.cos(math.radians(a)), 540 + r2 * math.sin(math.radians(a))
        c.line(f"M{f(x1)},{f(y1)} L{f(x2)},{f(y2)}", c.DW * 0.8)
    c.draw(E(500, 770, 190, 150), "light")
    for sx in (-1, 1):
        c.draw(E(500 + sx * 92, 905, 70, 44))
    c.draw(E(500, 500, 215, 180), "light")
    for sx in (-1, 1):
        c.draw(C(500 + sx * 150, 360, 40), "light")
        c.draw(C(500 + sx * 150, 362, 20), "pink", c.DW)
    c.fill(E(500, 500, 211, 176), "light")
    c.face(500, 490, sp=88, ny=55, cdy=72, cdx=140, nose=(22, 16))
    # apple
    c.union([C(470, 760, 70), C(530, 760, 70)], "extra")
    c.line("M500,700 Q505,680 515,665", c.DW)
    c.draw(E(545, 675, 32, 16, -25), "leaf", c.DW)
    c.line("M455,730 Q445,745 450,765", c.DW * 0.7)
    c.draw(E(400, 760, 44, 58, -25), "light")
    c.draw(E(600, 760, 44, 58, 25), "light")


def penguin(c):
    for sx in (-1, 1):
        c.draw(E(500 + sx * 250, 610, 55, 140, sx * -22), "dark")
        c.draw(E(500 + sx * 92, 905, 78, 36), "extra")
    body = E(500, 545, 250, 360)
    c.draw(body, "dark")
    c.union([C(430, 400, 112), C(570, 400, 112), E(500, 650, 192, 240)], "light")
    c.fill(C(426, 400, 108), "light")
    c.fill(C(574, 400, 108), "light")
    c.fill(E(500, 650, 188, 236), "light")
    c.face(500, 395, sp=75, er=(30, 38), nose=None, mouth="none", cdy=65, cdx=120)
    c.draw(P("M465,445 Q500,425 535,445 Q500,490 465,445Z"), "extra", c.DW)
    # scarf
    c.clip_begin(body)
    c.draw(P("M240,555 Q500,640 760,555 L760,620 Q500,705 240,620Z"), "extra2")
    for x in (330, 420, 510, 600, 690):
        c.line(f"M{x},{580 + (25 if 380 < x < 640 else 10)} L{x},{640 + (25 if 380 < x < 640 else 10)}", c.DW * 0.7)
    c.clip_end()
    c.outline(body)
    c.draw(P("M600,620 L640,770 L700,750 L660,612Z"), "extra2")
    c.line("M618,690 L670,680", c.DW * 0.7)


def owl(c):
    c.tube("M-150,890 L1150,890", 46, "branch")
    c.draw(E(140, 860, 36, 18, -30), "leaf", c.DW)
    c.draw(E(860, 860, 36, 18, 30), "leaf", c.DW)
    for sx in (-1, 1):
        c.draw(P(f"M{500+sx*215},350 L{500+sx*230},175 L{500+sx*90},280 Z"))
    body = E(500, 560, 245, 320)
    c.draw(body)
    c.draw(E(500, 715, 150, 150), "light", c.DW)
    for y in (650, 720, 790):
        for x in (430, 500, 570) if y != 720 else (465, 535):
            c.line(f"M{x-22},{y} Q{x},{y+22} {x+22},{y}", c.DW * 0.8)
    for sx in (-1, 1):
        c.draw(E(500 + sx * 230, 640, 62, 150, sx * -12))
        c.line(f"M{500+sx*220},580 Q{500+sx*245},600 {500+sx*262},580 M{500+sx*220},640 Q{500+sx*245},660 {500+sx*262},640", c.DW * 0.7)
    c.draw(C(408, 430, 108), "light")
    c.draw(C(592, 430, 108), "light")
    c.eye(408, 430, 50, 56)
    c.eye(592, 430, 50, 56)
    c.draw(P("M475,480 L525,480 L500,530Z"), "extra", c.DW)
    c.cheeks(500, 530, 150)
    for sx in (-1, 1):
        for k in (-1, 0, 1):
            c.draw(E(500 + sx * 90 + k * 26, 870, 14, 26), "extra", c.DW * 0.8)


def duckling(c):
    c.draw(P("M720,640 L830,560 L790,690Z"))
    body = E(530, 730, 270, 170)
    c.draw(body)
    c.draw(P("M560,690 C620,640 740,660 760,720 C730,740 700,760 640,770 Q600,760 560,690Z"), "light", c.DW)
    c.line("M640,712 Q670,700 700,718 M610,735 Q650,725 690,745", c.DW * 0.7)
    c.draw(C(420, 420, 195))
    for d in ("M405,232 Q385,170 420,160", "M420,230 Q430,165 470,170", "M395,236 Q350,200 360,175"):
        c.line(d, c.DW)
    c.face(420, 410, sp=80, er=(28, 36), nose=None, mouth="none", cdy=70, cdx=130)
    c.draw(E(420, 495, 82, 34), "extra")
    c.line("M355,495 Q420,512 485,495", c.DW * 0.8)
    c.draw(P(waves_d(830)), "water")
    c.line("M170,900 Q210,880 250,900 M640,900 Q680,880 720,900 M400,935 Q440,915 480,935", c.DW * 0.8)
    c.draw(C(850, 740, 18), "white", c.DW * 0.8)
    c.draw(C(880, 690, 11), "white", c.DW * 0.8)


def chick(c):
    for sx in (-1, 1):
        c.draw(E(500 + sx * 238, 520, 58, 95, sx * 45))
    c.draw(C(500, 560, 245))
    for d in ("M490,318 Q470,250 505,235", "M505,318 Q520,250 560,262", "M480,320 Q430,280 445,250"):
        c.line(d, c.DW)
    c.face(500, 520, sp=82, er=(30, 38), nose=None, mouth="none", cdy=65, cdx=135)
    c.draw(P("M465,570 Q500,548 535,570 Q500,612 465,570Z"), "extra", c.DW)
    c.line("M470,572 L530,572", c.DW * 0.7)
    shell = P("M245,700 L300,650 L355,705 L420,640 L480,700 L540,640 L600,705 L660,648 L720,700 L755,690 "
              "C760,880 650,960 500,960 C350,960 240,880 245,700 Z")
    c.draw(shell, "light")
    c.draw(P(spikes_d(380, 820, 0, 0, 1)), "none", 0)
    c.line("M330,800 L360,830 M600,860 L640,840 L660,870", c.DW * 0.8)
    c.draw(P(heart_d(500, 840, 60)), "pink", c.DW)
    # shell cap on head, tilted
    c.draw(P("M405,345 L440,320 L470,350 L505,315 L540,348 L575,318 L605,345 C600,250 410,250 405,345Z"), "light")


def sheep(c):
    for sx in (-1, 1):
        x = 500 + sx * 85
        leg = R(x - 28, 810, 56, 135, 24)
        c.draw(leg, "skin")
        c.clip_begin(leg)
        c.draw(R(x - 40, 905, 80, 60), "hoof", c.DW)
        c.clip_end()
        c.outline(leg)
    c.draw(P(scallop_d(500, 700, 280, 200, 18, 1.12)), "light")
    for sx in (-1, 1):
        c.draw(E(500 + sx * 165, 415, 80, 36, sx * 22), "skin")
        c.draw(E(500 + sx * 170, 418, 46, 16, sx * 22), "pink", c.DW)
    c.draw(E(500, 430, 152, 170), "skin")
    c.draw(P(scallop_d(500, 295, 150, 68, 10, 1.15)), "light")
    c.face(500, 435, sp=65, er=(28, 36), nose=None, mouth="none", cdy=62, cdx=108)
    c.fill(E(475, 510, 10, 8), "ink")
    c.fill(E(525, 510, 10, 8), "ink")
    c.mouth(500, 530, "smile", 0.8)


def cow(c):
    c.tube("M660,830 C720,830 740,780 740,740", 22)
    c.draw(P(scallop_d(742, 725, 28, 28, 6, 1.2)), "dark")
    body = E(500, 752, 185, 170)

    def patches():
        c.draw(P(scallop_d(360, 680, 70, 60, 7, 1.3)), "dark", c.DW)
        c.draw(P(scallop_d(660, 800, 60, 70, 7, 1.3)), "dark", c.DW)
    c.patterned(body, "body", patches)
    c.draw(E(500, 785, 110, 100), "light", c.DW)
    for sx in (-1, 1):
        fx, fy = 500 + sx * 92, 900
        c.draw(E(fx, fy, 74, 50))
        c.clip_begin(E(fx, fy, 74, 50))
        c.draw(R(fx - 80, fy + 10, 160, 60), "hoof", c.DW)
        c.clip_end()
        c.outline(E(fx, fy, 74, 50))
    c.tube("M380,590 Q500,640 620,590", 30, "extra")
    c.draw(P("M465,615 L535,615 L555,690 L445,690Z"), "extra2")
    c.draw(C(500, 698, 14), "extra2", c.DW * 0.8)
    for sx in (-1, 1):
        c.draw(P(f"M{500+sx*110},250 C{500+sx*130},180 {500+sx*180},170 {500+sx*190},195 C{500+sx*160},205 {500+sx*150},240 {500+sx*150},270Z"), "horn")
        c.draw(E(500 + sx * 225, 340, 82, 38, sx * 18))
        c.draw(E(500 + sx * 230, 342, 48, 18, sx * 18), "pink", c.DW)
    head = E(500, 380, 200, 178)
    c.patterned(head, "body", lambda: c.draw(P(scallop_d(600, 330, 85, 75, 8, 1.3)), "dark", c.DW))
    c.draw(P(scallop_d(500, 220, 50, 28, 5, 1.2)), "dark", c.DW)
    c.draw(E(500, 515, 168, 98), "pink")
    c.fill(E(445, 500, 20, 15), "ink")
    c.fill(E(555, 500, 20, 15), "ink")
    c.mouth(500, 545, "smile", 1.0)
    c.face(500, 370, sp=90, er=(30, 38), nose=None, mouth="none", cdy=55, cdx=150, cheeks=False)


def pony(c):
    c.draw(P("M660,800 C760,800 800,700 760,620 C820,690 830,800 760,880 C730,910 690,900 670,870Z"), "dark")
    c.line("M700,830 C750,800 770,750 765,700", c.DW * 0.7)
    c.sitter(by=752, pads=False, hooves=True, belly="light")
    for sx in (-1, 1):
        c.draw(E(500 + sx * 120, 190, 40, 80, sx * 22))
        c.draw(E(500 + sx * 120, 195, 18, 50, sx * 22), "pink", c.DW)
    # side mane
    c.draw(P("M330,260 C250,330 260,440 300,520 C270,560 280,620 330,640 L380,600 C340,500 340,380 380,280Z"), "dark")
    c.draw(E(500, 380, 178, 195))
    c.draw(E(500, 520, 132, 88), "light")
    c.fill(E(458, 510, 13, 10), "ink")
    c.fill(E(542, 510, 13, 10), "ink")
    c.mouth(500, 545, "smile", 0.9)
    c.draw(P("M360,280 C380,190 470,160 530,180 C600,170 650,230 640,280 C610,250 590,250 570,300 "
             "C550,250 520,240 500,300 C480,250 440,240 420,300 C400,260 380,260 360,280Z"), "dark")
    c.face(500, 380, sp=80, er=(30, 40), nose=None, mouth="none", cdy=62, cdx=125, lashes=True)
    c.draw(P(star_d(615, 230, 34, 16)), "extra", c.DW)


def turtle(c):
    c.tube("M155,720 L110,745", 30)
    for x in (250, 400, 560):
        c.draw(E(x, 790, 60, 55), "skin")
    c.tube("M650,690 C700,650 730,620 760,590", 90, "skin")
    shell = P("M140,720 C140,420 680,420 680,720 Z")

    def hexes():
        hx = "M330,560 L410,520 L490,560 L490,640 L410,680 L330,640Z"
        c.draw(P(hx), "light", c.DW)
        for d in ("M330,560 L250,520", "M490,560 L570,520", "M410,520 L410,440", "M330,640 L250,720",
                  "M490,640 L570,720", "M410,680 L410,730", "M250,520 L200,600", "M570,520 L620,600"):
            c.line(d)
    c.patterned(shell, "body", hexes)
    c.draw(R(115, 690, 590, 58, 29), "light")
    c.draw(C(785, 540, 130), "skin")
    c.face(785, 530, sp=55, er=(26, 34), nose=None, mouth="smile", ny=55, cdy=55, cdx=90, mouth_s=0.8)
    for x in (200, 860):
        for k in range(3):
            c.line(f"M{x+k*16-16},{880} Q{x+k*16-10},{850} {x+k*16-4},{830}", c.DW * 0.8)


def dolphin(c):
    c.draw(P(waves_d(800)), "water")
    c.line("M160,880 Q200,860 240,880 M560,880 Q600,860 640,880 M360,930 Q400,910 440,930 M760,930 Q800,910 840,930", c.DW * 0.8)
    c.draw(P("M610,290 C620,220 650,180 700,170 C690,230 690,270 700,310Z"))
    c.draw(P("M760,640 C760,690 730,720 690,740 C740,760 790,750 820,720 C850,760 890,770 930,760 "
             "C900,730 870,700 840,690 C830,670 800,650 790,630Z"))
    body = P("M150,430 C180,330 330,270 480,280 C650,290 770,400 800,560 C810,610 800,650 785,680 "
             "C750,620 700,540 620,500 C520,450 420,450 320,470 C260,482 200,490 165,480 C140,470 140,450 150,430Z")
    c.draw(body)
    c.clip_begin(body)
    c.draw(P("M140,450 C250,460 330,430 430,430 C560,430 680,480 790,640 L800,700 L100,700Z"), "light", c.DW)
    c.clip_end()
    c.outline(body)
    c.draw(P("M450,470 C440,530 460,580 500,600 C510,560 520,520 520,480Z"))
    c.eye(320, 380, 28, 36)
    c.line("M170,455 Q220,470 255,440")
    c.draw(E(370, 430, 28, 16), "pink", c.DW)
    for (x, y, r) in ((140, 330, 20), (110, 270, 13), (150, 220, 9)):
        c.draw(C(x, y, r), "white", c.DW * 0.8)
    for (x, y) in ((820, 770), (870, 740), (150, 770)):
        c.draw(E(x, y, 12, 18), "water", c.DW * 0.8)


def octopus(c):
    arms = ["M360,520 C300,640 200,650 170,740 C150,810 210,840 240,800",
            "M410,560 C390,680 330,760 330,850 C330,910 390,920 400,870",
            "M470,580 C470,700 450,800 470,900",
            "M530,580 C530,700 550,800 530,900",
            "M590,560 C610,680 670,760 670,850 C670,910 610,920 600,870",
            "M640,520 C700,640 800,650 830,740 C850,810 790,840 760,800"]
    for d in arms:
        c.tube(d, 64)
    for (x, y) in ((205, 760), (335, 830), (470, 820), (530, 820), (665, 830), (795, 760)):
        c.draw(C(x, y, 11), "light", c.DW * 0.7)
    c.draw(E(500, 390, 255, 235))
    for (x, y, r) in ((360, 260, 22), (420, 220, 14), (640, 280, 18)):
        c.draw(C(x, y, r), "light", c.DW * 0.8)
    c.face(500, 430, sp=95, er=(32, 40), nose=None, mouth="smile", ny=55, cdy=65, cdx=150)
    for (x, y, r) in ((840, 230, 24), (880, 160, 14), (130, 300, 18), (160, 230, 11)):
        c.draw(C(x, y, r), "white", c.DW * 0.8)


def butterfly(c):
    for sx in (-1, 1):
        up = E(500 + sx * 200, 360, 200, 165, sx * 30)
        c.draw(up, "body")
        c.draw(E(500 + sx * 225, 340, 95, 75, sx * 30), "extra", c.DW)
        c.draw(C(500 + sx * 300, 290, 30), "light", c.DW)
        c.draw(C(500 + sx * 150, 440, 22), "light", c.DW)
        lo = E(500 + sx * 165, 620, 140, 125, sx * -30)
        c.draw(lo, "extra2")
        c.draw(P(heart_d(500 + sx * 180, 640, 95)), "light", c.DW)
        c.draw(C(500 + sx * 250, 700, 18), "extra", c.DW)
    c.draw(E(500, 600, 52, 230), "dark")
    for y in (500, 580, 660, 740):
        c.line(f"M{460},{y} Q500,{y+16} 540,{y}", c.DW * 0.8)
    for sx in (-1, 1):
        c.line(f"M{500+sx*30},240 C{500+sx*50},150 {500+sx*110},120 {500+sx*130},150")
        c.draw(C(500 + sx * 132, 152, 20), "extra")
    c.draw(C(500, 320, 100), "body")
    c.face(500, 315, sp=42, er=(18, 24), nose=None, mouth="smile", ny=38, cdy=38, cdx=68, mouth_s=0.55)


def camel(c):
    c.draw(E(410, 880, 110, 45))
    c.tube("M820,720 C860,750 870,800 865,840", 20)
    c.draw(P(scallop_d(866, 850, 24, 24, 6, 1.2)), "dark")
    body = P("M260,760 C260,650 380,610 450,620 C480,500 700,480 740,610 C820,630 850,700 840,790 "
             "C830,880 760,910 560,910 C360,910 260,870 260,760Z")
    c.draw(body)
    c.clip_begin(body)
    c.draw(P("M470,560 C520,520 680,520 720,580 L760,720 Q610,760 440,720Z"), "extra2")
    c.clip_end()
    c.outline(body)
    for x in (470, 530, 590, 650, 710, 755):
        y = 720 + (0.0)
        c.line(f"M{x},{722 if x < 740 else 720} L{x},{760}", c.DW * 0.7)
        c.draw(C(x, 768, 10), "extra", c.DW * 0.7)
    c.draw(P(heart_d(600, 640, 70)), "extra", c.DW)
    c.draw(E(700, 885, 120, 45))
    c.draw(P("M250,470 C250,580 270,680 330,760 L460,730 C420,640 410,560 410,460 Z"))
    for sx in (-1, 1):
        c.draw(E(330 + sx * 125, 270, 40, 26, sx * 25))
    c.draw(E(330, 360, 158, 140))
    c.draw(E(330, 455, 112, 70), "light")
    c.fill(E(298, 445, 10, 8), "ink")
    c.fill(E(362, 445, 10, 8), "ink")
    c.mouth(330, 475, "smile", 0.8)
    c.draw(P(scallop_d(330, 225, 60, 30, 6, 1.25)), "dark", c.DW)
    c.face(330, 350, sp=70, er=(28, 36), nose=None, mouth="none", cdy=55, cdx=110, lashes=True)


ANIMALS = [
    ("Baby Lion", lion), ("Baby Elephant", elephant), ("Baby Giraffe", giraffe), ("Bunny", bunny),
    ("Panda", panda), ("Kitten", kitten), ("Puppy", puppy), ("Baby Tiger", tiger), ("Monkey", monkey),
    ("Bear", bear), ("Fox", fox), ("Koala", koala), ("Zebra", zebra), ("Hippopotamus", hippo),
    ("Rhinoceros", rhino), ("Baby Deer", deer), ("Squirrel", squirrel), ("Hedgehog", hedgehog),
    ("Penguin", penguin), ("Owl", owl), ("Duckling", duckling), ("Chick", chick), ("Sheep", sheep),
    ("Cow", cow), ("Pony", pony), ("Turtle", turtle), ("Dolphin", dolphin), ("Octopus", octopus),
    ("Butterfly", butterfly), ("Baby Camel", camel),
]


def draw_animal(fn, palette=None, sw=10, dw=7):
    c = Canvas(palette, sw, dw)
    fn(c)
    return c.svg()
