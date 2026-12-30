# Markhor IT Solution website

Static multilingual website for **Markhor IT Solution** (MIT): Build (web, e-commerce, software, apps), Automate (CRM, AI automation, AI agents, funnels) and Grow (ads, SEO/AEO/GEO, content, long-term growth partnership).

Hosted on GitHub Pages. No server, no tracking, no cookies.

## How the site is made

Every HTML page is generated from Python files in `src/`. Edit those, not the HTML.

```
python3 src/build.py          # writes all pages, sitemap.xml, robots.txt, redirects
python3 src/build.py --check  # lists details that still need confirming
python3 src/qa.py             # checks headings, titles, links, JSON-LD, fake data
python3 src/make_images.py    # builds favicon, app icons, logo files and share image from src/brand/
```

Only the Python standard library is needed for `build.py` and `qa.py`. `make_images.py` needs Pillow.

## Where things live

| What | File |
|---|---|
| Business details (email, phone, address, form, booking link) | `src/config.py` |
| English page text | `src/content/en.py` |
| English service pages (22) | `src/content/en_services.py` |
| Privacy, terms, cookies, legal notice | `src/content/en_legal.py` |
| Buttons, menus, form labels (EN/DE/UR) | `src/i18n.py` |
| Icons and the MIT logo mark | `src/icons.py` |
| Page templates | `src/build.py` |
| Styles | `assets/css/main.css` |
| Menu, language choice, form | `assets/js/main.js` |
| Self-hosted fonts (Inter, Sora, Noto Nastaliq Urdu) | `assets/fonts/` |
| Audit and blueprint | `docs/redesign/` |

German (`/de/`) and Urdu (`/ur/`, right-to-left) are added by creating `src/content/de*.py` and `ur*.py`; the build picks them up automatically, with hreflang and the language menu.

## Contact form

Set in `src/config.py`:

- `FORM_ENDPOINT = None` and an `EMAIL`: the form checks the answers, then opens the visitor's email app with them filled in, addressed to `EMAIL`. (Current setup.)
- `FORM_ENDPOINT = "https://..."` with `FORM_PROVIDER`: answers are sent there as JSON. Use a form service such as Formspree; never put secret keys in the site.
- `BOOKING_URL`: when set, "Book a Strategy Call" goes there instead of the contact form.

## Still to confirm

Run `python3 src/build.py --check`. As of 15 December 2026: business address for the legal notice, a form service (optional), a booking link, team text on the About page, real projects and testimonials. The site never shows invented clients, results or testimonials.

## Old URLs

`about.html`, `services.html`, `work.html`, `contact.html`, `privacy.html`, `terms.html` and `cookies.html` redirect to the new folder URLs.

## Theme

The "Aurora ridge" look lives in `assets/css/theme-aurora.css` (loaded after `main.css`) and
`assets/js/aurora.js` (WebGL background and motion, deferred). They change the look only; the
page HTML from `src/build.py` stays the same apart from the two tags in the head. Archivo is
self-hosted in `assets/fonts/` (SIL Open Font License, `OFL-Archivo.txt`).
