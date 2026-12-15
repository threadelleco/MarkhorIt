#!/usr/bin/env python3
"""Quality checks over the built site (run after build.py).

    python3 src/qa.py

Checks every generated page for: one h1, heading order, duplicate ids,
broken internal links and anchors, missing alt text, title/description
length, canonical + hreflang, valid JSON-LD, leftover raw placeholders and
known fake details from the old site. Exits 1 if any error is found.
"""
import json
import os
import re
import sys
import urllib.parse
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FAKE = ["555-0147", "Madison Ave", "New York", "Taking on 3 new partners", "PLACEHOLDER", "hello@markhorit.com"]


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.heads, self.ids, self.links, self.imgs, self.meta, self.ld = [], [], [], [], {}, []
        self.title, self._in_title, self._in_ld, self._buf = "", False, False, ""
        self.canonical, self.hreflang = None, []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if re.fullmatch(r"h[1-6]", tag):
            self.heads.append(int(tag[1]))
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "a" and "href" in a:
            self.links.append(a["href"])
        if tag in ("link", "script") and a.get("href" if tag == "link" else "src"):
            if tag == "link" and a.get("rel") in ("canonical",):
                self.canonical = a["href"]
            elif tag == "link" and a.get("rel") == "alternate" and a.get("hreflang"):
                self.hreflang.append(a["hreflang"])
            elif tag == "link" and a.get("rel") in ("stylesheet", "icon", "apple-touch-icon", "preload"):
                self.links.append(a["href"])
            elif tag == "script":
                self.links.append(a["src"])
        if tag == "img":
            self.imgs.append(a)
        if tag == "meta" and a.get("name") in ("description", "robots"):
            self.meta[a["name"]] = a.get("content", "")
        if tag == "title":
            self._in_title = True
        if tag == "script" and a.get("type") == "application/ld+json":
            self._in_ld, self._buf = True, ""

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        if tag == "script" and self._in_ld:
            self.ld.append(self._buf)
            self._in_ld = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._in_ld:
            self._buf += data


def pages():
    for line in open(os.path.join(ROOT, ".build-manifest"), encoding="utf-8").read().split():
        if line.endswith(".html"):
            yield line


def main():
    errors, warns = [], []
    id_cache = {}
    parsed = {}
    for rel in pages():
        txt = open(os.path.join(ROOT, rel), encoding="utf-8").read()
        p = Page()
        p.feed(txt)
        parsed[rel] = (p, txt)
        id_cache[rel] = set(p.ids)
    for rel, (p, txt) in parsed.items():
        stub = 'http-equiv="refresh"' in txt
        if stub:
            continue
        noindex = "noindex" in p.meta.get("robots", "")
        if p.heads.count(1) != 1:
            errors.append(f"{rel}: {p.heads.count(1)} h1")
        for a, b in zip(p.heads, p.heads[1:]):
            if b > a + 1:
                errors.append(f"{rel}: heading jump h{a}->h{b}")
                break
        dup = {i for i in p.ids if p.ids.count(i) > 1}
        if dup:
            errors.append(f"{rel}: duplicate ids {sorted(dup)}")
        for img in p.imgs:
            if "alt" not in img:
                errors.append(f"{rel}: img without alt {img.get('src')}")
        if not noindex:
            if not p.canonical:
                errors.append(f"{rel}: no canonical")
            if "x-default" not in p.hreflang:
                errors.append(f"{rel}: no hreflang x-default")
            tl, dl = len(p.title), len(p.meta.get("description", ""))
            if tl > 65:
                warns.append(f"{rel}: title {tl} chars")
            if not 70 <= dl <= 165:
                warns.append(f"{rel}: description {dl} chars")
        for j in p.ld:
            try:
                json.loads(j)
            except ValueError as e:
                errors.append(f"{rel}: bad JSON-LD {e}")
        visible = re.sub(r"<script.*?</script>|<[^>]+>", " ", txt, flags=re.S)
        for f in FAKE:
            if f in visible:
                errors.append(f"{rel}: contains '{f}'")
        base = os.path.dirname(rel)
        for href in p.links:
            u = urllib.parse.urlparse(href)
            if u.scheme or href.startswith(("mailto:", "tel:", "//")):
                continue
            if rel == "404.html":
                continue  # absolute links, checked on the live site
            path, frag = u.path, u.fragment
            if not path:
                target = rel
            else:
                target = os.path.normpath(os.path.join(base, path))
                if path.endswith("/") or os.path.isdir(os.path.join(ROOT, target)):
                    target = os.path.join(target, "index.html")
                target = os.path.normpath(target)
            if not os.path.exists(os.path.join(ROOT, target)):
                errors.append(f"{rel}: broken link {href}")
            elif frag and target in id_cache and frag not in id_cache[target]:
                errors.append(f"{rel}: missing anchor {href}")
    for e in errors:
        print("ERROR", e)
    for w in warns:
        print("warn ", w)
    print(f"{len(parsed)} files checked, {len(errors)} errors, {len(warns)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
