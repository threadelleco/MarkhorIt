#!/usr/bin/env python3
"""Generate favicon, app icons, logo files and social sharing images.

Needs Pillow (pip install pillow). Run after changing the brand or taglines:
    python3 src/make_images.py
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import config as CFG  # noqa: E402
from icons import MIT_PATHS  # noqa: E402

FONTS = os.path.join(ROOT, "assets", "fonts")
CYAN, VIOLET, INK, INK2 = (36, 200, 255), (128, 87, 255), (8, 14, 28), (17, 29, 53)
TAGLINE = {
    "en": "Build Smarter. Automate Faster. Grow Without Limits.",
    "de": "Smarter bauen. Schneller automatisieren. Grenzenlos wachsen.",
    "ur": "سمجھداری سے بنائیں۔ تیزی سے خودکار کریں۔ بے حد ترقی کریں۔",
}
SUB = {
    "en": "Web & software · CRM & AI automation · Ads, SEO & AI search",
    "de": "Web & Software · CRM- & KI-Automatisierung · Ads, SEO & KI-Suche",
    "ur": "ویب اور سافٹ ویئر · CRM اور AI آٹومیشن · اشتہارات، SEO اور AI سرچ",
}

SVG_MARK = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
            '<stop offset="0" stop-color="#24C8FF"/><stop offset="1" stop-color="#8057FF"/></linearGradient></defs>'
            f'<rect width="64" height="64" rx="16" fill="url(#g)"/>{MIT_PATHS}</svg>\n')


def gradient(size, a=CYAN, b=VIOLET):
    w, h = size
    img = Image.new("RGB", size)
    px = img.load()
    for y in range(h):
        for x in range(w):
            t = (x / w + y / h) / 2
            px[x, y] = tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))
    return img


def mark(px, radius_ratio=0.25):
    """Raster MIT mark at px x px (drawn at 4x then downsampled)."""
    s = px * 4
    k = s / 64
    base = gradient((s, s))
    mask = Image.new("L", (s, s), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, s - 1, s - 1], radius=int(s * radius_ratio), fill=255)
    out = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    out.paste(base, (0, 0), mask)
    d = ImageDraw.Draw(out)
    w = int(5.2 * k)

    def line(pts):
        pts = [(x * k, y * k) for x, y in pts]
        d.line(pts, fill="white", width=w, joint="curve")
        for x, y in (pts[0], pts[-1]):
            d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill="white")
    line([(10.5, 44), (10.5, 20.5), (18.75, 33), (27, 20.5), (27, 44)])
    line([(34.5, 20.5), (34.5, 44)])
    line([(40.5, 20.5), (55.5, 20.5)])
    line([(48, 20.5), (48, 44)])
    return out.resize((px, px), Image.LANCZOS)


def og(lang):
    W, H = 1200, 630
    img = Image.new("RGB", (W, H), INK)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for r in range(420, 0, -6):
        a = int(70 * (1 - r / 420))
        gd.ellipse([W - 260 - r, -120 - r, W - 260 + r, -120 + r], fill=VIOLET + (a,))
    img.paste(glow, (0, 0), glow)
    d = ImageDraw.Draw(img)
    for x in range(0, W, 48):
        d.line([(x, 0), (x, H)], fill=(18, 26, 44))
    for y in range(0, H, 48):
        d.line([(0, y), (W, y)], fill=(18, 26, 44))
    m = mark(112)
    rtl = lang == "ur"
    x0 = W - 80 - 112 if rtl else 80
    img.paste(m, (x0, 80), m)
    brand = ImageFont.truetype(os.path.join(FONTS, "sora-latin-700-normal.woff2"), 44)
    d.text((x0 - 24, 136) if rtl else (x0 + 136, 136), CFG.BRAND, font=brand, fill="white", anchor="rm" if rtl else "lm")
    if rtl:
        # The self-hosted Urdu font is a subset without spaces or Latin, so draw word by word.
        big = ImageFont.truetype(os.path.join(FONTS, "noto-nastaliq-urdu-arabic-700-normal.woff2"), 50, layout_engine=ImageFont.Layout.RAQM)
        small = ImageFont.truetype(os.path.join(FONTS, "inter-latin-500-normal.woff2"), 28)
        y = 330
        for line in TAGLINE[lang].replace("۔ ", "۔\n").split("\n"):
            x = W - 80
            for word in line.split(" "):
                d.text((x, y), word, font=big, fill="white", anchor="rs", direction="rtl")
                x -= d.textlength(word, font=big, direction="rtl") + 18
            y += 82
        d.text((W - 80, 560), SUB["en"], font=small, fill=(169, 179, 203), anchor="rs")
    else:
        big = ImageFont.truetype(os.path.join(FONTS, "sora-latin-700-normal.woff2"), 62)
        small = ImageFont.truetype(os.path.join(FONTS, "inter-latin-500-normal.woff2"), 28)
        parts = TAGLINE[lang].split(". ")
        lines = [parts[0] + ". " + parts[1] + ".", parts[2]]
        d.text((80, 300), lines[0], font=big, fill="white")
        # gradient last line
        tw = int(d.textlength(lines[1], font=big)) + 10
        tmask = Image.new("L", (tw, 90), 0)
        ImageDraw.Draw(tmask).text((0, 0), lines[1], font=big, fill=255)
        img.paste(gradient((tw, 90)), (80, 385), tmask)
        d.text((80, 520), SUB[lang], font=small, fill=(169, 179, 203))
    return img


def main():
    img_dir = os.path.join(ROOT, "assets", "img")
    os.makedirs(img_dir, exist_ok=True)
    with open(os.path.join(ROOT, "favicon.svg"), "w") as f:
        f.write(SVG_MARK)
    with open(os.path.join(img_dir, "logo-mark.svg"), "w") as f:
        f.write(SVG_MARK)
    mark(180, 0.0).convert("RGB").save(os.path.join(ROOT, "apple-touch-icon.png"))  # iOS rounds corners itself
    mark(512).save(os.path.join(img_dir, "logo-512.png"))
    mark(32).save(os.path.join(ROOT, "favicon-32.png"))
    for lang in CFG.LANGS:
        og(lang).save(os.path.join(img_dir, f"og-{lang}.png"), optimize=True)
    print("Images written.")


if __name__ == "__main__":
    main()
