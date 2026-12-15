# Phases 2–5: architecture, research notes, blueprint and design system

## Phase 2: technical architecture decision

**Keep:** GitHub Pages, static HTML, no runtime framework, no npm dependencies at runtime.

**Replace:** the fragile `_source/build.py` (which slices an old one-page file) with a clean, standard-library-only Python generator in `src/`.

Why a static generator, not a JS framework (React/Next/Astro):
- GitHub Pages serves static files from `main` root today; no new deployment pipeline or GitHub Actions needed.
- All content is rendered into the HTML at build time, so search engines and AI crawlers read every word (fixes audit item 7).
- ~140 pages in 3 languages come from one set of templates and content files, so a change is made once.
- Zero dependencies to install for you: only Python 3.

Layout:
```
src/config.py          site settings + business details (placeholders until you confirm)
src/i18n.py            interface words in EN / DE / UR
src/content/en.py      all English copy (source language)
src/content/de.py      German localisation
src/content/ur.py      Urdu localisation
src/templates.py       page layouts and sections
src/build.py           renders every page, sitemap.xml, robots.txt, 404, redirects
assets/css/main.css    design system + components
assets/js/main.js      menu, language suggestion, form, small interactions
assets/fonts/          self-hosted Inter, Sora, Noto Nastaliq Urdu (OFL)
assets/img/            share image, logo
```
Run `python3 src/build.py` from the repo root. Output is written to the repo root, which GitHub Pages serves.

### URLs
- English `/`, German `/de/`, Urdu `/ur/`. Same English slugs in all languages so pages map one-to-one for hreflang (e.g. `/de/services/website-development/`).
- Folder URLs (`/services/ai-agents/`) instead of `.html`.
- Old URLs (`about.html`, `services.html`, `work.html`, `contact.html`, legal pages) become redirect pages with a canonical to the new address, so existing links keep working.
- All internal links are relative, so the site works on github.io/MarkhorIt today and on a custom domain later by changing `BASE_URL` in `src/config.py`.

### Integrations (waiting on your approval)
- **Form:** posts to a form service endpoint set in `config.py` (Formspree / Web3Forms / GoHighLevel webhook). Until one is set, submit opens the visitor's email app with all answers filled in, addressed to the enquiry email. Never a fake "thanks".
- **WhatsApp:** `wa.me` link from the number in `config.py`.
- **Booking:** if `BOOKING_URL` is set, "Book a Strategy Call" opens it; otherwise it goes to the contact form with "Strategy call" preselected.
- No API keys in frontend code.

## Phase 3: research notes (design direction)
Patterns that read as premium in current agency sites: one dominant claim per screen, proof placed near the CTA, service hubs with deep child pages, restrained motion, and real artefacts (process, deliverables) instead of stock photos. What reads as cheap: neon glows, stock handshakes, counters with unverifiable numbers, carousels of fake logos. The direction below follows that.

## Phase 4: blueprint

Navigation: Home · About · Services (mega menu: Build / Automate / Grow) · Our Work · Industries · Insights · Contact · [Book a Strategy Call] · language selector.

Homepage sequence (dark/light rhythm): 1 Hero (dark) · 2 Brand intro (light) · 3 Challenges (light) · 4 Core solutions Build/Automate/Grow (dark) · 5 Featured services (light) · 6 Why Markhor IT (light) · 7 Industries (dark) · 8 Process (light) · 9 Featured projects, demonstration-labelled (light) · 10 Technology & tools (dark) · 11 Testimonials: honest placeholder until real ones exist (light) · 12 FAQs (light) · 13 Conversion CTA (dark) · 14 Footer (dark).

Service pages (22): every page has headline, explanation, problems, solution, benefits, deliverables, process, ideal customers, FAQs, related links, CTA.
- Build: website-development, ecommerce-development, custom-software-development, web-app-development, mobile-app-development, business-tools
- Automate: gohighlevel-crm-automation, crm-setup-management, ai-automation, ai-agents, sales-funnels, lead-generation-systems, workflow-automation (incl. business process automation)
- Grow: meta-ads (Facebook, Instagram, Meta Ads management), google-ads, tiktok-ads, long-term-growth-partnership, seo (incl. on-page and off-page), local-seo, technical-seo, content-marketing, aeo-geo
Plus hubs: /services/, /services/build/, /services/automate/, /services/grow/.

Other pages: about, work (demonstration projects clearly labelled + case-study template), industries, insights (categories), contact, privacy, terms, cookies, impressum (placeholder), 404.

## Phase 5: design system
Brand colours from the brief, with text-safe shades added after the contrast test:

| Token | Value | Use |
|---|---|---|
| ink-950 | #080E1C | Primary dark, dark sections, text on light |
| ink-900 | #111D35 | Secondary dark, cards on dark |
| cyan-400 | #24C8FF | Accent and primary button on dark (9.9:1 with ink text) |
| cyan-700 | #0A6F99 | Cyan for text on light (5.2:1) |
| violet-500 | #8057FF | Accent, gradients, decoration |
| violet-600 | #6B3EF2 | Violet for text and buttons on light (5.5:1; white text 5.8:1) |
| cloud-50 | #F5F7FF | Light sections |
| gray-500 | #5A6480 | Body text on light (5.5:1) |
| gray-300 | #A9B3CB | Body text on dark (8.0:1) |

Rules: cyan never carries text on light backgrounds; violet-500 never carries small text on light. Type: Sora (headings), Inter (body), Noto Nastaliq Urdu (Urdu), all self-hosted. Spacing scale 4–128 px, radius 10/16/24, three shadow levels, breakpoints 640 / 960 / 1200 px. Motion: 150–400 ms, transform/opacity only, all off under `prefers-reduced-motion`.
