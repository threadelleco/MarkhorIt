#!/usr/bin/env python3
"""Build the favicon, app icons, logo files and share image from the brand masters.

The masters in src/brand/ were supplied by the site owner on 30 December 2026:
    logo-on-dark.png        1200x226  logo for dark backgrounds (header, footer)
    logo-on-light.png       1200x226  logo for light backgrounds
    share-image.png         1200x630  social share image (all languages)
    app-icon-512.png        512x512   symbol / app icon (transparent corners)
    app-icon-192.png        192x192
    app-icon-maskable-512.png 512x512 full-bleed icon for Android
    apple-touch-icon-180.png  180x180

Needs Pillow. Run after replacing a master:
    python3 src/make_images.py
"""
import json
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import config as CFG  # noqa: E402

BRAND = os.path.join(HERE, "brand")
IMG = os.path.join(ROOT, "assets", "img")
LOGO_H = 80  # header shows the logo at 40px tall; 2x for sharp screens


def src(name):
    return Image.open(os.path.join(BRAND, name))


def png(im, path):
    im.save(os.path.join(ROOT, path), "PNG", optimize=True)


def main():
    os.makedirs(IMG, exist_ok=True)
    icon = src("app-icon-512.png").convert("RGBA")

    # favicons
    icon.save(os.path.join(ROOT, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])
    for px in (16, 32):
        png(icon.resize((px, px), Image.LANCZOS), f"favicon-{px}.png")
    png(src("apple-touch-icon-180.png").convert("RGB"), "apple-touch-icon.png")

    # app icons (web app manifest) and the logo used in structured data
    png(src("app-icon-192.png").convert("RGBA"), "assets/img/icon-192.png")
    png(icon, "assets/img/icon-512.png")
    png(src("app-icon-maskable-512.png").convert("RGB"), "assets/img/icon-maskable-512.png")
    png(icon, "assets/img/logo-512.png")
    # symbol at display sizes (hub diagram, About page)
    sym = icon.resize((256, 256), Image.LANCZOS)
    sym.save(os.path.join(IMG, "symbol.webp"), "WEBP", quality=90, method=6)

    # header/footer logo
    for variant in ("on-dark", "on-light"):
        logo = src(f"logo-{variant}.png").convert("RGBA")
        bbox = logo.getbbox()
        if bbox:
            logo = logo.crop(bbox)
        w = round(logo.width * LOGO_H / logo.height)
        small = logo.resize((w, LOGO_H), Image.LANCZOS)
        small.save(os.path.join(IMG, f"logo-{variant}.webp"), "WEBP", quality=92, method=6)
        png(small, f"assets/img/logo-{variant}.png")
        print(f"logo-{variant}: {w}x{LOGO_H}")

    # social share image, one for every language
    src("share-image.png").convert("RGB").save(os.path.join(IMG, "og.jpg"), "JPEG", quality=88, optimize=True,
                                                 progressive=True)

    manifest = {
        "name": CFG.BRAND,
        "short_name": "Markhor IT",
        "start_url": "./",
        "scope": "./",
        "display": "standalone",
        "background_color": "#080E1C",
        "theme_color": "#080E1C",
        "icons": [
            {"src": "assets/img/icon-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "assets/img/icon-512.png", "sizes": "512x512", "type": "image/png"},
            {"src": "assets/img/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
        ],
    }
    with open(os.path.join(ROOT, "site.webmanifest"), "w") as f:
        json.dump(manifest, f, indent=2)
        f.write("\n")
    print("Brand images written.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
