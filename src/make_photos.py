"""Optimise service card photos.

Put one licensed photo per service in src/photos/<service-slug>.jpg (or .png/.webp),
then run: python3 src/make_photos.py
Writes assets/img/services/<slug>.webp at 800x500 (16:10, centre crop).
Record each photo's source and licence in src/photos/CREDITS.md.
"""
import os
import sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src", "photos")
OUT = os.path.join(ROOT, "assets", "img", "services")
W, H = 800, 500


def main():
    os.makedirs(OUT, exist_ok=True)
    n = 0
    for f in sorted(os.listdir(SRC)) if os.path.isdir(SRC) else []:
        slug, ext = os.path.splitext(f)
        if ext.lower() not in (".jpg", ".jpeg", ".png", ".webp"):
            continue
        im = Image.open(os.path.join(SRC, f)).convert("RGB")
        scale = max(W / im.width, H / im.height)
        im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
        left, top = (im.width - W) // 2, (im.height - H) // 2
        im.crop((left, top, left + W, top + H)).save(os.path.join(OUT, slug + ".webp"), "WEBP", quality=78, method=6)
        n += 1
    print(f"Optimised {n} photos into assets/img/services/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
