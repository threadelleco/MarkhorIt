#!/usr/bin/env python3
"""Markhor IT static site generator (Python standard library only).

    python3 src/build.py          build the site into the repository root
    python3 src/build.py --check  list business details that are still placeholders

Content lives in src/content/<lang>*.py, interface text in src/i18n.py and
business details in src/config.py. Generated files are listed in
.build-manifest so the next build can remove pages that no longer exist.
"""
import hashlib
import html
import importlib
import json
import os
import posixpath
import sys
import urllib.parse
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import config as CFG  # noqa: E402
from i18n import UI  # noqa: E402
from icons import icon, INDUSTRY_ICONS  # noqa: E402
from content.photo_alt import ALT as PHOTO_ALT  # noqa: E402
import content.en_australia as AU  # noqa: E402

E = html.escape
PH = CFG.is_placeholder
BASE_PATH = urllib.parse.urlparse(CFG.BASE_URL).path.rstrip("/") + "/"
YEAR = max(date.today().year, 2027)  # owner asked for 2027 in the footer (31 Dec 2026)
LEGAL_KEYS = ["privacy", "terms", "cookies", "legal-notice"]
OLD_URLS = {"about.html": "about/", "services.html": "services/", "work.html": "work/",
            "contact.html": "contact/", "privacy.html": "privacy/", "terms.html": "terms/",
            "cookies.html": "cookies/"}
# pages that exist in English only (Australia landing page, Australian spelling)
EN_ONLY = {"australia/"}


# ---------------------------------------------------------------------------
# Loading
# ---------------------------------------------------------------------------
def load_lang(lang):
    try:
        C = importlib.import_module(f"content.{lang}")
        S = importlib.import_module(f"content.{lang}_services")
        L = importlib.import_module(f"content.{lang}_legal")
    except ModuleNotFoundError:
        return None
    return C, S, L


LANG_DATA = {l: d for l in CFG.LANGS if (d := load_lang(l))}
LANGS = list(LANG_DATA)
EN_S = LANG_DATA["en"][1]
ORDER = EN_S.ORDER
ALL_SLUGS = [s for c in ORDER for s in ORDER[c]]


def asset_hash(rel):
    with open(os.path.join(ROOT, rel), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()[:10]


# ---------------------------------------------------------------------------
# Context and URL helpers
# ---------------------------------------------------------------------------
def lang_prefix(lang):
    return "" if lang == CFG.DEFAULT_LANG else f"{lang}/"


def rel(cur, target):
    """Relative link from directory `cur` to `target` (dir ending in / or file)."""
    r = posixpath.relpath(target.rstrip("/") or ".", cur.rstrip("/") or ".")
    if target == "" or target.endswith("/"):
        return "./" if r == "." else r + "/"
    return r


class Ctx:
    def __init__(self, lang, path, absolute=False):
        self.lang, self.path, self.absolute = lang, path, absolute
        self.C, self.S, self.L = LANG_DATA[lang]
        self.ui = UI[lang]
        self.out = lang_prefix(lang) + path

    def link(self, target_full):
        return BASE_PATH + target_full if self.absolute else rel(self.out, target_full)

    def u(self, page, lang=None):
        return self.link(lang_prefix(lang or self.lang) + page)

    def a(self, asset):
        return self.link(asset)

    def abs(self, page, lang=None):
        return f"{CFG.BASE_URL}/{lang_prefix(lang or self.lang)}{page}"

    def svc(self, slug):
        return self.S.SERVICES[slug]


def txt(ctx, v):
    if v is None:
        return ""
    if PH(v):
        return f'<span class="ph">{icon("clock")}{E(ctx.ui["placeholder"])}</span>'
    return E(v)


def logo_img(ctx):
    """Owner-supplied logo (src/brand/logo-on-dark.png); header and footer are dark."""
    return (f'<img class="logo-img" src="{ctx.a("assets/img/logo-on-dark.webp")}" alt="{CFG.BRAND}" '
            f'width="213" height="40" decoding="async">')


def symbol_img(ctx, size=52):
    return (f'<img src="{ctx.a("assets/img/symbol.webp")}" alt="" width="{size}" height="{size}" '
            f'loading="lazy" decoding="async">')


def ar():
    return icon("arrow", "ar")


def book_href(ctx):
    return CFG.BOOKING_URL if CFG.BOOKING_URL else ctx.u("contact/") + "?service=strategy#start"


def book_attrs():
    return ' target="_blank" rel="noopener"' if CFG.BOOKING_URL else ""


# ---------------------------------------------------------------------------
# Layout pieces
# ---------------------------------------------------------------------------
def head(ctx, title, desc, page, jsonld, noindex=False):
    ui = ctx.ui
    alts = ""
    if page is not None:
        for l in (["en"] if page in EN_ONLY else LANGS):
            alts += f'<link rel="alternate" hreflang="{UI[l]["locale"].split("_")[0]}" href="{ctx.abs(page, l)}">'
        alts += f'<link rel="alternate" hreflang="x-default" href="{ctx.abs(page, CFG.DEFAULT_LANG)}">'
        canon = f'<link rel="canonical" href="{ctx.abs(page)}">'
    else:
        canon = ""
    og_img = f"{CFG.BASE_URL}/assets/img/og.jpg"
    og_alt = "".join(f'<meta property="og:locale:alternate" content="{UI[l]["locale"]}">' for l in LANGS if l != ctx.lang)
    font = "noto-nastaliq-urdu-arabic-400-normal" if ctx.lang == "ur" else "inter-latin-400-normal"
    head_font = "" if ctx.lang == "ur" else f'\n<link rel="preload" href="{ctx.a("assets/fonts/archivo-latin-wdth-normal.woff2")}" as="font" type="font/woff2" crossorigin>'
    ld = "".join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>' for j in jsonld)
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    return f'''<!doctype html>
<html lang="{UI[ctx.lang]["locale"].split("_")[0]}" dir="{ui["dir"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
{robots}{canon}{alts}
<meta property="og:type" content="website"><meta property="og:site_name" content="{CFG.BRAND}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{ctx.abs(page) if page is not None else CFG.BASE_URL + '/'}"><meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{CFG.BRAND}">
<meta property="og:locale" content="{ui["locale"]}">{og_alt}
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{og_img}">
<meta name="theme-color" content="#080E1C">
<link rel="icon" href="{ctx.a("favicon.ico")}" sizes="48x48"><link rel="icon" href="{ctx.a("favicon-32.png")}" type="image/png" sizes="32x32">
<link rel="manifest" href="{ctx.a("site.webmanifest")}">
<link rel="apple-touch-icon" href="{ctx.a("apple-touch-icon.png")}">
<link rel="preload" href="{ctx.a(f"assets/fonts/{font}.woff2")}" as="font" type="font/woff2" crossorigin>{head_font}
<link rel="stylesheet" href="{ctx.a("assets/css/main.css")}?v={asset_hash("assets/css/main.css")}">
<link rel="stylesheet" href="{ctx.a("assets/css/theme-3030.css")}?v={asset_hash("assets/css/theme-3030.css")}">
<link rel="stylesheet" href="{ctx.a("assets/css/hero-orbit.css")}?v={asset_hash("assets/css/hero-orbit.css")}">
<script>document.documentElement.classList.add("js");setTimeout(function(){{if(!window.MK_READY)document.documentElement.classList.add("rv-off")}},2500)</script>
<script src="{ctx.a("assets/js/main.js")}?v={asset_hash("assets/js/main.js")}" defer></script>
<script src="{ctx.a("assets/js/space.js")}?v={asset_hash("assets/js/space.js")}" defer></script>
{ld}
</head>'''


def lang_switch(ctx, page):
    ui = ctx.ui
    items = ""
    for l in LANGS:
        cur = ' aria-current="true"' if l == ctx.lang else ""
        target = ctx.u(page if page is not None and (page not in EN_ONLY or l == "en") else "", l)
        items += (f'<li><a href="{target}" hreflang="{l}" lang="{l}" data-lang="{l}"{cur}>'
                  f'{E(UI[l]["lang_name"])}</a></li>')
    return (f'<details class="lang"><summary aria-label="{E(ui["language"])}: {E(ui["lang_name"])}">'
            f'{icon("globe")}<span>{ctx.lang.upper()}</span></summary><ul>{items}</ul></details>')


def header(ctx, page, active):
    ui, nav = ctx.ui, ctx.ui["nav"]
    C = ctx.C

    def item(key, p):
        cur = ' aria-current="page"' if active == key else ""
        return f'<li><a href="{ctx.u(p)}"{cur}>{E(nav[key])}</a></li>'

    cols = ""
    for c in ORDER:
        cat = C.CATEGORIES[c]
        links = "".join(f'<li><a href="{ctx.u(f"services/{s}/")}">{E(ctx.svc(s)["name"])}</a></li>' for s in ORDER[c])
        cols += f'<div><h3><a href="{ctx.u(f"services/{c}/")}">{E(cat["name"])} · {E(cat["label"])}</a></h3><ul>{links}</ul></div>'
    cur_s = ' aria-current="page"' if active == "services" else ""
    mega = (f'<li class="has-mega"><a class="mlink" href="{ctx.u("services/")}"{cur_s}>{E(nav["services"])}</a>'
            f'<button class="mtoggle" type="button" aria-expanded="false" aria-controls="mega-{ctx.lang}" '
            f'aria-label="{E(ui["all_services"])}">{icon("chev")}</button>'
            f'<div class="mega" id="mega-{ctx.lang}">{cols}<div class="all"><a class="link-ar" href="{ctx.u("services/")}">'
            f'{E(ui["all_services"])} {ar()}</a></div></div></li>')
    menu = (item("home", "") + item("about", "about/") + mega + item("work", "work/") +
            item("industries", "industries/") +
            (f'<li><a href="{ctx.u("australia/")}"{" aria-current=\"page\"" if active == "australia" else ""}>{E(AU.AUSTRALIA["nav"])}</a></li>'
             if ctx.lang == "en" else "") + item("contact", "contact/") +
            f'<li class="menu-cta"><a class="btn btn-primary on-dark" href="{book_href(ctx)}"{book_attrs()}>{E(ui["cta_book"])}</a></li>')
    return f'''<a class="skip" href="#main">{E(ui["skip"])}</a>
<div class="lang-hint" id="lang-hint" hidden></div>
<header class="site-header"><div class="wrap nav">
<a class="logo" href="{ctx.u("")}" aria-label="{CFG.BRAND}, {E(nav["home"])}">{logo_img(ctx)}</a>
<nav aria-label="{ {"de": "Hauptmenü", "ur": "مرکزی مینو"}.get(ctx.lang, "Main") }"><ul class="menu" id="menu-{ctx.lang}">{menu}</ul></nav>
<div class="nav-tools">{lang_switch(ctx, page)}<a class="btn btn-primary on-dark btn-sm" href="{book_href(ctx)}"{book_attrs()}>{E(ui["cta_book"])}</a>
<button class="burger" type="button" aria-expanded="false" aria-controls="menu-{ctx.lang}" aria-label="{E(ui["menu_open"])}" data-open="{E(ui["menu_open"])}" data-close="{E(ui["menu_close"])}">{icon("menu")}</button></div>
</div></header>'''


def contact_items(ctx, cls=""):
    ui, c = ctx.ui, ctx.ui["contact"]
    out = []
    if CFG.EMAIL:
        if PH(CFG.EMAIL):
            out.append(f'<div>{icon("mail")}<span><small>{E(c["email"])}</small>{txt(ctx, CFG.EMAIL)}</span></div>')
        else:
            out.append(f'<a href="mailto:{E(CFG.EMAIL)}">{icon("mail")}<span><small>{E(c["email"])}</small><span class="ltr">{E(CFG.EMAIL)}</span></span></a>')
    if CFG.PHONE and not PH(CFG.PHONE):
        tel = "".join(ch for ch in CFG.PHONE if ch.isdigit() or ch == "+")
        out.append(f'<a href="tel:{tel}">{icon("phone")}<span><small>{E(c["phone"])}</small><span class="ltr">{E(CFG.PHONE)}</span></span></a>')
    if CFG.WHATSAPP and not PH(CFG.WHATSAPP):
        out.append(f'<a href="https://wa.me/{E(CFG.WHATSAPP)}" target="_blank" rel="noopener">{icon("chat")}<span><small>{E(c["whatsapp"])}</small>{E(c["whatsapp_cta"])}</span></a>')
    out.append(f'<a href="{book_href(ctx)}"{book_attrs()}>{icon("calendar")}<span><small>{E(c["book"])}</small>{E(ui["cta_book"])}</span></a>')
    if CFG.LOCATION:
        out.append(f'<div>{icon("pin")}<span><small>{E(c["location"])}</small><span class="ltr" dir="ltr">{txt(ctx, CFG.LOCATION)}</span></span></div>')
    return "".join(out)


def footer(ctx, page):
    ui, f, nav, C = ctx.ui, ctx.ui["footer"], ctx.ui["nav"], ctx.C
    svc = "".join(f'<li><a href="{ctx.u(f"services/{c}/")}">{E(C.CATEGORIES[c]["name"])}: {E(C.CATEGORIES[c]["label"])}</a></li>' for c in ORDER)
    svc += f'<li><a href="{ctx.u("services/long-term-growth-partnership/")}">{E(ctx.svc("long-term-growth-partnership")["name"])}</a></li>'
    company = "".join(f'<li><a href="{ctx.u(p)}">{E(nav[k])}</a></li>' for k, p in
                      [("about", "about/"), ("work", "work/"), ("industries", "industries/"), ("contact", "contact/")])
    if ctx.lang == "en":
        company += f'<li><a href="{ctx.u("australia/")}">{E(AU.AUSTRALIA["nav"])}</a></li>'
    legal = "".join(f'<li><a href="{ctx.u(k + "/")}">{E(f[lk])}</a></li>' for k, lk in
                    [("privacy", "privacy"), ("terms", "terms"), ("cookies", "cookies"), ("legal-notice", "impressum")])
    social = "".join(f'<li><a href="{E(u)}" target="_blank" rel="noopener me">{E(n)}</a></li>' for n, u in CFG.SOCIAL.items())
    loc = f'<p dir="ltr" class="ltr">{txt(ctx, CFG.LOCATION)}</p>' if CFG.LOCATION else ""
    return f'''<footer class="site-footer"><div class="wrap">
<div class="fgrid">
<div class="fabout"><a class="logo" href="{ctx.u("")}" aria-label="{CFG.BRAND}">{logo_img(ctx)}</a><p>{E(C.SITE["footer_about"])}</p>{loc}</div>
<div><h2>{E(f["services"])}</h2><ul>{svc}</ul></div>
<div><h2>{E(f["company"])}</h2><ul>{company}</ul></div>
<div><h2>{E(f["legal"])}</h2><ul>{legal}</ul></div>
<div><h2>{E(f["contact"])}</h2><ul class="fcontact">{contact_footer(ctx)}{social}</ul></div>
</div>
<div class="fbottom"><span>© {YEAR} {CFG.BRAND}. {E(f["rights"])}</span></div>
</div></footer>
<div class="mcta" id="mcta"><a class="btn btn-primary on-dark" href="{book_href(ctx)}"{book_attrs()}>{E(ui["cta_book"])}</a></div>'''


def contact_footer(ctx):
    c = ctx.ui["contact"]
    out = []
    if CFG.EMAIL and not PH(CFG.EMAIL):
        out.append(f'<li><a class="ltr" href="mailto:{E(CFG.EMAIL)}">{E(CFG.EMAIL)}</a></li>')
    elif CFG.EMAIL:
        out.append(f'<li>{E(c["email"])}: {txt(ctx, CFG.EMAIL)}</li>')
    if CFG.PHONE and not PH(CFG.PHONE):
        tel = "".join(ch for ch in CFG.PHONE if ch.isdigit() or ch == "+")
        out.append(f'<li><a class="ltr" href="tel:{tel}">{E(CFG.PHONE)}</a></li>')
    if CFG.WHATSAPP and not PH(CFG.WHATSAPP):
        out.append(f'<li><a href="https://wa.me/{E(CFG.WHATSAPP)}" target="_blank" rel="noopener">{E(c["whatsapp_cta"])}</a></li>')
    out.append(f'<li><a href="{book_href(ctx)}"{book_attrs()}>{E(ctx.ui["cta_book"])}</a></li>')
    return "".join(out)


def crumbs(ctx, trail):
    """trail: list of (label, page or None). Returns (html, jsonld)."""
    ui = ctx.ui
    full = [(ui["home"], "")] + trail
    lis = ""
    items = []
    for i, (label, p) in enumerate(full, 1):
        if p is not None and i < len(full):
            lis += f'<li><a href="{ctx.u(p)}">{E(label)}</a></li>'
        else:
            lis += f'<li><span aria-current="page">{E(label)}</span></li>'
        items.append({"@type": "ListItem", "position": i, "name": label,
                      "item": ctx.abs(p if p is not None else trail[-1][1] or "")})
    return (f'<nav class="crumbs" aria-label="{E(ui["breadcrumb"])}"><ol>{lis}</ol></nav>',
            {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})


def org_ld(ctx):
    logo = f"{CFG.BASE_URL}/assets/img/logo-512.png"
    org = {"@context": "https://schema.org", "@type": "ProfessionalService", "@id": f"{CFG.BASE_URL}/#org",
           "name": CFG.BRAND, "alternateName": "MIT", "url": f"{CFG.BASE_URL}/", "logo": logo, "image": logo,
           "description": ctx.C.SITE["tagline"], "areaServed": "Worldwide", "knowsLanguage": ["en", "de", "ur"]}
    if CFG.EMAIL and not PH(CFG.EMAIL):
        org["email"] = CFG.EMAIL
        org["contactPoint"] = {"@type": "ContactPoint", "contactType": "customer service", "email": CFG.EMAIL,
                               "availableLanguage": ["English", "German", "Urdu"]}
    if CFG.PHONE and not PH(CFG.PHONE):
        org["telephone"] = CFG.PHONE
    parts = getattr(CFG, "ADDRESS_PARTS", None)
    if parts:
        org["address"] = {"@type": "PostalAddress", **parts}
    if CFG.SOCIAL:
        org["sameAs"] = list(CFG.SOCIAL.values())
    return org


def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def page_html(ctx, title, desc, page, active, body, jsonld=(), noindex=False):
    return (head(ctx, title, desc, page, list(jsonld), noindex) + "\n<body>\n" + header(ctx, page, active) +
            f'\n<main id="main" tabindex="-1">{body}</main>\n' + footer(ctx, page) + "\n</body>\n</html>\n")


# ---------------------------------------------------------------------------
# Reusable sections
# ---------------------------------------------------------------------------
def shead(kicker, h2, sub=None, center=False, hid=None):
    s = f'<p class="sub">{E(sub)}</p>' if sub else ""
    i = f' id="{hid}"' if hid else ""
    return f'<div class="head{" center" if center else ""}"><p class="kicker">{E(kicker)}</p><h2{i}>{E(h2)}</h2>{s}</div>'


def checks(items, cls="checks", ic="check"):
    return f'<ul class="{cls}">' + "".join(f'<li>{icon(ic)}<span>{E(x)}</span></li>' for x in items) + "</ul>"


def faq_block(faqs):
    return '<div class="faq">' + "".join(
        f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in faqs) + "</div>"


def svc_card(ctx, slug, tag="h3"):
    s = ctx.svc(slug)
    prem = f'<span class="badge premium">{icon("star")}{E(ctx.ui["premium"])}</span>' if s.get("premium") else ""
    photo = f"assets/img/services/{slug}.webp"
    if os.path.exists(os.path.join(ROOT, photo)):
        top = (f'<img class="card-img" src="{ctx.a(photo)}" alt="{E(PHOTO_ALT.get(ctx.lang, {}).get(slug) or s.get("photo_alt", s["name"]))}" width="800" height="450" '
               f'loading="lazy" decoding="async">')
        cls = "card has-img rv"
    else:
        top, cls = f'<span class="ic">{icon(s["icon"])}</span>', "card rv"
    return (f'<a class="{cls}" href="{ctx.u(f"services/{slug}/")}">{top}{prem}'
            f'<{tag}>{E(s["name"])}</{tag}><p>{E(s["short"])}</p><span class="link-ar">{E(ctx.ui["learn_more"])} {ar()}</span></a>')


def cta_band(ctx, h2, p, dark_section=False):
    ui = ctx.ui
    return f'''<section class="section {"dark" if dark_section else "light"}"><div class="wrap"><div class="cta-band rv">
<h2>{E(h2)}</h2><p>{E(p)}</p>
<div class="cta-row"><a class="btn btn-primary on-dark" href="{book_href(ctx)}"{book_attrs()}>{E(ui["cta_book_free"])} {ar()}</a>
<a class="btn btn-ghost" style="--x:0" href="{ctx.u("services/")}" data-dark>{E(ui["cta_explore"])}</a></div>
</div></div></section>'''


def process_steps(ctx):
    return '<div class="steps">' + "".join(
        f'<div class="step rv"><h3>{E(s["t"])}</h3><p>{E(s["d"])}</p></div>' for s in ctx.C.PROCESS) + "</div>"


def page_hero(ctx, crumb_html, kicker, h1, sub, ctas=True, extra=""):
    ui = ctx.ui
    btns = ""
    if ctas:
        btns = (f'<div class="cta-row"><a class="btn btn-primary on-dark" href="{book_href(ctx)}"{book_attrs()}>'
                f'{E(ui["cta_book_free"])} {ar()}</a></div>')
    k = f'<p class="kicker">{E(kicker)}</p>' if kicker else ""
    return (f'<section class="page-hero"><div class="wrap">{crumb_html}{k}<h1>{E(h1)}</h1>'
            f'<p class="sub">{E(sub)}</p>{extra}{btns}</div></section>')


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------
def render_home(ctx):
    C, ui, H = ctx.C, ctx.ui, ctx.C.HOME
    h = H["hero"]
    # hero system diagram: nodes on a ring
    import math
    n = len(h["nodes"])
    node_icons = ["code", "users", "bot", "flow", "mega", "search"]
    nodes, wires = "", ""
    for i, label in enumerate(h["nodes"]):
        ang = -math.pi / 2 + i * 2 * math.pi / n
        x, y = 50 + 38 * math.cos(ang), 50 + 38 * math.sin(ang)
        nodes += f'<div class="nd" style="left:{x:.1f}%;top:{y:.1f}%"><span><i></i>{E(label)}</span></div>'
        wires += f'<line class="sp" x1="50" y1="50" x2="{x:.1f}" y2="{y:.1f}"/>'
    ring = '<circle class="ring2" cx="50" cy="50" r="46"/><circle class="ring" cx="50" cy="50" r="38"/>'
    hero_pts = "".join(f'<li>{icon("check")}{E(p)}</li>' for p in h["points"])
    title = h["h1"]
    parts = title.split(". ")
    if len(parts) == 3:
        h1 = f'{E(parts[0])}. {E(parts[1])}. <span class="grad">{E(parts[2])}</span>'
    else:
        h1 = E(title)
    hero = f'''<section class="hero" aria-labelledby="hero-h"><div class="wrap hero-grid">
<div><p class="kicker">{E(h["kicker"])}</p><h1 id="hero-h">{h1}</h1><p class="sub">{E(h["sub"])}</p>
<div class="cta-row"><a class="btn btn-primary on-dark" href="{book_href(ctx)}"{book_attrs()}>{E(h["cta1"])} {ar()}</a>
<a class="btn btn-ghost" href="#solutions">{E(h["cta2"])}</a></div>
<ul class="ticks">{hero_pts}</ul></div>
<div class="system mit-orbit" role="img" aria-label="{E(h["diagram_label"])}">
<svg class="w" viewBox="0 0 100 100" aria-hidden="true">{ring}<g class="spokes">{wires}</g></svg>
<div class="orbit">{nodes}</div><div class="core">{symbol_img(ctx, 58)}{E(h["core"])}</div></div>
</div></section>'''

    it = H["intro"]
    intro = f'''<section class="section light"><div class="wrap"><div class="grid g2 intro">
<div class="rv"><p class="kicker">{E(it["kicker"])}</p><h2>{E(it["h2"])}</h2></div>
<div class="rv"><p class="sub">{E(it["p"])}</p></div>
</div></div></section>'''

    ch = H["challenges"]
    # one icon per challenge, in content order: website, leads, manual work, ad spend, search visibility, disconnected tools
    CHALLENGE_ICONS = ["app", "funnel", "clock", "mega", "search", "link"]
    chal = (f'<section class="section white"><div class="wrap">{shead(ch["kicker"], ch["h2"])}<div class="grid g3">' +
            "".join(f'<div class="card rv"><span class="ic">{icon(CHALLENGE_ICONS[i % len(CHALLENGE_ICONS)])}</span><h3>{E(x["t"])}</h3><p>{E(x["d"])}</p></div>' for i, x in enumerate(ch["items"])) +
            "</div></div></section>")

    so = H["solutions"]
    pillars = ""
    for c in ORDER:
        cat = C.CATEGORIES[c]
        lis = "".join(f'<li>{E(ctx.svc(s)["name"])}</li>' for s in ORDER[c][:6])
        pillars += (f'<a class="card pillar rv" href="{ctx.u(f"services/{c}/")}"><span class="label">{E(cat["label"])}</span>'
                    f'<h3>{E(cat["name"])}</h3><p>{E(cat["desc"])}</p><ul>{lis}</ul>'
                    f'<span class="link-ar">{E(ui["explore"])} {E(cat["name"])} {ar()}</span></a>')
    sol = f'<section class="section dark" id="solutions"><div class="wrap">{shead(so["kicker"], so["h2"], so["sub"])}<div class="grid g3">{pillars}</div></div></section>'

    fe = H["featured"]
    feat = (f'<section class="section light"><div class="wrap"><div class="head-row">{shead(fe["kicker"], fe["h2"])}'
            f'<a class="link-ar" href="{ctx.u("services/")}">{E(fe["all"])} {ar()}</a></div><div class="grid g3">' +
            "".join(svc_card(ctx, s) for s in fe["slugs"]) + "</div></div></section>")

    wy = H["why"]
    why = (f'<section class="section white"><div class="wrap">{shead(wy["kicker"], wy["h2"])}<div class="grid g3">' +
           "".join(f'<div class="rv why"><span class="num">0{i}</span><h3>{E(x["t"])}</h3><p>{E(x["d"])}</p></div>' for i, x in enumerate(wy["items"], 1)) +
           "</div></div></section>")

    ind = H["industries"]
    icards = "".join(f'<a class="card ind rv" href="{ctx.u("industries/")}#{x["key"]}"><span class="ic">{icon(INDUSTRY_ICONS.get(x["key"], "building"))}</span>'
                     f'<h3>{E(x["name"])}</h3><p>{E(x["d"])}</p></a>' for x in C.INDUSTRIES["list"])
    inds = (f'<section class="section dark alt"><div class="wrap"><div class="head-row">{shead(ind["kicker"], ind["h2"], ind["sub"])}'
            f'<a class="link-ar" href="{ctx.u("industries/")}">{E(ind["all"])} {ar()}</a></div><div class="grid g4">{icards}</div></div></section>')

    pr = H["process"]
    proc = f'<section class="section light"><div class="wrap">{shead(pr["kicker"], pr["h2"], pr["sub"])}{process_steps(ctx)}</div></section>'

    tc = H["tech"]
    groups = "".join(f'<div class="tech-group rv"><h3>{E(g["t"])}</h3><ul class="chips">' +
                     "".join(f'<li class="chip">{E(t)}</li>' for t in g["items"]) + "</ul></div>" for g in tc["groups"])
    tech = f'<section class="section dark"><div class="wrap">{shead(tc["kicker"], tc["h2"])}<div class="grid g3">{groups}</div><p class="fine">{E(tc["note"])}</p></div></section>'

    fq = H["faq"]
    faq = f'<section class="section white"><div class="wrap">{shead(fq["kicker"], fq["h2"], center=True)}{faq_block(C.FAQS)}</div></section>'

    cta = cta_band(ctx, H["cta"]["h2"], H["cta"]["p"], dark_section=True)

    body = hero + intro + chal + sol + feat + why + inds + proc + tech + faq + cta
    site = {"@context": "https://schema.org", "@type": "WebSite", "name": CFG.BRAND, "url": ctx.abs(""),
            "inLanguage": ctx.lang, "publisher": {"@id": f"{CFG.BASE_URL}/#org"}}
    return page_html(ctx, H["title"], H["desc"], "", "home", body, [org_ld(ctx), site, faq_ld(C.FAQS)])


def project_card(ctx, p, short=False, tag="h3"):
    W, ui = ctx.C.WORK, ctx.ui
    lb = W["labels"]
    tech = "".join(f'<li class="chip">{E(t)}</li>' for t in p["tech"])
    # concept screen mockups drawn by src/make_work_mockups.py
    shot = {"automate": "clinic-booking", "build": "export-website", "grow": "property-leads"}[p["cat"]]
    art = (f'<div class="art has-img" aria-hidden="true"><img class="art-img" src="{ctx.a(f"assets/img/work/{shot}.webp")}" alt="" '
           f'width="960" height="540" loading="lazy" decoding="async"><span class="art-tag">{E(W["concept_tag"])}</span></div>')
    rows = (f'<div><dt>{E(lb["challenge"])}</dt><dd>{E(p["challenge"])}</dd></div>'
            f'<div><dt>{E(lb["solution"])}</dt><dd>{E(p["solution"])}</dd></div>')
    if not short:
        rows += (f'<div><dt>{E(lb["tech"])}</dt><dd><ul class="chips">{tech}</ul></dd></div>'
                 f'<div><dt>{E(lb["outcome"])}</dt><dd>{E(W["outcome_demo"])}</dd></div>')
    return (f'<article class="card proj rv">{art}<span class="badge">{E(W["demo_badge"])}</span>'
            f'<{tag}{" class=\"h3\"" if tag != "h3" else ""}>{E(p["name"])}</{tag}><p class="small-meta">{E(lb["industry"])}: {E(p["industry"])}</p>'
            f'<dl>{rows}</dl><p class="demo-note">{E(W["demo_note"])}</p></article>')


def render_services_hub(ctx):
    C, ui, SH = ctx.C, ctx.ui, ctx.C.SERVICES_HUB
    cr, ld = crumbs(ctx, [(ui["nav"]["services"], "services/")])
    toc = '<div class="toc">' + "".join(f'<a href="#{c}">{E(C.CATEGORIES[c]["name"])}</a>' for c in ORDER) + "</div>"
    body = page_hero(ctx, cr, SH["kicker"], SH["h1"], SH["sub"], extra=toc)
    shades = ["light", "white", "light"]
    for i, c in enumerate(ORDER):
        cat = C.CATEGORIES[c]
        body += (f'<section class="section {shades[i]}" id="{c}"><div class="wrap"><div class="head-row">'
                 f'{shead(cat["label"], cat["name"] + ": " + cat["tagline"], cat["desc"])}'
                 f'<a class="link-ar" href="{ctx.u(f"services/{c}/")}">{E(ui["explore"])} {E(cat["name"])} {ar()}</a></div>'
                 f'<div class="grid g3">' + "".join(svc_card(ctx, s) for s in ORDER[c]) + "</div></div></section>")
    js = "".join(f'<a class="card rv" href="{ctx.u(f"services/{j["slug"]}/")}"><h3>{E(j["t"])}</h3><p>{E(j["d"])}</p>'
                 f'<span class="link-ar">{E(ctx.svc(j["slug"])["name"])} {ar()}</span></a>' for j in SH["journeys"])
    body += f'<section class="section dark"><div class="wrap">{shead(ui["nav"]["services"], SH["journeys_h2"])}<div class="grid g3">{js}</div></div></section>'
    body += cta_band(ctx, ui["svc"]["cta_h2"], ui["svc"]["cta_p"])
    return page_html(ctx, SH["title"], SH["desc"], "services/", "services", body, [org_ld(ctx), ld])


def render_category(ctx, c):
    C, ui = ctx.C, ctx.ui
    cat = C.CATEGORIES[c]
    page = f"services/{c}/"
    cr, ld = crumbs(ctx, [(ui["nav"]["services"], "services/"), (cat["name"], page)])
    body = page_hero(ctx, cr, cat["label"], cat["h1"], cat["desc"])
    body += (f'<section class="section light"><div class="wrap"><div class="grid g3">' +
             "".join(svc_card(ctx, s, "h2") for s in ORDER[c]) + "</div></div></section>")
    body += f'<section class="section white"><div class="wrap">{shead(C.HOME["process"]["kicker"], C.HOME["process"]["h2"], C.HOME["process"]["sub"])}{process_steps(ctx)}</div></section>'
    others = "".join(f'<li><a class="chip" href="{ctx.u(f"services/{o}/")}">{E(C.CATEGORIES[o]["name"])}: {E(C.CATEGORIES[o]["label"])}</a></li>' for o in ORDER if o != c)
    body += f'<section class="section light"><div class="wrap"><h2 class="h-sm">{E(ui["svc"]["related"])}</h2><ul class="chips" style="margin-top:16px">{others}</ul></div></section>'
    body += cta_band(ctx, ui["svc"]["cta_h2"], ui["svc"]["cta_p"], dark_section=False)
    item_list = {"@context": "https://schema.org", "@type": "ItemList", "name": cat["h1"],
                 "itemListElement": [{"@type": "ListItem", "position": i, "url": ctx.abs(f"services/{s}/"), "name": ctx.svc(s)["name"]}
                                     for i, s in enumerate(ORDER[c], 1)]}
    return page_html(ctx, cat["title"], cat["metadesc"], page, "services", body, [org_ld(ctx), ld, item_list])


def render_service(ctx, slug):
    C, ui, sv = ctx.C, ctx.ui, ctx.ui["svc"]
    s = ctx.svc(slug)
    cat = C.CATEGORIES[s["cat"]]
    page = f"services/{slug}/"
    cr, ld = crumbs(ctx, [(ui["nav"]["services"], "services/"), (cat["name"], f"services/{s['cat']}/"), (s["name"], page)])
    badge = f'<span class="badge premium">{icon("star")}{E(ui["premium"])}</span> ' if s.get("premium") else ""
    secs = [("problems", sv["problems"]), ("solution", sv["solution"]), ("benefits", sv["benefits"]),
            ("deliverables", sv["deliverables"])]
    if s.get("sections"):
        secs.append(("approach", sv["approach"]))
    if s.get("retainer"):
        secs.append(("retainer", s["retainer"]["h2"]))
    secs += [("process", sv["process"]), ("ideal", sv["ideal"]), ("faqs", sv["faqs"])]
    toc = '<div class="toc">' + "".join(f'<a href="#{k}">{E(t)}</a>' for k, t in secs) + "</div>"
    photo = f"assets/img/services/{slug}.webp"
    hero_img = ""
    if os.path.exists(os.path.join(ROOT, photo)):
        hero_img = (f'<figure class="svc-hero-img"><img src="{ctx.a(photo)}" alt="{E(PHOTO_ALT.get(ctx.lang, {}).get(slug) or s["name"])}" '
                    f'width="800" height="450" decoding="async" fetchpriority="high"></figure>')
    hero = (f'<section class="page-hero"><div class="wrap">{cr}<div class="svc-hero{" has-img" if hero_img else ""}"><div class="svc-hero-text">'
            f'<p class="kicker">{E(cat["name"])} · {E(cat["label"])}</p>'
            f'{badge}<h1>{E(s["h1"])}</h1><p class="sub">{E(s["intro"])}</p>'
            f'<div class="cta-row"><a class="btn btn-primary on-dark" href="{book_href(ctx)}"{book_attrs()}>{E(ui["cta_book_free"])} {ar()}</a>'
            f'<a class="btn btn-ghost" href="#deliverables">{E(sv["deliverables"])}</a></div></div>{hero_img}</div>{toc}</div></section>')

    blocks = []
    blocks.append(f'<div class="svc-block" id="problems"><h2>{E(sv["problems"])}</h2>{checks(s["problems"], "checks crosses", "x")}</div>')
    blocks.append(f'<div class="svc-block" id="solution"><h2>{E(sv["solution"])}</h2><p>{E(s["solution"])}</p></div>')
    blocks.append(f'<div class="svc-block" id="benefits"><h2>{E(sv["benefits"])}</h2><div class="benefits">' +
                  "".join(f'<div class="card"><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t, d in s["benefits"]) + "</div></div>")
    blocks.append(f'<div class="svc-block" id="deliverables"><h2>{E(sv["deliverables"])}</h2>{checks(s["deliverables"], "checks deliv")}</div>')
    if s.get("sections"):
        blocks.append(f'<div class="svc-block" id="approach"><h2>{E(sv["approach"])}</h2><div class="benefits">' +
                      "".join(f'<div class="card"><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t, d in s["sections"]) + "</div></div>")
    if s.get("retainer"):
        r = s["retainer"]
        steps = "".join(f'<div class="step"><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t, d in r["steps"])
        blocks.append(f'<div class="svc-block retainer" id="retainer"><h2>{E(r["h2"])}</h2><p>{E(r["p"])}</p>'
                      f'<div class="steps">{steps}</div><p class="fine">{E(r["note"])}</p></div>')
    steps = "".join(f'<li><span><b>{E(p["t"])}</b><span>{E(p["d"])}</span></span></li>' for p in C.PROCESS)
    blocks.append(f'<div class="svc-block" id="process"><h2>{E(sv["process"])}</h2><ol class="mini-steps">{steps}</ol></div>')
    blocks.append(f'<div class="svc-block" id="ideal"><h2>{E(sv["ideal"])}</h2>{checks(s["ideal"])}</div>')
    blocks.append(f'<div class="svc-block" id="faqs"><h2>{E(sv["faqs"])}</h2>{faq_block(s["faqs"]).replace("class=\"faq\"", "class=\"faq left\"")}</div>')

    same = "".join(f'<li><a href="{ctx.u(f"services/{o}/")}"{" aria-current=\"page\"" if o == slug else ""}>{E(ctx.svc(o)["name"])}</a></li>' for o in ORDER[s["cat"]])
    aside = (f'<aside class="svc-aside"><div class="card dark-card"><h2>{E(sv["cta_h2"])}</h2><p>{E(sv["cta_p"])}</p>'
             f'<a class="btn btn-primary on-dark" href="{book_href(ctx)}"{book_attrs()}>{E(ui["cta_book_free"])}</a></div>'
             f'<nav class="card side-nav" aria-label="{E(cat["name"])}"><h2>{E(cat["name"])}</h2><ul>{same}</ul></nav></aside>')
    main = f'<section class="section white"><div class="wrap svc-layout"><div>{"".join(blocks)}</div>{aside}</div></section>'
    related = (f'<section class="section light"><div class="wrap">{shead(sv["related"], sv["related_h2"])}<div class="grid g3">' +
               "".join(svc_card(ctx, r) for r in s["related"]) + "</div></div></section>")
    body = hero + main + related + cta_band(ctx, sv["cta_h2"], sv["cta_p"], dark_section=False)
    svc_ld = {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "serviceType": s["name"],
              "description": s["desc"], "url": ctx.abs(page), "inLanguage": ctx.lang,
              "provider": {"@id": f"{CFG.BASE_URL}/#org"}, "category": cat["label"], "areaServed": "Worldwide"}
    return page_html(ctx, s["title"], s["desc"], page, "services", body, [org_ld(ctx), ld, svc_ld, faq_ld(s["faqs"])])


def render_about(ctx):
    C, ui, A = ctx.C, ctx.ui, ctx.C.ABOUT
    cr, ld = crumbs(ctx, [(ui["nav"]["about"], "about/")])
    body = page_hero(ctx, cr, A["kicker"], A["h1"], A["sub"])
    body += (f'<section class="section light"><div class="wrap grid g2"><div class="rv"><span class="mark-xl">{symbol_img(ctx, 260)}</span></div>'
             f'<div class="rv"><h2>{E(A["name_h2"])}</h2><p class="sub" style="margin-top:16px">{E(A["name_p"])}</p></div></div></section>')
    body += (f'<section class="section dark"><div class="wrap">{shead(ui["nav"]["about"], A["mission_h2"])}<div class="grid g4">' +
             "".join(f'<div class="card rv"><span class="num">0{i}</span><h3>{E(b["t"])}</h3><p>{E(b["d"])}</p></div>' for i, b in enumerate(A["beliefs"], 1)) +
             "</div></div></section>")
    glob = f'<div class="rv"><h2>{E(A["global_h2"])}</h2><p class="sub" style="margin-top:16px">{E(A["global_p"])}</p></div>'
    if PH(A["team_p"]):
        body += f'<section class="section white"><div class="wrap">{glob}</div></section>'
    else:
        body += (f'<section class="section white"><div class="wrap grid g2"><div class="rv"><h2>{E(A["team_h2"])}</h2>'
                 f'<p class="sub" style="margin-top:16px">{E(A["team_p"])}</p></div>{glob}</div></section>')
    body += f'<section class="section light"><div class="wrap">{shead(C.HOME["process"]["kicker"], C.HOME["process"]["h2"])}{process_steps(ctx)}</div></section>'
    body += cta_band(ctx, C.HOME["cta"]["h2"], C.HOME["cta"]["p"], dark_section=False)
    about_ld = {"@context": "https://schema.org", "@type": "AboutPage", "name": A["title"], "url": ctx.abs("about/"),
                "about": {"@id": f"{CFG.BASE_URL}/#org"}}
    return page_html(ctx, A["title"], A["desc"], "about/", "about", body, [org_ld(ctx), ld, about_ld])


def before_after(ctx, T, hid=None):
    """Before/after concept pair (tradie website). T holds the ba_* strings."""
    fig = ""
    for k, img in (("before", "tradie-before"), ("after", "tradie-after")):
        fig += (f'<figure class="ba-item proj rv"><div class="art has-img"><img class="art-img" src="{ctx.a(f"assets/img/work/{img}.webp")}" '
                f'alt="{E(T["ba_alt_" + k])}" width="960" height="540" loading="lazy" decoding="async">'
                f'<span class="art-tag">{E(T["ba_" + k])}</span></div></figure>')
    return (f'<section class="section white"><div class="wrap">{shead(T["ba_kicker"], T["ba_h2"], hid=hid)}'
            f'<div class="grid g2 ba">{fig}</div><p class="demo-note" style="margin-top:16px">{E(T["ba_note"])}</p></div></section>')


def render_work(ctx):
    C, ui, W = ctx.C, ctx.ui, ctx.C.WORK
    cr, ld = crumbs(ctx, [(ui["nav"]["work"], "work/")])
    body = page_hero(ctx, cr, W["kicker"], W["h1"], W["sub"])
    body += '<section class="section light"><div class="wrap"><div class="grid g3">' + "".join(project_card(ctx, p, tag="h2") for p in W["projects"]) + "</div></div></section>"
    body += before_after(ctx, W)
    body += cta_band(ctx, W["share_h2"], ui["svc"]["cta_p"], dark_section=False)
    return page_html(ctx, W["title"], W["desc"], "work/", "work", body, [org_ld(ctx), ld])


def ph_marker(label):
    return f'<span class="ph">{icon("clock")}{E(label)}</span>'


def render_australia(ctx):
    A, ui = AU.AUSTRALIA, ctx.ui
    cr, ld = crumbs(ctx, [(A["crumb"], "australia/")])
    audit_href = ctx.u("contact/") + "?service=website#start"
    btns = (f'<div class="cta-row"><a class="btn btn-primary on-dark" href="{audit_href}">{E(A["cta_audit"])} {ar()}</a>'
            f'<a class="btn btn-ghost" href="{book_href(ctx)}"{book_attrs()}>{E(A["cta_call"])}</a></div>')
    extra = f'<p class="au-tagline">{E(A["tagline"])}</p>'
    body = page_hero(ctx, cr, A["kicker"], A["h1"], A["sub"], ctas=False, extra=extra + btns)
    body += (f'<section class="section light"><div class="wrap">{shead(A["why_kicker"], A["why_h2"])}<div class="grid g4">' +
             "".join(f'<div class="card rv"><span class="ic">{icon(w["ic"])}</span><h3>{E(w["t"])}</h3><p>{E(w["d"])}</p></div>' for w in A["why"]) +
             "</div></div></section>")
    body += (f'<section class="section dark" id="audit"><div class="wrap grid g2"><div class="rv">{shead(A["audit_kicker"], A["audit_h2"])}'
             f'<p class="sub" style="margin-top:16px">{E(A["audit_p"])}</p><div class="cta-row" style="margin-top:24px">'
             f'<a class="btn btn-primary on-dark" href="{audit_href}">{E(A["cta_audit"])} {ar()}</a></div></div>'
             f'<div class="rv">{checks(A["audit_items"])}</div></div></section>')
    plans = ""
    for pl in A["plans"]:
        price = AU.PRICES_AUD.get(pl["key"])
        price_html = f'<p class="au-price">{E(price)}</p>' if price else f'<p class="au-price">{ph_marker(A["price_label"])}</p>'
        plans += (f'<div class="card rv au-plan"><h3>{E(pl["name"])}</h3><p class="small-meta">{E(pl["for"])}</p>{price_html}'
                  f'{checks(pl["items"])}</div>')
    body += (f'<section class="section light"><div class="wrap">{shead(A["plans_kicker"], A["plans_h2"])}<div class="grid g3">{plans}</div>'
             f'<p class="demo-note" style="margin-top:16px">{E(A["plans_note"])}</p></div></section>')
    g = A["guarantee"].get(AU.GUARANTEE) if AU.GUARANTEE else None
    g_html = f'<p class="sub">{E(g)}</p>' if g else (f'<p>{ph_marker(A["guarantee_label"])}</p>'
                                                     f'<p class="sub" style="margin-top:12px">{E(A["guarantee"]["approval"])}</p>'
                                                     f'<p class="sub" style="margin-top:8px">{E(A["guarantee"]["revisions"])}</p>')
    d_html = f'<p class="au-price">{E(AU.FOUNDING_DISCOUNT)}</p>' if AU.FOUNDING_DISCOUNT else f'<p>{ph_marker(A["founding_label"])}</p>'
    body += (f'<section class="section white"><div class="wrap grid g2">'
             f'<div class="card rv"><p class="kicker">{E(A["guarantee_kicker"])}</p><h2 class="h3">{E(A["guarantee_h2"])}</h2>{g_html}</div>'
             f'<div class="card rv"><p class="kicker">{E(A["founding_kicker"])}</p><h2 class="h3">{E(A["founding_h2"])}</h2>'
             f'<p class="sub">{E(A["founding_p"])}</p>{d_html}</div></div></section>')
    body += before_after(ctx, A)
    body += f'<section class="section light"><div class="wrap">{shead("FAQ", A["faq_h2"])}{faq_block(A["faq"])}</div></section>'
    body += (f'<section class="section light"><div class="wrap"><div class="cta-band rv"><h2>{E(A["cta_h2"])}</h2><p>{E(A["cta_p"])}</p>'
             f'<div class="cta-row"><a class="btn btn-primary on-dark" href="{audit_href}">{E(A["cta_audit"])} {ar()}</a></div></div></div></section>')
    svc_ld = {"@context": "https://schema.org", "@type": "Service", "name": A["h1"], "serviceType": "Website design for tradespeople",
              "areaServed": {"@type": "Country", "name": "Australia"}, "provider": {"@id": f"{CFG.BASE_URL}/#org"},
              "url": ctx.abs("australia/")}
    return page_html(ctx, A["title"], A["desc"], "australia/", "australia", body, [org_ld(ctx), ld, faq_ld(A["faq"]), svc_ld])


def render_industries(ctx):
    C, ui, I = ctx.C, ctx.ui, ctx.C.INDUSTRIES
    cr, ld = crumbs(ctx, [(ui["nav"]["industries"], "industries/")])
    body = page_hero(ctx, cr, I["kicker"], I["h1"], I["sub"])
    rows = ""
    for i, x in enumerate(I["list"]):
        links = "".join(f'<li><a class="chip" href="{ctx.u(f"services/{s}/")}">{E(ctx.svc(s)["name"])}</a></li>' for s in x["slugs"])
        rows += (f'<section class="section {"light" if i % 2 == 0 else "white"}" id="{x["key"]}"><div class="wrap grid g2 ind-row">'
                 f'<div class="rv"><span class="ic">{icon(INDUSTRY_ICONS.get(x["key"], "building"))}</span><h2>{E(x["name"])}</h2><p class="sub">{E(x["d"])}</p></div>'
                 f'<div class="rv"><h3>{E(ui["ind_needs"])}</h3>{checks(x["needs"])}<h3 style="margin-top:24px">{E(ui["ind_services"])}</h3><ul class="chips">{links}</ul></div>'
                 f'</div></section>')
    body += rows + cta_band(ctx, ui["svc"]["cta_h2"], ui["svc"]["cta_p"], dark_section=True)
    return page_html(ctx, I["title"], I["desc"], "industries/", "industries", body, [org_ld(ctx), ld])


def form_html(ctx):
    f, ui = ctx.ui["form"], ctx.ui
    mode = "endpoint" if CFG.FORM_ENDPOINT else ("mailto" if CFG.EMAIL and not PH(CFG.EMAIL) else "setup")
    svc_vals = ["website", "software", "crm", "ai-agents", "ads", "seo", "growth-partnership", "strategy", "unsure"]
    svc_opts = "".join(f'<label><input type="checkbox" name="service" value="{v}" data-label="{E(t)}"><span>{E(t)}</span></label>'
                       for v, t in zip(svc_vals, f["service_opts"]))
    bt = "".join(f'<option>{E(o)}</option>' for o in f["btype_opts"])
    bg = "".join(f'<option>{E(o)}</option>' for o in f["budget_opts"])
    pref_vals = ["email", "phone", "whatsapp", "video"]
    pref = "".join(f'<label><input type="radio" name="pref" value="{v}" data-label="{E(t)}"{" checked" if i == 0 else ""}><span>{E(t)}</span></label>'
                   for i, (v, t) in enumerate(zip(pref_vals, f["pref_opts"])))
    req = f'<span class="req" aria-hidden="true">*</span>'
    setup = (f'<div class="alert info" role="note"><h3>{E(f["setup_h"])}</h3><p>{E(f["setup_p"])}</p></div>' if mode == "setup" else "")
    disabled = " disabled" if mode == "setup" else ""
    email_attr = "" if mode == "setup" or not CFG.EMAIL or PH(CFG.EMAIL) else f' data-email="{E(CFG.EMAIL)}"'
    ep = f' data-endpoint="{E(CFG.FORM_ENDPOINT)}"' if CFG.FORM_ENDPOINT else ""
    book = ""
    if CFG.BOOKING_URL:
        book = f'<a class="btn btn-ghost" href="{E(CFG.BOOKING_URL)}" target="_blank" rel="noopener">{icon("calendar")}{E(f["book_now"])}</a>'
    return f'''<form class="form" id="inquiry" novalidate data-mode="{mode}"{ep}{email_attr} data-subject="{E(f["subject"])}"
 data-msg-sending="{E(f["sending"])}" data-msg-submit="{E(f["submit"])}" data-lang="{ctx.lang}">
<h2 id="start" tabindex="-1">{E(ctx.C.CONTACT["form_h2"])}</h2>{setup}
<fieldset class="field" id="f-service"><legend>{E(f["service"])} {req}</legend><div class="opts">{svc_opts}</div><p class="msg" id="e-service" data-msg="{E(f["err_service"])}"></p></fieldset>
<div class="row"><div class="field"><label for="f-name">{E(f["name"])} {req}</label><input id="f-name" name="name" autocomplete="name" required aria-describedby="e-name"><p class="msg" id="e-name" data-msg="{E(f["err_name"])}"></p></div>
<div class="field"><label for="f-email">{E(f["email"])} {req}</label><input id="f-email" name="email" type="email" autocomplete="email" required aria-describedby="e-email" dir="ltr"><p class="msg" id="e-email" data-msg="{E(f["err_email"])}"></p></div></div>
<div class="row"><div class="field"><label for="f-phone">{E(f["phone"])}</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" dir="ltr"></div>
<div class="field"><label for="f-company">{E(f["company"])}</label><input id="f-company" name="company" autocomplete="organization"></div></div>
<div class="row"><div class="field"><label for="f-country">{E(f["country"])}</label><input id="f-country" name="country" autocomplete="country-name" placeholder="{E(f["country_ph"])}"></div>
<div class="field"><label for="f-btype">{E(f["btype"])}</label><select id="f-btype" name="business_type">{bt}</select></div></div>
<div class="field"><label for="f-budget">{E(f["budget"])}</label><select id="f-budget" name="budget">{bg}</select></div>
<div class="field"><label for="f-message">{E(f["message"])} {req}</label><textarea id="f-message" name="message" required aria-describedby="e-message" placeholder="{E(f["message_ph"])}"></textarea><p class="msg" id="e-message" data-msg="{E(f["err_message"])}"></p></div>
<fieldset class="field"><legend>{E(f["pref"])}</legend><div class="opts">{pref}</div></fieldset>
<div class="hp" aria-hidden="true"><label for="f-web">Website</label><input id="f-web" name="_gotcha" tabindex="-1" autocomplete="off"></div>
<div class="field"><label class="consent"><input type="checkbox" id="f-consent" name="consent" required aria-describedby="e-consent"><span>{E(f["consent"])} <a href="{ctx.u("privacy/")}">{E(ui["footer"]["privacy"])}</a></span></label><p class="msg" id="e-consent" data-msg="{E(f["err_consent"])}"></p></div>
<div class="cta-row"><button class="btn btn-primary" type="submit"{disabled}>{E(f["submit"])} {ar()}</button>{book}</div>
<div class="form-status" role="status" aria-live="polite" tabindex="-1"></div>
<template id="t-ok"><div class="alert ok"><h3>{E(f["ok_h"])}</h3><p>{E(f["ok_p"])}</p>{book}</div></template>
<template id="t-mail"><div class="alert info"><h3>{E(f["mail_h"])}</h3><p>{E(f["mail_p"])} <a class="ltr" href="mailto:{E(CFG.EMAIL if not PH(CFG.EMAIL) else "")}">{E(CFG.EMAIL if not PH(CFG.EMAIL) else "")}</a></p></div></template>
<template id="t-fail"><div class="alert err"><p>{E(f["fail"])}</p></div></template>
</form>'''


def render_contact(ctx):
    C, ui, K = ctx.C, ctx.ui, ctx.C.CONTACT
    cr, ld = crumbs(ctx, [(ui["nav"]["contact"], "contact/")])
    body = page_hero(ctx, cr, K["kicker"], K["h1"], K["sub"], ctas=False)
    nxt = "".join(f'<li>{E(n)}</li>' for n in K["next"])
    body += (f'<section class="section light"><div class="wrap contact-grid">{form_html(ctx)}'
             f'<aside><h2 class="h-sm">{E(K["direct_h2"])}</h2><div class="direct" style="margin-top:16px">{contact_items(ctx)}</div>'
             f'<h2 class="h-sm" style="margin-top:40px">{E(K["next_h2"])}</h2><ol class="next" style="margin-top:16px">{nxt}</ol></aside>'
             f'</div></section>')
    cp = {"@context": "https://schema.org", "@type": "ContactPage", "name": K["title"], "url": ctx.abs("contact/"),
          "about": {"@id": f"{CFG.BASE_URL}/#org"}}
    return page_html(ctx, K["title"], K["desc"], "contact/", "contact", body, [org_ld(ctx), ld, cp])


def legal_values(ctx):
    L, ui = ctx.L, ctx.ui

    def v(x):
        return x if x and not PH(x) else f"[{ui['placeholder']}]"
    route = L.FORM_ROUTE["endpoint"].format(provider=CFG.FORM_PROVIDER or "[" + ui["placeholder"] + "]") if CFG.FORM_ENDPOINT else L.FORM_ROUTE["mailto"]
    phone_line = f'{ui["contact"]["phone"]}: {CFG.PHONE}' if CFG.PHONE and not PH(CFG.PHONE) else ""
    return {"brand": CFG.BRAND, "legal_name": v(CFG.LEGAL_NAME), "address": v(CFG.LEGAL_ADDRESS),
            "country": v(CFG.LEGAL_COUNTRY), "email": v(CFG.EMAIL), "form_route": route, "phone_line": phone_line}


def render_legal(ctx, key):
    ui, L = ctx.ui, ctx.L
    P = L.PAGES[key]
    vals = legal_values(ctx)
    page = f"{key}/"
    cr, ld = crumbs(ctx, [(P["h1"], page)])

    def fill(t):
        out = E(t.format(**vals))
        return out.replace(E(f"[{ui['placeholder']}]"), f'<span class="ph">{E(ui["placeholder"])}</span>')
    body_s = ""
    for h, blocks in P["sections"]:
        inner = ""
        for b in blocks:
            if isinstance(b, tuple):
                inner += "<ul>" + "".join(f"<li>{fill(x)}</li>" for x in b[1]) + "</ul>"
            else:
                t = fill(b)
                if t:
                    inner += f"<p>{t}</p>"
        body_s += f"<h2>{E(h)}</h2>{inner}"
    draft = any(PH(x) for x in [CFG.LEGAL_NAME, CFG.LEGAL_ADDRESS, CFG.LEGAL_COUNTRY, CFG.EMAIL])
    note = f'<div class="note-box" role="note">{E(L.DRAFT_NOTE)}</div>' if draft else ""
    body = page_hero(ctx, cr, None, P["h1"], P["intro"], ctas=False)
    body += (f'<section class="section white"><div class="wrap"><article class="prose">{note}'
             f'<p class="fine">{E(ui["updated"])}: {E(L.UPDATED)}</p>{body_s}</article></div></section>')
    return page_html(ctx, P["title"], P["desc"], page, None, body, [org_ld(ctx), ld])


def render_404(ctx):
    N, ui = ctx.C.NOTFOUND, ctx.ui
    links = "".join(f'<li><a class="chip" href="{ctx.u(p)}">{E(t)}</a></li>' for t, p in
                    [(ui["nav"]["home"], ""), (ui["nav"]["services"], "services/"), (ui["nav"]["work"], "work/"), (ui["nav"]["contact"], "contact/")])
    body = (f'<section class="page-hero"><div class="wrap"><p class="kicker">404</p><h1>{E(N["h1"])}</h1>'
            f'<p class="sub">{E(N["p"])}</p><ul class="chips" style="margin-top:28px">{links}</ul></div></section>')
    return page_html(ctx, N["title"], N["p"], None, None, body, noindex=True)


def redirect_stub(target_rel, target_abs):
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Moved</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{target_abs}">
<meta http-equiv="refresh" content="0; url={target_rel}">
<script>location.replace("{target_rel}"+location.hash)</script></head>
<body><p>This page has moved: <a href="{target_rel}">{target_abs}</a></p></body></html>
'''


# ---------------------------------------------------------------------------
# Sitemap, robots
# ---------------------------------------------------------------------------
def all_pages():
    pages = ["", "about/", "services/"] + [f"services/{c}/" for c in ORDER] + [f"services/{s}/" for s in ALL_SLUGS]
    pages += ["work/", "industries/", "australia/", "contact/"] + [f"{k}/" for k in LEGAL_KEYS]
    return pages


def sitemap():
    today = date.today().isoformat()
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for p in all_pages():
        if p in EN_ONLY:
            out.append(f'<url><loc>{CFG.BASE_URL}/{p}</loc><lastmod>{today}</lastmod>'
                       f'<xhtml:link rel="alternate" hreflang="en" href="{CFG.BASE_URL}/{p}"/>'
                       f'<xhtml:link rel="alternate" hreflang="x-default" href="{CFG.BASE_URL}/{p}"/></url>')
            continue
        for l in LANGS:
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{a}" href="{CFG.BASE_URL}/{lang_prefix(a)}{p}"/>' for a in LANGS)
            alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{CFG.BASE_URL}/{p}"/>'
            out.append(f'<url><loc>{CFG.BASE_URL}/{lang_prefix(l)}{p}</loc><lastmod>{today}</lastmod>{alts}</url>')
    out.append("</urlset>\n")
    return "\n".join(out)


# ---------------------------------------------------------------------------
# Build
# ---------------------------------------------------------------------------
def check():
    items = [(k, getattr(CFG, k)) for k in ["EMAIL", "PHONE", "WHATSAPP", "LOCATION", "LEGAL_NAME", "LEGAL_ADDRESS",
                                            "LEGAL_COUNTRY", "FORM_ENDPOINT", "BOOKING_URL"]]
    optional = {"PHONE", "WHATSAPP"}  # None means "deliberately not shown", not a gap
    todo = [k for k, v in items if PH(v) or (v is None and k not in optional)]
    for l in LANGS:
        C = LANG_DATA[l][0]
        if PH(C.ABOUT.get("team_p", "")):
            todo.append(f"{l}: ABOUT team_p")
    todo += [f"australia: AUD price ({k})" for k, v in AU.PRICES_AUD.items() if not v]
    if not AU.FOUNDING_DISCOUNT:
        todo.append("australia: founding client discount")
    if not AU.GUARANTEE:
        todo.append("australia: guarantee choice")
    missing = [l for l in CFG.LANGS if l not in LANGS]
    print("Still to confirm:" if todo else "No placeholders left.")
    for t in todo:
        print("  -", t)
    if missing:
        print("Languages without content yet:", ", ".join(missing))
    return todo


def write(path, content, manifest):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    manifest.append(path)


def build():
    manifest = []
    for lang in LANGS:
        def P(page, render, *args):
            ctx = Ctx(lang, page)
            write(ctx.out + "index.html", render(ctx, *args), manifest)
        P("", render_home)
        P("about/", render_about)
        P("services/", render_services_hub)
        for c in ORDER:
            P(f"services/{c}/", render_category, c)
        for s in ALL_SLUGS:
            P(f"services/{s}/", render_service, s)
        P("work/", render_work)
        P("industries/", render_industries)
        if lang == "en":
            P("australia/", render_australia)
        write(f"{lang_prefix(lang)}insights/index.html", redirect_stub("../", f"{CFG.BASE_URL}/{lang_prefix(lang)}"), manifest)
        P("contact/", render_contact)
        for k in LEGAL_KEYS:
            P(f"{k}/", render_legal, k)
    write("404.html", render_404(Ctx(CFG.DEFAULT_LANG, "", absolute=True)), manifest)
    for old, new in OLD_URLS.items():
        write(old, redirect_stub(new, f"{CFG.BASE_URL}/{new}"), manifest)
    write("sitemap.xml", sitemap(), manifest)
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {CFG.BASE_URL}/sitemap.xml\n", manifest)
    write(".nojekyll", "", manifest)

    # remove pages generated by an earlier build that no longer exist
    mpath = os.path.join(ROOT, ".build-manifest")
    if os.path.exists(mpath):
        old = set(open(mpath, encoding="utf-8").read().split())
        for stale in sorted(old - set(manifest)):
            fp = os.path.join(ROOT, stale)
            if os.path.isfile(fp):
                os.remove(fp)
                d = os.path.dirname(fp)
                while d != ROOT and os.path.isdir(d) and not os.listdir(d):
                    os.rmdir(d)
                    d = os.path.dirname(d)
    with open(mpath, "w", encoding="utf-8") as f:
        f.write("\n".join(sorted(manifest)) + "\n")
    print(f"Built {len(manifest)} files for {', '.join(LANGS)}.")
    check()


if __name__ == "__main__":
    if "--check" in sys.argv:
        sys.exit(1 if check() else 0)
    build()
