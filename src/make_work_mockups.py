#!/usr/bin/env python3
"""Draw the screen mockups for the three concept projects on the Our Work page.

Original illustrations in the site's dark blue theme. All names, people and
figures in them are invented; the projects are concepts, not client work.
Writes assets/img/work/<key>.webp at 960x540 (16:9), including a before/after
pair for a tradie website (concept work, Australia page and Our Work).

Needs Pillow and the Inter font (system font).
Run: python3 src/make_work_mockups.py
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "img", "work")
S = 2
W, H = 960, 540

BG0, BG1 = (5, 8, 20), (10, 18, 44)
PANEL, PANEL2, LINE = (13, 22, 46), (19, 31, 62), (38, 54, 92)
BLUE, BLUE2, ICE = (16, 104, 248), (77, 148, 255), (143, 186, 255)
WHITE, TEXT, MUTED = (255, 255, 255), (226, 233, 248), (140, 155, 190)
OK, WARN, PINK = (34, 197, 130), (245, 180, 60), (236, 92, 140)

FONT_DIR = "/usr/share/fonts/opentype/inter"


def font(size, weight="Regular"):
    return ImageFont.truetype(os.path.join(FONT_DIR, f"Inter-{weight}.otf"), int(size * S))


def p(v):
    return int(round(v * S))


class Cv:
    def __init__(self):
        im = Image.new("RGB", (W * S, H * S), BG0)
        d = ImageDraw.Draw(im)
        for y in range(H * S):
            t = y / (H * S)
            d.line([(0, y), (W * S, y)], fill=tuple(int(BG0[i] + (BG1[i] - BG0[i]) * t) for i in range(3)))
        base = im.convert("RGBA")
        glow = Image.new("RGBA", base.size, (0, 0, 0, 0))
        g = ImageDraw.Draw(glow)
        g.ellipse([p(560), p(-220), p(1120), p(260)], fill=BLUE + (120,))
        g.ellipse([p(-240), p(300), p(320), p(760)], fill=BLUE2 + (55,))
        self.im = Image.alpha_composite(base, glow.filter(ImageFilter.GaussianBlur(p(110)))).convert("RGB")
        dots = ImageDraw.Draw(self.im, "RGBA")
        for x in range(p(16), W * S, p(26)):
            for y in range(p(16), H * S, p(26)):
                dots.ellipse([x, y, x + p(1.4), y + p(1.4)], fill=(255, 255, 255, 14))
        self.d = ImageDraw.Draw(self.im, "RGBA")

    def shadow(self, box, r=16, alpha=150, blur=26, dy=16):
        layer = Image.new("RGBA", self.im.size, (0, 0, 0, 0))
        ImageDraw.Draw(layer).rounded_rectangle([p(box[0]), p(box[1] + dy), p(box[2]), p(box[3] + dy)],
                                                radius=p(r), fill=(0, 0, 0, alpha))
        self.im = Image.alpha_composite(self.im.convert("RGBA"), layer.filter(ImageFilter.GaussianBlur(p(blur)))).convert("RGB")
        self.d = ImageDraw.Draw(self.im, "RGBA")

    def rr(self, box, r, fill=None, outline=None, width=1):
        self.d.rounded_rectangle([p(box[0]), p(box[1]), p(box[2]), p(box[3])], radius=p(r), fill=fill,
                                 outline=outline, width=p(width) if outline else 0)

    def t(self, xy, s, size=12, weight="Regular", fill=TEXT, anchor="la"):
        self.d.text((p(xy[0]), p(xy[1])), s, font=font(size, weight), fill=fill, anchor=anchor)

    def circle(self, cx, cy, r, fill=None, outline=None, width=1):
        self.d.ellipse([p(cx - r), p(cy - r), p(cx + r), p(cy + r)], fill=fill, outline=outline,
                       width=p(width) if outline else 0)

    def line(self, pts, fill, width=2):
        self.d.line([(p(x), p(y)) for x, y in pts], fill=fill, width=p(width), joint="curve")

    def window(self, box, title=""):
        self.shadow(box)
        self.rr(box, 16, fill=PANEL, outline=LINE)
        x0, y0, x1, _ = box
        self.d.line([(p(x0), p(y0 + 34)), (p(x1), p(y0 + 34))], fill=LINE, width=p(1))
        for i, c in enumerate([(255, 95, 87), (254, 188, 46), (40, 200, 64)]):
            self.circle(x0 + 18 + i * 15, y0 + 17, 4.5, fill=c)
        if title:
            self.rr([x0 + 76, y0 + 9, x1 - 76, y0 + 25], 8, fill=PANEL2)
            self.t(((x0 + x1) / 2, y0 + 17), title, 9, fill=MUTED, anchor="mm")
        return [x0 + 18, y0 + 50, x1 - 18, box[3] - 16]

    def phone(self, box):
        self.shadow(box, r=30)
        self.rr(box, 30, fill=(3, 5, 12), outline=LINE, width=1.5)
        x0, y0, x1, y1 = box
        inner = [x0 + 8, y0 + 8, x1 - 8, y1 - 8]
        self.rr(inner, 23, fill=PANEL)
        self.rr([(x0 + x1) / 2 - 26, y0 + 15, (x0 + x1) / 2 + 26, y0 + 25], 5, fill=(3, 5, 12))
        return [inner[0] + 12, inner[1] + 28, inner[2] - 12, inner[3] - 12]

    def chip(self, x, y, s, col, size=9):
        w = self.d.textlength(s, font=font(size, "SemiBold")) / S + 16
        self.rr([x, y, x + w, y + 18], 9, fill=col + (40,), outline=col + (110,))
        self.t((x + w / 2, y + 9), s, size, "SemiBold", fill=col, anchor="mm")
        return x + w

    def button(self, box, s, size=11):
        self.rr(box, (box[3] - box[1]) / 2, fill=BLUE)
        self.t(((box[0] + box[2]) / 2, (box[1] + box[3]) / 2), s, size, "SemiBold", fill=WHITE, anchor="mm")

    def save(self, name):
        os.makedirs(OUT, exist_ok=True)
        self.im.convert("RGB").resize((W, H), Image.LANCZOS).save(os.path.join(OUT, name + ".webp"), "WEBP",
                                                                  quality=84, method=6)


# ----------------------------------------------------------------- clinic
def clinic():
    cv = Cv()
    c = cv.window([40, 46, 650, 500], "app.northsideclinic.example/bookings")
    x0, y0, x1, y1 = c
    cv.t((x0, y0), "Bookings", 18, "Bold", fill=WHITE)
    cv.t((x0, y0 + 26), "Northside Clinic  ·  Week of 12 May", 10, fill=MUTED)
    cv.button([x1 - 118, y0 + 2, x1, y0 + 30], "+ New booking", 10)
    # week grid
    gx, gy = x0 + 40, y0 + 62
    days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
    cw = (x1 - gx) / 5
    for i, dname in enumerate(days):
        cv.t((gx + i * cw + cw / 2, gy - 12), dname, 9, "SemiBold", fill=MUTED, anchor="mm")
    for h in range(5):
        y = gy + h * 58
        cv.t((x0, y + 4), f"{9 + h}:00", 8, fill=MUTED)
        cv.d.line([(p(gx), p(y)), (p(x1), p(y))], fill=LINE + (140,), width=p(1))
    appts = [(0, 0, 1.0, "Dental check-up", BLUE), (0, 2, 0.8, "Cleaning", BLUE2), (1, 1, 1.2, "Consultation", OK),
             (2, 0, 0.7, "Follow-up", WARN), (2, 3, 1.0, "Dental check-up", BLUE), (3, 1, 0.9, "X-ray", PINK),
             (3, 2.6, 1.0, "Cleaning", BLUE2), (4, 0.4, 1.1, "Consultation", OK), (4, 2.5, 0.8, "Follow-up", WARN)]
    for d, start, dur, label, col in appts:
        bx, by = gx + d * cw + 4, gy + start * 58 + 3
        cv.rr([bx, by, bx + cw - 8, by + dur * 58 - 6], 7, fill=col + (55,), outline=col + (150,))
        cv.rr([bx, by, bx + 3, by + dur * 58 - 6], 1.5, fill=col)
        cv.t((bx + 9, by + 7), label, 8, "SemiBold", fill=WHITE)
        cv.t((bx + 9, by + 20), "Confirmed" if col != WARN else "Reminder sent", 7, fill=TEXT)
    # phone with reminder
    s = cv.phone([680, 40, 900, 500])
    sx0, sy0, sx1, sy1 = s
    cv.circle(sx0 + 14, sy0 + 12, 12, fill=OK)
    cv.t((sx0 + 14, sy0 + 12), "N", 11, "Bold", fill=WHITE, anchor="mm")
    cv.t((sx0 + 32, sy0 + 3), "Northside Clinic", 10, "SemiBold", fill=WHITE)
    cv.t((sx0 + 32, sy0 + 17), "Business account", 7.5, fill=MUTED)
    cv.d.line([(p(sx0 - 12), p(sy0 + 34)), (p(sx1 + 12), p(sy0 + 34))], fill=LINE, width=p(1))
    msgs = [("l", ["Hi Sara, your dental check-up is", "booked for Tue 14 May, 10:30."]),
            ("l", ["Reminder: your appointment is", "tomorrow at 10:30.", "Reply 1 to confirm, 2 to reschedule."]),
            ("r", ["1"]),
            ("l", ["Thank you! You're confirmed.", "See you tomorrow."])]
    y = sy0 + 50
    for side, lines in msgs:
        hgt = 12 + 14 * len(lines)
        w = max(cv.d.textlength(ln, font=font(8.5)) for ln in lines) / S + 20
        if side == "l":
            cv.rr([sx0, y, sx0 + w, y + hgt], 10, fill=PANEL2)
            tx, col = sx0 + 10, TEXT
        else:
            cv.rr([sx1 - w - 8, y, sx1, y + hgt], 10, fill=BLUE)
            tx, col = sx1 - w + 2, WHITE
        for i, ln in enumerate(lines):
            cv.t((tx, y + 7 + i * 14), ln, 8.5, fill=col)
        y += hgt + 12
    cv.rr([sx0, sy1 - 26, sx1, sy1], 13, fill=PANEL2)
    cv.t((sx0 + 12, sy1 - 13), "Message", 8.5, fill=MUTED, anchor="lm")
    cv.save("clinic-booking")


# ----------------------------------------------------------------- export site
def export_site():
    cv = Cv()
    c = cv.window([60, 40, 760, 500], "kestrelvalves.example/de/")
    x0, y0, x1, y1 = c
    cv.rr([x0, y0 - 2, x0 + 22, y0 + 20], 6, fill=BLUE)
    cv.t((x0 + 11, y0 + 9), "K", 12, "Bold", fill=WHITE, anchor="mm")
    cv.t((x0 + 30, y0 + 9), "Kestrel Valves", 12, "Bold", fill=WHITE, anchor="lm")
    nx = x0 + 180
    for item in ["Produkte", "Branchen", "Zertifikate", "Kontakt"]:
        cv.t((nx, y0 + 9), item, 9.5, fill=MUTED, anchor="lm")
        nx += cv.d.textlength(item, font=font(9.5)) / S + 22
    lx = x1 - 106
    for i, lang in enumerate(["EN", "DE", "AR"]):
        on = lang == "DE"
        cv.rr([lx + i * 36, y0 - 1, lx + i * 36 + 30, y0 + 19], 6, fill=BLUE if on else None,
              outline=None if on else LINE)
        cv.t((lx + i * 36 + 15, y0 + 9), lang, 8.5, "SemiBold", fill=WHITE if on else MUTED, anchor="mm")
    # hero
    hy = y0 + 46
    cv.chip(x0, hy, "Hersteller seit 1998  ·  Export in 30 Länder", ICE, 8)
    cv.t((x0, hy + 32), "Industriearmaturen für", 24, "Bold", fill=WHITE)
    cv.t((x0, hy + 62), "internationale Projekte", 24, "Bold", fill=ICE)
    cv.t((x0, hy + 100), "Kugelhähne, Absperrklappen und Rückschlagventile,", 10, fill=MUTED)
    cv.t((x0, hy + 115), "geprüft nach EN- und API-Normen.", 10, fill=MUTED)
    cv.button([x0, hy + 140, x0 + 150, hy + 170], "Angebot anfordern", 10.5)
    cv.rr([x0 + 160, hy + 140, x0 + 290, hy + 170], 15, outline=LINE)
    cv.t((x0 + 225, hy + 155), "Katalog (PDF)", 10.5, "SemiBold", fill=TEXT, anchor="mm")
    # product image block
    px0, py0, px1, py1 = x0 + 380, hy - 4, x1, hy + 176
    cv.rr([px0, py0, px1, py1], 12, fill=PANEL2)
    cx, cy = (px0 + px1) / 2, (py0 + py1) / 2 + 6
    cv.rr([cx - 110, cy - 16, cx + 110, cy + 16], 6, fill=(60, 80, 120))
    cv.rr([cx - 124, cy - 30, cx - 106, cy + 30], 4, fill=(90, 112, 155))
    cv.rr([cx + 106, cy - 30, cx + 124, cy + 30], 4, fill=(90, 112, 155))
    cv.circle(cx, cy, 42, fill=(75, 98, 140), outline=(120, 145, 190), width=2)
    cv.rr([cx - 6, cy - 86, cx + 6, cy - 40], 3, fill=(110, 132, 175))
    cv.rr([cx - 60, cy - 98, cx + 60, cy - 84], 6, fill=BLUE2)
    cv.circle(cx, cy, 16, fill=(40, 56, 90))
    # product cards
    ry = y1 - 112
    names = [("Kugelhahn KV-200", "DN 15 – DN 300"), ("Absperrklappe BF-40", "DN 50 – DN 1200"),
             ("Rückschlagventil RC-9", "DN 25 – DN 600")]
    cw = (x1 - x0 - 24) / 3
    for i, (n, spec) in enumerate(names):
        bx = x0 + i * (cw + 12)
        cv.rr([bx, ry, bx + cw, y1], 10, fill=PANEL2, outline=LINE)
        cv.rr([bx + 12, ry + 12, bx + 48, ry + 48], 8, fill=BLUE + (60,))
        cv.circle(bx + 30, ry + 30, 10, outline=ICE, width=2)
        cv.t((bx + 58, ry + 16), n, 10, "SemiBold", fill=WHITE)
        cv.t((bx + 58, ry + 33), spec, 8.5, fill=MUTED)
        cv.t((bx + 12, ry + 66), "Datenblatt  ·  Angebot →", 8.5, "SemiBold", fill=ICE)
    # quote card floating
    q = [640, 300, 900, 470]
    cv.shadow(q, r=14)
    cv.rr(q, 14, fill=(16, 27, 56), outline=BLUE2 + (160,), width=1.2)
    cv.t((q[0] + 16, q[1] + 16), "New quote request", 11, "Bold", fill=WHITE)
    cv.chip(q[0] + 16, q[1] + 38, "Germany · DE", ICE, 8)
    rows = [("Product", "Ball valve KV-200"), ("Quantity", "120 pcs"), ("Sent to", "Sales CRM → Export team")]
    for i, (k, v) in enumerate(rows):
        yy = q[1] + 70 + i * 26
        cv.t((q[0] + 16, yy), k, 8.5, fill=MUTED)
        cv.t((q[0] + 86, yy), v, 8.5, "SemiBold", fill=TEXT)
    cv.circle(q[2] - 26, q[1] + 22, 9, fill=OK)
    cv.line([(q[2] - 30, q[1] + 22), (q[2] - 27, q[1] + 25), (q[2] - 21, q[1] + 18)], WHITE, 2)
    cv.save("export-website")


# ----------------------------------------------------------------- property leads
def property_leads():
    cv = Cv()
    c = cv.window([36, 40, 700, 500], "app.harbourview-launch.example/leads")
    x0, y0, x1, y1 = c
    cv.t((x0, y0), "Harbour View Residences", 16, "Bold", fill=WHITE)
    cv.t((x0, y0 + 22), "Launch campaign  ·  Lead dashboard", 9.5, fill=MUTED)
    cv.chip(x1 - 70, y0 + 2, "Live", OK, 9)
    kpis = [("New leads", "248", BLUE2), ("Qualified", "96", ICE), ("Viewings booked", "31", OK)]
    kw = (x1 - x0 - 20) / 3
    ky = y0 + 46
    for i, (lab, val, col) in enumerate(kpis):
        bx = x0 + i * (kw + 10)
        cv.rr([bx, ky, bx + kw, ky + 64], 12, fill=PANEL2, outline=LINE)
        cv.t((bx + 14, ky + 12), lab, 8.5, fill=MUTED)
        cv.t((bx + 14, ky + 28), val, 20, "Bold", fill=col)
    # leads by source chart
    ch = [x0, ky + 78, x0 + 250, y1]
    cv.rr(ch, 12, fill=PANEL2, outline=LINE)
    cv.t((ch[0] + 14, ch[1] + 12), "Leads by source", 9.5, "SemiBold", fill=WHITE)
    srcs = [("Meta Ads", .92, BLUE), ("Google Ads", .66, BLUE2), ("Landing page", .48, ICE), ("Referral", .22, MUTED)]
    for i, (n, v, col) in enumerate(srcs):
        yy = ch[1] + 40 + i * 34
        cv.t((ch[0] + 14, yy), n, 8.5, fill=TEXT)
        cv.rr([ch[0] + 14, yy + 15, ch[2] - 14, yy + 23], 4, fill=(255, 255, 255, 18))
        cv.rr([ch[0] + 14, yy + 15, ch[0] + 14 + (ch[2] - ch[0] - 28) * v, yy + 23], 4, fill=col)
    # lead list
    ll = [ch[2] + 12, ky + 78, x1, y1]
    cv.rr(ll, 12, fill=PANEL2, outline=LINE)
    cv.t((ll[0] + 14, ll[1] + 12), "Latest leads", 9.5, "SemiBold", fill=WHITE)
    leads = [("Sara K.", "2-bed · Meta Ads", "Viewing Sat", OK), ("Omar R.", "3-bed · Google Ads", "Qualified", ICE),
             ("Lena M.", "Penthouse · Landing", "Call back", WARN), ("Ahmed S.", "2-bed · Meta Ads", "New", BLUE2)]
    for i, (n, d, st, col) in enumerate(leads):
        yy = ll[1] + 36 + i * 36
        cv.circle(ll[0] + 26, yy + 12, 11, fill=col + (70,))
        cv.t((ll[0] + 26, yy + 12), n[0], 9, "Bold", fill=WHITE, anchor="mm")
        cv.t((ll[0] + 44, yy + 3), n, 9, "SemiBold", fill=WHITE)
        cv.t((ll[0] + 44, yy + 17), d, 7.5, fill=MUTED)
        w = cv.d.textlength(st, font=font(8, "SemiBold")) / S + 16
        cv.chip(ll[2] - 14 - w, yy + 3, st, col, 8)
    # AI assistant chat card
    a = [720, 120, 930, 400]
    cv.shadow(a, r=16)
    cv.rr(a, 16, fill=(16, 27, 56), outline=BLUE2 + (160,), width=1.2)
    cv.circle(a[0] + 24, a[1] + 24, 12, fill=BLUE)
    cv.t((a[0] + 24, a[1] + 24), "AI", 8.5, "Bold", fill=WHITE, anchor="mm")
    cv.t((a[0] + 44, a[1] + 15), "Sales assistant", 10, "SemiBold", fill=WHITE)
    cv.t((a[0] + 44, a[1] + 29), "Replies 24/7", 7.5, fill=MUTED)
    bubbles = [("r", ["Is parking included", "with the 2-bed?"]),
               ("l", ["Yes, one parking space", "is included. Want to", "book a viewing?"]),
               ("r", ["Saturday morning?"]),
               ("l", ["Booked: Sat 11:00.", "See you at the site office."])]
    y = a[1] + 52
    for side, lines in bubbles:
        hgt = 10 + 13 * len(lines)
        w = max(cv.d.textlength(ln, font=font(8)) for ln in lines) / S + 18
        if side == "l":
            cv.rr([a[0] + 12, y, a[0] + 12 + w, y + hgt], 9, fill=PANEL2)
            tx, col = a[0] + 21, TEXT
        else:
            cv.rr([a[2] - 12 - w, y, a[2] - 12, y + hgt], 9, fill=BLUE)
            tx, col = a[2] - 3 - w, WHITE
        for i, ln in enumerate(lines):
            cv.t((tx, y + 6 + i * 13), ln, 8, fill=col)
        y += hgt + 9
    cv.save("property-leads")


# ----------------------------------------------------------------- tradie before / after (concept work)
def tradie_before():
    cv = Cv()
    c = cv.window([110, 40, 850, 500], "ridgewayplumbing.example")
    x0, y0, x1, y1 = c
    old = (236, 233, 226)
    cv.rr([x0 - 2, y0 - 6, x1 + 2, y1 + 2], 4, fill=old)
    cv.rr([x0, y0 - 4, x1, y0 + 44], 2, fill=(40, 70, 140))
    cv.t((x0 + 10, y0 + 8), "RIDGEWAY & SONS PLUMBING", 15, "Bold", fill=(255, 230, 90))
    cv.t((x0 + 10, y0 + 28), "Welcome to our website!!! Est. 1994", 8.5, fill=(220, 225, 240))
    nav = ["HOME", "ABOUT US", "SERVICES", "GALLERY", "LINKS", "GUESTBOOK", "CONTACT"]
    nx = x0
    for n in nav:
        w = cv.d.textlength(n, font=font(7.5)) / S + 14
        cv.rr([nx, y0 + 48, nx + w, y0 + 64], 1, fill=(200, 196, 186), outline=(150, 146, 136))
        cv.t((nx + 7, y0 + 52), n, 7.5, fill=(50, 50, 60))
        nx += w + 3
    cv.rr([x0, y0 + 72, x1, y0 + 88], 1, fill=(255, 250, 200))
    cv.t((x0 + 8, y0 + 75), "*** NEW *** We now service the northern suburbs!!! *** Call for a quote ***", 7.5, fill=(200, 30, 30))
    cv.rr([x0, y0 + 98, x0 + 200, y0 + 236], 2, fill=(170, 175, 180))
    cv.t((x0 + 100, y0 + 167), "photo.jpg", 9, fill=(110, 115, 120), anchor="mm")
    lines = ["Ridgeway & Sons Plumbing has been serving the local area for many",
             "years. We offer a wide range of plumbing services including hot water,",
             "blocked drains, gas fitting, bathroom renovations, leaking taps,",
             "toilets, roof plumbing and much much more. Please do not hesitate",
             "to contact us at any time for all of your plumbing needs. We look",
             "forward to hearing from you. Thank you for visiting our website."]
    for i, ln in enumerate(lines):
        cv.t((x0 + 214, y0 + 100 + i * 16), ln, 8, fill=(70, 70, 80))
    cv.t((x0 + 214, y0 + 206), "Phone: see Contact page", 8, fill=(70, 70, 80))
    cv.rr([x0, y0 + 250, x1, y1 - 30], 2, outline=(180, 176, 166))
    cv.t((x0 + 10, y0 + 258), "Our Services:", 9, "Bold", fill=(40, 70, 140))
    for i, sv in enumerate(["- Hot water", "- Drains", "- Gas", "- Bathrooms", "- Roofing", "- Other"]):
        cv.t((x0 + 16 + (i % 3) * 180, y0 + 280 + (i // 3) * 18), sv, 8, fill=(70, 70, 80))
    cv.t((x0 + 10, y1 - 22), "Visitors: 004127   |   Best viewed in 800x600   |   Last updated 2014", 7.5, fill=(120, 120, 130))
    cv.save("tradie-before")


def tradie_after():
    cv = Cv()
    c = cv.window([60, 40, 700, 500], "ridgewayplumbing.example")
    x0, y0, x1, y1 = c
    cv.rr([x0, y0 - 2, x0 + 22, y0 + 20], 6, fill=BLUE)
    cv.t((x0 + 11, y0 + 9), "R", 12, "Bold", fill=WHITE, anchor="mm")
    cv.t((x0 + 30, y0 + 9), "Ridgeway Plumbing", 12, "Bold", fill=WHITE, anchor="lm")
    nx = x0 + 200
    for item in ["Services", "Areas", "About", "Contact"]:
        cv.t((nx, y0 + 9), item, 9.5, fill=MUTED, anchor="lm")
        nx += cv.d.textlength(item, font=font(9.5)) / S + 20
    cv.button([x1 - 120, y0 - 2, x1, y0 + 22], "Call 24/7", 9.5)
    hy = y0 + 44
    cv.chip(x0, hy, "Licensed  ·  Upfront pricing", ICE, 8)
    cv.t((x0, hy + 32), "Blocked drain?", 26, "Bold", fill=WHITE)
    cv.t((x0, hy + 64), "We're on our way.", 26, "Bold", fill=ICE)
    cv.t((x0, hy + 104), "Same-day call-outs across the northern suburbs.", 10, fill=MUTED)
    cv.t((x0, hy + 119), "Clear quote before we start the job.", 10, fill=MUTED)
    cv.button([x0, hy + 142, x0 + 150, hy + 172], "Get a free quote", 10.5)
    cv.rr([x0 + 160, hy + 142, x0 + 280, hy + 172], 15, outline=LINE)
    cv.t((x0 + 220, hy + 157), "Our services", 10.5, "SemiBold", fill=TEXT, anchor="mm")
    sy = y1 - 104
    svcs = [("Blocked drains", "CCTV & jetting"), ("Hot water", "Repairs & installs"), ("Gas fitting", "Leaks & appliances")]
    cw = (x1 - x0 - 24) / 3
    for i, (n, d) in enumerate(svcs):
        bx = x0 + i * (cw + 12)
        cv.rr([bx, sy, bx + cw, y1], 10, fill=PANEL2, outline=LINE)
        cv.rr([bx + 12, sy + 12, bx + 44, sy + 44], 8, fill=BLUE + (60,))
        cv.circle(bx + 28, sy + 28, 8, outline=ICE, width=2)
        cv.t((bx + 54, sy + 15), n, 10, "SemiBold", fill=WHITE)
        cv.t((bx + 54, sy + 31), d, 8.5, fill=MUTED)
        cv.t((bx + 12, sy + 62), "Book online  →", 8.5, "SemiBold", fill=ICE)
    # phone with quote form
    s = cv.phone([730, 60, 920, 480])
    sx0, sy0, sx1, sy1 = s
    cv.t((sx0, sy0 + 2), "Get a free quote", 11, "Bold", fill=WHITE)
    cv.t((sx0, sy0 + 20), "Reply within the hour", 7.5, fill=MUTED)
    for i, lab in enumerate(["Name", "Suburb", "Mobile", "What's the job?"]):
        yy = sy0 + 44 + i * 50
        cv.t((sx0, yy), lab, 7.5, fill=MUTED)
        cv.rr([sx0, yy + 13, sx1, yy + 39 + (14 if i == 3 else 0)], 7, fill=PANEL2, outline=LINE)
    cv.button([sx0, sy1 - 34, sx1, sy1 - 6], "Send request", 9.5)
    cv.save("tradie-after")


def main():
    clinic()
    export_site()
    property_leads()
    tradie_before()
    tradie_after()
    print("Wrote 5 mockups into assets/img/work/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
