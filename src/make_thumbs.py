"""Draw project-style thumbnails for the service cards.

Original illustrations (no stock photos, no third-party assets), in the site's
brand colours. Each one is a device or screen mockup that shows what the service
delivers. Writes assets/img/services/<slug>.webp at 800x450 (16:9).

Run: python3 src/make_thumbs.py            (all slugs in THUMBS)
     python3 src/make_thumbs.py seo meta-ads  (only these)

Slugs that already have a hand-supplied photo in src/photos/ are skipped, so a
real photo always wins (see make_photos.py).
"""
import math
import os
import random
import sys

from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "img", "services")
PHOTOS = os.path.join(ROOT, "src", "photos")
S = 2                      # supersampling factor
W, H = 800 * S, 500 * S

INK950, INK900, INK800, INK700 = (8, 14, 28), (17, 29, 53), (26, 40, 70), (40, 58, 95)
CYAN, CYAN7 = (36, 200, 255), (10, 111, 153)
VIO, VIO6, VIO3 = (128, 87, 255), (107, 62, 242), (166, 140, 255)
CLOUD, WHITE = (245, 247, 255), (255, 255, 255)
G100, G200, G300, G500 = (233, 237, 247), (215, 221, 236), (169, 179, 203), (90, 100, 128)
OK, WARN, ERR = (15, 143, 95), (240, 170, 40), (230, 80, 100)


def p(v):
    return int(round(v * S))


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def gradient(w, h, c1, c2, horizontal=True):
    g = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(g)
    n = w if horizontal else h
    for i in range(n):
        c = lerp(c1, c2, i / max(1, n - 1))
        if horizontal:
            d.line([(i, 0), (i, h)], fill=c)
        else:
            d.line([(0, i), (w, i)], fill=c)
    return g


class Canvas:
    def __init__(self, seed):
        random.seed(seed)
        self.im = gradient(W, H, INK950, INK800, horizontal=False).convert("RGBA")
        glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)
        gd.ellipse([p(480), p(-160), p(980), p(300)], fill=VIO + (110,))
        gd.ellipse([p(-200), p(260), p(300), p(700)], fill=CYAN + (70,))
        glow = glow.filter(ImageFilter.GaussianBlur(p(90)))
        self.im = Image.alpha_composite(self.im, glow)
        # faint dot grid
        dots = ImageDraw.Draw(self.im, "RGBA")
        for x in range(p(20), W, p(28)):
            for y in range(p(20), H, p(28)):
                dots.ellipse([x, y, x + p(1.6), y + p(1.6)], fill=(255, 255, 255, 18))
        self.d = ImageDraw.Draw(self.im, "RGBA")

    # ---- primitives (coordinates in 800x500 space)
    def rr(self, box, r, fill=None, outline=None, width=1):
        self.d.rounded_rectangle([p(box[0]), p(box[1]), p(box[2]), p(box[3])], radius=p(r),
                                 fill=fill, outline=outline, width=p(width) if outline else 0)

    def shadow(self, box, r=14, alpha=120, blur=22, dy=14):
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(layer).rounded_rectangle(
            [p(box[0]), p(box[1] + dy), p(box[2]), p(box[3] + dy)], radius=p(r), fill=(0, 0, 0, alpha))
        self.im = Image.alpha_composite(self.im, layer.filter(ImageFilter.GaussianBlur(p(blur))))
        self.d = ImageDraw.Draw(self.im, "RGBA")

    def grad_rr(self, box, r, c1=CYAN, c2=VIO):
        x0, y0, x1, y1 = map(p, box)
        g = gradient(max(1, x1 - x0), max(1, y1 - y0), c1, c2).convert("RGBA")
        m = Image.new("L", g.size, 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, g.size[0] - 1, g.size[1] - 1], radius=p(r), fill=255)
        self.im.paste(g, (x0, y0), m)
        self.d = ImageDraw.Draw(self.im, "RGBA")

    def line(self, pts, fill, width=2):
        self.d.line([(p(x), p(y)) for x, y in pts], fill=fill, width=p(width), joint="curve")

    def circle(self, cx, cy, r, fill=None, outline=None, width=1):
        self.d.ellipse([p(cx - r), p(cy - r), p(cx + r), p(cy + r)], fill=fill, outline=outline,
                       width=p(width) if outline else 0)

    def poly(self, pts, fill):
        self.d.polygon([(p(x), p(y)) for x, y in pts], fill=fill)

    def text_lines(self, x, y, widths, h=7, gap=8, fill=G200):
        for w in widths:
            self.rr([x, y, x + w, y + h], h / 2, fill=fill)
            y += h + gap
        return y

    def check(self, cx, cy, r=8, fill=OK):
        self.circle(cx, cy, r, fill=fill)
        self.line([(cx - r * .45, cy), (cx - r * .1, cy + r * .38), (cx + r * .5, cy - r * .35)], WHITE, 2)

    def star(self, cx, cy, r, fill=WARN):
        pts = []
        for i in range(10):
            a = -math.pi / 2 + i * math.pi / 5
            rad = r if i % 2 == 0 else r * .45
            pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
        self.poly(pts, fill)

    def avatar(self, cx, cy, r, c=VIO3):
        self.circle(cx, cy, r, fill=c)
        self.circle(cx, cy - r * .2, r * .38, fill=WHITE + (230,))
        self.d.pieslice([p(cx - r * .7), p(cy + r * .2), p(cx + r * .7), p(cy + r * 1.4)], 180, 360,
                        fill=WHITE + (230,))

    def photo(self, box, r=8, c1=None, c2=None):
        """A placeholder 'image' block: soft gradient with a sun and hills."""
        c1 = c1 or random.choice([(120, 200, 255), (170, 150, 255), (110, 225, 210), (255, 190, 140)])
        c2 = c2 or lerp(c1, INK700, .55)
        self.grad_rr(box, r, c1, c2)
        x0, y0, x1, y1 = box
        w, h = x1 - x0, y1 - y0
        self.circle(x0 + w * .74, y0 + h * .3, min(w, h) * .11, fill=(255, 255, 255, 150))
        self.poly([(x0 + 2, y1 - 2), (x0 + w * .38, y0 + h * .48), (x0 + w * .62, y1 - 2)], (255, 255, 255, 90))
        self.poly([(x0 + w * .4, y1 - 2), (x0 + w * .7, y0 + h * .58), (x1 - 2, y1 - 2)], (255, 255, 255, 60))

    # ---- devices; each returns its content box
    def browser(self, box, dark=False):
        self.shadow(box)
        bg = INK900 if dark else WHITE
        self.rr(box, 14, fill=bg)
        x0, y0, x1, _ = box
        self.rr([x0, y0, x1, y0 + 30], 14, fill=INK800 if dark else G100)
        self.d.rectangle([p(x0), p(y0 + 18), p(x1), p(y0 + 30)], fill=INK800 if dark else G100)
        for i, c in enumerate([ERR, WARN, OK]):
            self.circle(x0 + 18 + i * 15, y0 + 15, 4.5, fill=c)
        self.rr([x0 + 70, y0 + 8, x1 - 70, y0 + 22], 7, fill=INK700 if dark else WHITE)
        return [x0 + 14, y0 + 42, x1 - 14, box[3] - 14]

    def phone(self, box):
        self.shadow(box, r=26)
        self.rr(box, 26, fill=INK950)
        x0, y0, x1, y1 = box
        inner = [x0 + 7, y0 + 7, x1 - 7, y1 - 7]
        self.rr(inner, 20, fill=WHITE)
        self.rr([(x0 + x1) / 2 - 22, y0 + 12, (x0 + x1) / 2 + 22, y0 + 20], 4, fill=INK950)
        return [inner[0] + 10, inner[1] + 22, inner[2] - 10, inner[3] - 10]

    def laptop(self, box):
        x0, y0, x1, y1 = box
        self.shadow([x0, y0, x1, y1 + 14], r=12)
        self.rr([x0, y0, x1, y1], 12, fill=INK950)
        screen = [x0 + 10, y0 + 10, x1 - 10, y1 - 8]
        self.rr(screen, 6, fill=WHITE)
        self.poly([(x0 - 36, y1), (x1 + 36, y1), (x1 + 24, y1 + 14), (x0 - 24, y1 + 14)], (200, 208, 228))
        self.rr([(x0 + x1) / 2 - 40, y1, (x0 + x1) / 2 + 40, y1 + 5], 2, fill=G300)
        return [screen[0] + 10, screen[1] + 10, screen[2] - 10, screen[3] - 10]

    def panel(self, box, dark=False, r=14):
        self.shadow(box, r=r, alpha=90)
        self.rr(box, r, fill=INK900 if dark else WHITE)
        return [box[0] + 16, box[1] + 16, box[2] - 16, box[3] - 16]

    # ---- reusable content
    def nav(self, c, dark=False):
        x0, y0, x1, _ = c
        self.grad_rr([x0, y0, x0 + 22, y0 + 14], 4)
        for i in range(4):
            self.rr([x1 - 170 + i * 34, y0 + 4, x1 - 146 + i * 34, y0 + 10], 3, fill=INK700 if dark else G200)
        self.grad_rr([x1 - 30, y0, x1, y0 + 14], 7)

    def chart_line(self, box, color=CYAN, fill_alpha=50, up=True, pts=9):
        x0, y0, x1, y1 = box
        ys, v = [], .75
        for i in range(pts):
            v = max(.08, min(.92, v - (.07 if up else 0) + random.uniform(-.06, .07)))
            ys.append(v)
        coords = [(x0 + (x1 - x0) * i / (pts - 1), y0 + (y1 - y0) * ys[i]) for i in range(pts)]
        self.poly(coords + [(x1, y1), (x0, y1)], color + (fill_alpha,))
        self.line(coords, color, 3)
        self.circle(*coords[-1], 5, fill=WHITE, outline=color, width=2.5)

    def chart_bars(self, box, n=7, colors=(VIO, CYAN), rising=True):
        x0, y0, x1, y1 = box
        bw = (x1 - x0) / (n * 1.6)
        for i in range(n):
            t = (i + 1) / n if rising else random.uniform(.3, 1)
            hgt = (y1 - y0) * max(.15, min(1, t * .85 + random.uniform(-.08, .12)))
            bx = x0 + i * bw * 1.6
            self.rr([bx, y1 - hgt, bx + bw, y1], 4, fill=colors[i % len(colors)])

    def kpis(self, c, n=3, dark=False):
        x0, y0, x1, _ = c
        w = (x1 - x0 - (n - 1) * 10) / n
        for i in range(n):
            bx = x0 + i * (w + 10)
            self.rr([bx, y0, bx + w, y0 + 52], 10, fill=INK800 if dark else CLOUD)
            self.rr([bx + 10, y0 + 12, bx + w * .5, y0 + 18], 3, fill=G300)
            self.rr([bx + 10, y0 + 28, bx + w * .72, y0 + 40], 5, fill=[VIO, CYAN, OK][i % 3])
        return y0 + 64


# ------------------------------------------------------------------ scenes
def website_development(cv):
    c = cv.laptop([150, 70, 560, 340])
    cv.nav(c)
    cv.text_lines(c[0], c[1] + 40, [190, 150], h=14, gap=10, fill=INK900)
    cv.text_lines(c[0], c[1] + 96, [170, 140], h=6, gap=7, fill=G300)
    cv.grad_rr([c[0], c[1] + 132, c[0] + 74, c[1] + 152], 10)
    cv.photo([c[0] + 220, c[1] + 34, c[2], c[1] + 160], 10)
    for i in range(3):
        cv.rr([c[0] + i * 120, c[1] + 176, c[0] + i * 120 + 110, c[3]], 8, fill=CLOUD)
    p = cv.phone([590, 140, 690, 360])
    cv.photo([p[0], p[1], p[2], p[1] + 70], 8)
    cv.text_lines(p[0], p[1] + 82, [70, 50], h=8, gap=7, fill=INK900)
    cv.text_lines(p[0], p[1] + 115, [76, 60, 68], h=5, gap=6, fill=G300)
    cv.grad_rr([p[0], p[3] - 22, p[2], p[3]], 11)


def ecommerce_development(cv):
    c = cv.browser([90, 60, 560, 420])
    cv.nav(c)
    w = (c[2] - c[0] - 20) / 3
    for r in range(2):
        for i in range(3):
            x = c[0] + i * (w + 10)
            y = c[1] + 30 + r * 155
            cv.rr([x, y, x + w, y + 145], 10, fill=CLOUD)
            cv.photo([x + 8, y + 8, x + w - 8, y + 90], 8)
            cv.text_lines(x + 10, y + 100, [w * .7], h=7, fill=INK900)
            cv.rr([x + 10, y + 120, x + 50, y + 132], 6, fill=VIO)
            cv.circle(x + w - 20, y + 126, 9, fill=CYAN)
    pn = cv.panel([520, 210, 730, 440])
    cv.rr([pn[0], pn[1], pn[0] + 80, pn[1] + 10], 5, fill=INK900)
    for i in range(3):
        y = pn[1] + 26 + i * 44
        cv.photo([pn[0], y, pn[0] + 34, y + 34], 6)
        cv.text_lines(pn[0] + 44, y + 6, [90, 60], h=6, gap=8)
    cv.grad_rr([pn[0], pn[3] - 28, pn[2], pn[3]], 14)
    cv.check(pn[2] - 14, pn[3] - 14, 7, fill=WHITE + (0,))


def custom_software_development(cv):
    c = cv.browser([70, 60, 600, 430])
    cv.rr([c[0], c[1], c[0] + 92, c[3]], 10, fill=INK900)
    for i in range(6):
        cv.rr([c[0] + 14, c[1] + 18 + i * 26, c[0] + 78, c[1] + 26 + i * 26], 4,
              fill=CYAN if i == 1 else INK700)
    a = [c[0] + 106, c[1], c[2], c[3]]
    y = cv.kpis(a)
    cv.rr([a[0], y, a[0] + 250, a[3]], 10, fill=CLOUD)
    cv.chart_line([a[0] + 14, y + 20, a[0] + 236, a[3] - 14])
    for i in range(5):
        cv.rr([a[0] + 262, y + i * 40, a[2], y + i * 40 + 32], 8, fill=CLOUD)
        cv.rr([a[0] + 272, y + i * 40 + 12, a[0] + 330, y + i * 40 + 20], 4, fill=G300)
        cv.rr([a[2] - 46, y + i * 40 + 10, a[2] - 10, y + i * 40 + 22], 6, fill=[OK, CYAN, VIO][i % 3])
    pn = cv.panel([560, 250, 740, 440], dark=True)
    for i, col in enumerate([CYAN, VIO3, OK, WARN, G300, CYAN]):
        cv.rr([pn[0] + (i % 2) * 14, pn[1] + i * 25, pn[0] + 60 + random.randint(20, 80), pn[1] + i * 25 + 8], 4,
              fill=col)


def web_app_development(cv):
    c = cv.browser([80, 50, 640, 430], dark=True)
    cv.nav(c, dark=True)
    y = cv.kpis([c[0], c[1] + 30, c[2], c[3]], n=4, dark=True)
    cv.rr([c[0], y, c[0] + 330, c[3]], 10, fill=INK800)
    cv.chart_bars([c[0] + 18, y + 24, c[0] + 312, c[3] - 16])
    cv.rr([c[0] + 342, y, c[2], c[3]], 10, fill=INK800)
    cx, cy, r = (c[0] + 342 + c[2]) / 2, (y + c[3]) / 2, 62
    cv.d.pieslice([p(cx - r), p(cy - r), p(cx + r), p(cy + r)], -90, 130, fill=CYAN)
    cv.d.pieslice([p(cx - r), p(cy - r), p(cx + r), p(cy + r)], 130, 220, fill=VIO)
    cv.d.pieslice([p(cx - r), p(cy - r), p(cx + r), p(cy + r)], 220, 270, fill=VIO3)
    cv.circle(cx, cy, r * .58, fill=INK800)
    pn = cv.panel([600, 300, 750, 450])
    for i in range(3):
        cv.avatar(pn[0] + 14, pn[1] + 14 + i * 40, 13, c=[VIO, CYAN, OK][i])
        cv.text_lines(pn[0] + 36, pn[1] + 6 + i * 40, [70, 46], h=6, gap=6)


def mobile_app_development(cv):
    for k, (x, y) in enumerate([(160, 70), (330, 40), (500, 90)]):
        s = cv.phone([x, y, x + 150, y + 330])
        if k == 0:
            cv.grad_rr([s[0], s[1], s[2], s[1] + 120], 12)
            cv.circle((s[0] + s[2]) / 2, s[1] + 60, 26, fill=(255, 255, 255, 170))
            cv.text_lines(s[0], s[1] + 138, [100, 80], h=10, gap=9, fill=INK900)
            cv.text_lines(s[0], s[1] + 182, [110, 96, 70], h=6, gap=7, fill=G300)
            cv.grad_rr([s[0], s[3] - 30, s[2], s[3]], 15)
        elif k == 1:
            cv.text_lines(s[0], s[1] + 4, [80], h=10, fill=INK900)
            for i in range(4):
                yy = s[1] + 30 + i * 62
                cv.rr([s[0], yy, s[2], yy + 54], 12, fill=CLOUD)
                cv.photo([s[0] + 8, yy + 8, s[0] + 46, yy + 46], 8)
                cv.text_lines(s[0] + 56, yy + 14, [50, 34], h=6, gap=8)
            cv.rr([s[0], s[3] - 26, s[2], s[3]], 12, fill=INK900)
            for i in range(4):
                cv.circle(s[0] + 18 + i * 30, s[3] - 13, 5, fill=CYAN if i == 0 else G500)
        else:
            cv.rr([s[0], s[1], s[2], s[1] + 120], 12, fill=CLOUD)
            cv.chart_line([s[0] + 8, s[1] + 14, s[2] - 8, s[1] + 108], color=VIO)
            for i in range(3):
                cv.rr([s[0], s[1] + 134 + i * 36, s[2], s[1] + 162 + i * 36], 10, fill=CLOUD)
                cv.check(s[0] + 16, s[1] + 148 + i * 36, 7)
                cv.rr([s[0] + 32, s[1] + 145 + i * 36, s[0] + 96, s[1] + 151 + i * 36], 3, fill=G300)


def business_tools(cv):
    c = cv.browser([70, 60, 600, 430])
    cv.nav(c)
    fm = [c[0], c[1] + 30, c[0] + 190, c[3]]
    cv.rr(fm, 10, fill=CLOUD)
    for i in range(4):
        cv.rr([fm[0] + 12, fm[1] + 14 + i * 50, fm[0] + 70, fm[1] + 20 + i * 50], 3, fill=G300)
        cv.rr([fm[0] + 12, fm[1] + 26 + i * 50, fm[2] - 12, fm[1] + 48 + i * 50], 6, fill=WHITE, outline=G200)
    cv.grad_rr([fm[0] + 12, fm[3] - 36, fm[2] - 12, fm[3] - 12], 12)
    t = [c[0] + 204, c[1] + 30, c[2], c[3]]
    cv.rr([t[0], t[1], t[2], t[1] + 26], 8, fill=INK900)
    for i in range(7):
        y = t[1] + 34 + i * 36
        cv.rr([t[0], y, t[2], y + 30], 6, fill=CLOUD if i % 2 == 0 else WHITE)
        cv.rr([t[0] + 10, y + 12, t[0] + 80, y + 18], 3, fill=G300)
        cv.rr([t[0] + 110, y + 12, t[0] + 170, y + 18], 3, fill=G200)
        cv.rr([t[2] - 60, y + 8, t[2] - 10, y + 22], 7, fill=[OK, WARN, CYAN, VIO][i % 4])
    pn = cv.panel([560, 70, 740, 220], dark=True)
    cv.chart_bars([pn[0], pn[1] + 10, pn[2], pn[3]], n=6)


def crm_setup_management(cv):
    c = cv.browser([60, 50, 690, 440])
    cv.nav(c)
    cols = 4
    w = (c[2] - c[0] - (cols - 1) * 12) / cols
    for i in range(cols):
        x = c[0] + i * (w + 12)
        cv.rr([x, c[1] + 30, x + w, c[3]], 10, fill=CLOUD)
        cv.rr([x + 10, c[1] + 42, x + 70, c[1] + 50], 4, fill=[CYAN, VIO, WARN, OK][i])
        for j in range(4 - (i % 2)):
            y = c[1] + 62 + j * 66
            cv.rr([x + 8, y, x + w - 8, y + 56], 8, fill=WHITE)
            cv.avatar(x + 26, y + 20, 11, c=[VIO3, CYAN7, VIO6, OK][(i + j) % 4])
            cv.text_lines(x + 44, y + 12, [w - 70, w - 100], h=6, gap=6)
            cv.rr([x + 16, y + 40, x + 56, y + 48], 4, fill=G200)
    pn = cv.panel([600, 300, 760, 460])
    cv.avatar(pn[0] + 20, pn[1] + 20, 18, c=VIO)
    cv.text_lines(pn[0] + 48, pn[1] + 10, [70, 50], h=7, gap=6)
    for i in range(3):
        cv.check(pn[0] + 8, pn[1] + 62 + i * 24, 7)
        cv.rr([pn[0] + 22, pn[1] + 59 + i * 24, pn[2] - 10, pn[1] + 65 + i * 24], 3, fill=G200)


def ai_agents(cv):
    c = cv.phone([150, 40, 330, 460])
    cv.rr([c[0], c[1], c[2], c[1] + 36], 10, fill=INK900)
    cv.circle(c[0] + 18, c[1] + 18, 11, fill=CYAN)
    cv.rr([c[0] + 36, c[1] + 14, c[0] + 100, c[1] + 22], 4, fill=G300)
    y = c[1] + 50
    for i, (side, w) in enumerate([("l", 120), ("r", 96), ("l", 136), ("l", 90), ("r", 110), ("l", 128)]):
        h = 26 if w < 110 else 38
        if side == "l":
            cv.rr([c[0], y, c[0] + w, y + h], 12, fill=CLOUD)
        else:
            cv.grad_rr([c[2] - w, y, c[2], y + h], 12)
        y += h + 10
    cv.rr([c[0], c[3] - 26, c[2], c[3]], 13, fill=CLOUD)
    # agent hub
    hub = (560, 250)
    nodes = [(440, 110), (680, 120), (720, 330), (430, 390), (600, 430)]
    for n in nodes:
        cv.line([hub, n], (166, 140, 255, 160), 2)
    for k, n in enumerate(nodes):
        cv.rr([n[0] - 32, n[1] - 22, n[0] + 32, n[1] + 22], 12, fill=INK800, outline=INK700)
        cv.rr([n[0] - 16, n[1] - 4, n[0] + 16, n[1] + 4], 4, fill=[CYAN, VIO3, OK, WARN, CYAN][k])
    cv.circle(*hub, 52, fill=INK900, outline=VIO, width=3)
    cv.grad_rr([hub[0] - 28, hub[1] - 20, hub[0] + 28, hub[1] + 20], 12)
    cv.circle(hub[0] - 10, hub[1], 5, fill=WHITE)
    cv.circle(hub[0] + 10, hub[1], 5, fill=WHITE)


def sales_funnels(cv):
    cx, top = 250, 70
    stages = [(300, CYAN), (240, (90, 170, 255)), (180, VIO3), (120, VIO)]
    for i, (w, col) in enumerate(stages):
        y = top + i * 86
        nxt = stages[i + 1][0] if i + 1 < len(stages) else w * .7
        cv.poly([(cx - w / 2, y), (cx + w / 2, y), (cx + nxt / 2, y + 76), (cx - nxt / 2, y + 76)], col)
        cv.rr([cx - 30, y + 32, cx + 30, y + 42], 5, fill=(255, 255, 255, 200))
    c = cv.browser([450, 70, 740, 430])
    cv.photo([c[0], c[1], c[2], c[1] + 110], 8)
    cv.text_lines(c[0], c[1] + 126, [200, 160], h=10, gap=9, fill=INK900)
    cv.text_lines(c[0], c[1] + 170, [230, 210, 180], h=5, gap=7, fill=G300)
    for i in range(3):
        cv.check(c[0] + 8, c[1] + 220 + i * 22, 7)
        cv.rr([c[0] + 22, c[1] + 217 + i * 22, c[0] + 170, c[1] + 223 + i * 22], 3, fill=G200)
    cv.grad_rr([c[0], c[3] - 30, c[2], c[3]], 15)


def lead_generation_systems(cv):
    f = cv.panel([90, 80, 330, 420])
    cv.text_lines(f[0], f[1], [150, 110], h=10, gap=8, fill=INK900)
    for i in range(3):
        y = f[1] + 54 + i * 58
        cv.rr([f[0], y, f[0] + 60, y + 6], 3, fill=G300)
        cv.rr([f[0], y + 14, f[2], y + 40], 8, fill=CLOUD, outline=G200)
    cv.grad_rr([f[0], f[3] - 34, f[2], f[3]], 17)
    for i in range(3):
        cv.line([(340, 200 + i * 30), (400, 150 + i * 70)], (36, 200, 255, 150), 2)
    lst = cv.panel([410, 60, 740, 440])
    for i in range(6):
        y = lst[1] + i * 58
        cv.rr([lst[0], y, lst[2], y + 48], 10, fill=CLOUD)
        cv.avatar(lst[0] + 24, y + 24, 15, c=[VIO, CYAN7, VIO6, OK, CYAN, VIO3][i])
        cv.text_lines(lst[0] + 48, y + 14, [110, 70], h=6, gap=7)
        cv.rr([lst[2] - 68, y + 16, lst[2] - 12, y + 32], 8, fill=[OK, WARN, CYAN][i % 3])
        for s in range(3):
            cv.circle(lst[2] - 110 + s * 12, y + 24, 3.5, fill=CYAN if s <= i % 3 else G200)


def meta_ads(cv):
    bg = cv.browser([60, 70, 470, 410])
    y = cv.kpis(bg)
    cv.rr([bg[0], y, bg[2], bg[3]], 10, fill=CLOUD)
    cv.chart_line([bg[0] + 14, y + 14, bg[2] - 14, bg[3] - 12], color=(24, 119, 242))
    s = cv.phone([470, 40, 660, 460])
    cv.avatar(s[0] + 14, s[1] + 12, 12, c=VIO)
    cv.text_lines(s[0] + 34, s[1] + 6, [70, 40], h=5, gap=5)
    cv.photo([s[0], s[1] + 34, s[2], s[1] + 210], 10, c1=(120, 170, 255))
    cv.grad_rr([s[0], s[1] + 218, s[2], s[1] + 246], 8, (24, 119, 242), VIO)
    for i in range(3):
        cv.circle(s[0] + 12 + i * 30, s[1] + 266, 8, fill=[ERR, (24, 119, 242), G300][i])
    cv.text_lines(s[0], s[1] + 288, [130, 100, 80], h=5, gap=7, fill=G300)
    cv.circle(690, 120, 26, fill=(24, 119, 242))
    cv.d.pieslice([p(676), p(104), p(704), p(132)], 0, 360, fill=None, outline=WHITE, width=p(3))
    cv.circle(700, 380, 22, fill=(225, 48, 108))
    cv.rr([689, 369, 711, 391], 6, outline=WHITE, width=2.5)
    cv.circle(700, 380, 5, outline=WHITE, width=2.5)


def google_ads(cv):
    c = cv.browser([70, 50, 600, 440])
    cv.rr([c[0] + 30, c[1] + 4, c[2] - 60, c[1] + 30], 13, fill=WHITE, outline=G200)
    cv.circle(c[0] + 48, c[1] + 17, 6, outline=G500, width=2)
    for i, col in enumerate([(66, 133, 244), (234, 67, 53), (251, 188, 5), (52, 168, 83)]):
        cv.circle(c[2] - 40 + (i % 2) * 12, c[1] + 11 + (i // 2) * 12, 5, fill=col)
    y = c[1] + 50
    for i in range(4):
        ad = i < 2
        if ad:
            cv.rr([c[0] + 30, y, c[0] + 54, y + 12], 4, fill=INK900)
        cv.rr([c[0] + (62 if ad else 30), y + 2, c[0] + 180, y + 9], 3, fill=(13, 128, 80) if not ad else G300)
        cv.rr([c[0] + 30, y + 20, c[0] + 30 + random.randint(220, 320), y + 32], 5, fill=(26, 13, 171))
        cv.text_lines(c[0] + 30, y + 42, [random.randint(300, 400), random.randint(200, 320)], h=5, gap=6,
                      fill=G200)
        y += 78
    pn = cv.panel([520, 120, 750, 330], dark=True)
    cv.chart_bars([pn[0], pn[1] + 40, pn[2], pn[3]], n=7, colors=((66, 133, 244), CYAN))
    cv.rr([pn[0], pn[1], pn[0] + 90, pn[1] + 12], 6, fill=G500)


def tiktok_ads(cv):
    s = cv.phone([300, 30, 500, 470])
    cv.grad_rr([s[0] - 10, s[1] - 22, s[2] + 10, s[3] + 10], 20, (37, 244, 238), (254, 44, 85))
    pcx, pcy = (s[0] + s[2]) / 2, (s[1] + s[3]) / 2 - 30
    cv.circle(pcx, pcy, 34, fill=(255, 255, 255, 110))
    cv.poly([(pcx - 10, pcy - 16), (pcx - 10, pcy + 16), (pcx + 17, pcy)], WHITE)
    for i in range(4):
        cv.circle(s[2] - 14, s[1] + 170 + i * 46, 14, fill=(0, 0, 0, 90))
    cv.circle(s[2] - 14, s[1] + 170, 7, fill=(254, 44, 85))
    cv.text_lines(s[0] + 4, s[3] - 70, [110, 140, 90], h=6, gap=8, fill=(255, 255, 255, 220))
    cv.rr([s[0] + 4, s[3] - 26, s[0] + 120, s[3] - 4], 8, fill=(254, 44, 85))
    for k, x in enumerate([90, 560]):
        pn = cv.panel([x, 120 + k * 60, x + 170, 300 + k * 60], dark=True)
        if k == 0:
            cv.chart_line([pn[0], pn[1] + 20, pn[2], pn[3]], color=(37, 244, 238))
        else:
            cv.chart_bars([pn[0], pn[1] + 20, pn[2], pn[3]], n=6, colors=((254, 44, 85), (37, 244, 238)))


def long_term_growth_partnership(cv):
    pn = cv.panel([60, 60, 740, 440])
    cv.rr([pn[0], pn[1], pn[2], pn[1] + 190], 12, fill=CLOUD)
    cv.chart_line([pn[0] + 20, pn[1] + 20, pn[2] - 20, pn[1] + 176], color=VIO, pts=12)
    y = pn[1] + 230
    cv.line([(pn[0] + 20, y), (pn[2] - 20, y)], G200, 4)
    steps = 6
    for i in range(steps):
        x = pn[0] + 20 + (pn[2] - pn[0] - 40) * i / (steps - 1)
        done = i < 4
        cv.circle(x, y, 12, fill=OK if done else WHITE, outline=None if done else G300, width=3)
        if done:
            cv.check(x, y, 12)
        cv.rr([x - 34, y + 26, x + 34, y + 34], 4, fill=G300)
        cv.rr([x - 24, y + 42, x + 24, y + 48], 3, fill=G200)
    cv.grad_rr([pn[0] + 20 + (pn[2] - pn[0] - 40) * 3 / 5, y - 2, pn[0] + 20 + (pn[2] - pn[0] - 40) * 4 / 5, y + 2],
               2)


def seo(cv):
    c = cv.browser([70, 50, 560, 440])
    cv.rr([c[0] + 20, c[1] + 4, c[2] - 20, c[1] + 30], 13, fill=WHITE, outline=G200)
    y = c[1] + 50
    for i in range(4):
        top = i == 0
        if top:
            cv.rr([c[0] + 6, y - 8, c[2] - 6, y + 62], 10, fill=(240, 236, 255))
        cv.circle(c[0] + 30, y + 22, 14, fill=VIO if top else G200)
        cv.rr([c[0] + 54, y + 2, c[0] + 160, y + 8], 3, fill=(13, 128, 80))
        cv.rr([c[0] + 54, y + 16, c[0] + 54 + (300 if top else random.randint(200, 280)), y + 28], 5,
              fill=(26, 13, 171))
        cv.text_lines(c[0] + 54, y + 36, [320, 240], h=5, gap=6, fill=G200)
        y += 86
    pn = cv.panel([500, 150, 740, 380])
    cv.chart_line([pn[0], pn[1] + 20, pn[2], pn[3]], color=OK, pts=10)
    cv.rr([pn[0], pn[1], pn[0] + 80, pn[1] + 10], 5, fill=G300)


def local_seo(cv):
    m = cv.panel([60, 50, 520, 450], r=16)
    cv.rr(m, 10, fill=(232, 240, 236))
    for i in range(1, 8):
        x = m[0] + (m[2] - m[0]) * i / 8
        cv.line([(x, m[1]), (x + 30, m[3])], WHITE, 6 if i % 3 == 0 else 3)
    for i in range(1, 6):
        y = m[1] + (m[3] - m[1]) * i / 6
        cv.line([(m[0], y), (m[2], y - 20)], WHITE, 6 if i % 2 == 0 else 3)
    cv.rr([m[0] + 40, m[1] + 30, m[0] + 140, m[1] + 100], 10, fill=(200, 230, 210))
    for (x, y, big) in [(300, 220, True), (180, 330, False), (410, 140, False), (390, 360, False)]:
        r = 20 if big else 12
        col = ERR if big else G500
        cv.circle(x, y - r, r, fill=col)
        cv.poly([(x - r * .7, y - r * .5), (x + r * .7, y - r * .5), (x, y + r * .6)], col)
        cv.circle(x, y - r, r * .38, fill=WHITE)
    k = cv.panel([470, 150, 740, 400])
    cv.photo([k[0], k[1], k[2], k[1] + 80], 8)
    cv.text_lines(k[0], k[1] + 94, [150], h=10, fill=INK900)
    for s in range(5):
        cv.star(k[0] + 8 + s * 20, k[1] + 124, 8)
    cv.text_lines(k[0], k[1] + 144, [200, 160], h=5, gap=7, fill=G300)
    for i in range(3):
        cv.rr([k[0] + i * 76, k[3] - 26, k[0] + i * 76 + 66, k[3]], 13, fill=CLOUD, outline=G200)


def technical_seo(cv):
    pn = cv.panel([70, 80, 350, 420], dark=True)
    cx, cy, r = (pn[0] + pn[2]) / 2, pn[1] + 130, 100
    cv.d.arc([p(cx - r), p(cy - r), p(cx + r), p(cy + r)], 150, 390, fill=INK700, width=p(18))
    cv.d.arc([p(cx - r), p(cy - r), p(cx + r), p(cy + r)], 150, 360, fill=OK, width=p(18))
    a = math.radians(345)
    cv.line([(cx, cy), (cx + r * .7 * math.cos(a), cy + r * .7 * math.sin(a))], WHITE, 5)
    cv.circle(cx, cy, 10, fill=WHITE)
    for i in range(3):
        x = pn[0] + i * 86
        cv.rr([x, pn[3] - 70, x + 76, pn[3]], 10, fill=INK800)
        cv.circle(x + 38, pn[3] - 42, 14, outline=OK, width=4)
        cv.rr([x + 18, pn[3] - 18, x + 58, pn[3] - 12], 3, fill=G500)
    ck = cv.panel([390, 60, 740, 440])
    for i in range(7):
        y = ck[1] + i * 50
        cv.rr([ck[0], y, ck[2], y + 40], 10, fill=CLOUD)
        if i == 4:
            cv.circle(ck[0] + 20, y + 20, 9, fill=WARN)
        else:
            cv.check(ck[0] + 20, y + 20, 9)
        cv.rr([ck[0] + 40, y + 14, ck[0] + 40 + random.randint(120, 200), y + 22], 4, fill=G300)
        cv.rr([ck[2] - 50, y + 14, ck[2] - 12, y + 26], 6, fill=G200)


def content_marketing(cv):
    c = cv.browser([60, 50, 470, 440])
    cv.photo([c[0], c[1], c[2], c[1] + 130], 10)
    cv.text_lines(c[0], c[1] + 146, [320, 240], h=12, gap=10, fill=INK900)
    cv.avatar(c[0] + 12, c[1] + 210, 12)
    cv.rr([c[0] + 32, c[1] + 206, c[0] + 110, c[1] + 214], 4, fill=G300)
    cv.text_lines(c[0], c[1] + 236, [370, 360, 340, 370, 250], h=5, gap=8, fill=G200)
    cal = cv.panel([430, 110, 750, 410])
    cv.rr([cal[0], cal[1], cal[0] + 110, cal[1] + 12], 6, fill=INK900)
    cw = (cal[2] - cal[0]) / 5
    for r in range(4):
        for i in range(5):
            x = cal[0] + i * cw
            y = cal[1] + 30 + r * 58
            cv.rr([x + 3, y, x + cw - 3, y + 50], 8, fill=CLOUD)
            if (r * 5 + i) % 3 == 0:
                cv.rr([x + 9, y + 10, x + cw - 9, y + 20], 5, fill=[VIO, CYAN, OK, VIO3][(r + i) % 4])


def aeo_geo(cv):
    pn = cv.panel([80, 60, 600, 440])
    cv.rr([pn[0], pn[1], pn[2], pn[1] + 40], 20, fill=CLOUD, outline=G200)
    cv.rr([pn[0] + 20, pn[1] + 16, pn[0] + 260, pn[1] + 24], 4, fill=G300)
    cv.grad_rr([pn[2] - 36, pn[1] + 4, pn[2] - 4, pn[1] + 36], 16)
    y = pn[1] + 64
    cv.grad_rr([pn[0], y, pn[0] + 32, y + 32], 10)
    cx, cy = pn[0] + 16, y + 16
    cv.poly([(cx, cy - 10), (cx + 3, cy - 3), (cx + 10, cy), (cx + 3, cy + 3), (cx, cy + 10), (cx - 3, cy + 3),
             (cx - 10, cy), (cx - 3, cy - 3)], WHITE)
    cv.text_lines(pn[0] + 46, y + 4, [380, 400, 360, 390, 300], h=7, gap=10, fill=G200)
    cv.rr([pn[0] + 46, y + 22, pn[0] + 260, y + 29], 3, fill=(200, 185, 255))
    y = pn[3] - 90
    for i in range(3):
        x = pn[0] + 46 + i * 140
        cv.rr([x, y, x + 128, y + 70], 10, fill=CLOUD, outline=G200)
        cv.circle(x + 18, y + 20, 9, fill=[VIO, CYAN, OK][i])
        cv.text_lines(x + 34, y + 16, [70], h=6)
        cv.text_lines(x + 12, y + 40, [100, 80], h=5, gap=6)
    for k, (x, y) in enumerate([(670, 120), (700, 260), (650, 390)]):
        cv.circle(x, y, 34, fill=INK800, outline=[VIO, CYAN, VIO3][k], width=3)
        cv.circle(x, y, 10, fill=[VIO, CYAN, VIO3][k])
        cv.line([(600, 200 + k * 60), (x - 34, y)], (166, 140, 255, 140), 2)


THUMBS = {
    "website-development": website_development,
    "ecommerce-development": ecommerce_development,
    "custom-software-development": custom_software_development,
    "web-app-development": web_app_development,
    "mobile-app-development": mobile_app_development,
    "business-tools": business_tools,
    "crm-setup-management": crm_setup_management,
    "ai-agents": ai_agents,
    "sales-funnels": sales_funnels,
    "lead-generation-systems": lead_generation_systems,
    "meta-ads": meta_ads,
    "google-ads": google_ads,
    "tiktok-ads": tiktok_ads,
    "long-term-growth-partnership": long_term_growth_partnership,
    "seo": seo,
    "local-seo": local_seo,
    "technical-seo": technical_seo,
    "content-marketing": content_marketing,
    "aeo-geo": aeo_geo,
}


def has_photo(slug):
    if not os.path.isdir(PHOTOS):
        return False
    return any(os.path.splitext(f)[0] == slug for f in os.listdir(PHOTOS))


def main(argv):
    os.makedirs(OUT, exist_ok=True)
    slugs = argv or list(THUMBS)
    n = 0
    for slug in slugs:
        if has_photo(slug):
            print(f"skip {slug}: real photo in src/photos/")
            continue
        cv = Canvas(slug)
        THUMBS[slug](cv)
        im = cv.im.convert("RGB").resize((800, 500), Image.LANCZOS).crop((0, 25, 800, 475))  # 16:9 card
        im.save(os.path.join(OUT, slug + ".webp"), "WEBP", quality=80, method=6)
        n += 1
    print(f"Drew {n} thumbnails into assets/img/services/")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
