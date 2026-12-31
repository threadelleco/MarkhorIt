"""Australia landing page (English only, Australian spelling).

Values in TO_CONFIRM are shown on the page as visible "to be confirmed"
markers until the owner supplies them. Do not invent them.
"""

# Owner still has to supply these (31 Dec 2026). None = shown as a marker.
PRICES_AUD = {"starter": None, "pro": None, "growth": None}
FOUNDING_DISCOUNT = None      # e.g. "30% off"
GUARANTEE = None              # "approval" (50% after design approval) or "revisions" (free revisions)

AUSTRALIA = {
    "title": "Websites for Australian Tradies | Markhor IT",
    "desc": "Websites, Google profiles and quote forms for Australian tradies. Australian-quality work at a lower cost, quoted in AUD, on Australian time.",
    "crumb": "Australia",
    "kicker": "For Australian tradies",
    "h1": "Websites for Australian tradies",
    "tagline": "Australian quality, lower cost, overnight delivery.",
    "sub": "Websites, Google Business Profiles and quote forms that help plumbers, sparkies, builders and landscapers get more calls and enquiries.",
    "cta_audit": "Get a free website audit",
    "cta_call": "Book a call on Australian time",
    "why_kicker": "Why tradies work with us",
    "why_h2": "Built for how you actually run your business",
    "why": [
        {"ic": "clock", "t": "Australian time", "d": "Calls are booked in your time zone (AEST/AEDT), and messages are answered during your business day."},
        {"ic": "rocket", "t": "Overnight delivery", "d": "Our team is 5 to 6 hours behind the east coast, so changes you send in the afternoon are often ready by the next morning."},
        {"ic": "shield", "t": "Quotes and invoices in AUD", "d": "Clear, written quotes and invoices in Australian dollars, with no surprise extras."},
        {"ic": "users", "t": "You own everything", "d": "Your domain, website, Google profile and accounts stay in your name."},
    ],
    "audit_kicker": "Free website audit",
    "audit_h2": "Find out what's costing you calls",
    "audit_p": "Send us your website, or your Google Business Profile if you don't have a site yet. We'll check speed, mobile layout, Google visibility and how easy it is to call or request a quote, then send you a short, plain-English report with the fixes that matter most. Free, with no obligation.",
    "audit_items": ["Speed and mobile check", "Google search and Maps visibility", "Calls, quote forms and booking", "Top fixes, in order of impact"],
    "plans_kicker": "Packages in AUD",
    "plans_h2": "Simple packages, priced in Australian dollars",
    "plans_note": "Final quote in writing before any work starts.",
    "price_label": "AUD price to be confirmed",
    "plans": [
        {"key": "starter", "name": "Starter site", "for": "For sole traders getting online properly",
         "items": ["Up to 5 pages, mobile-first", "Click-to-call and quote form", "Google Business Profile set-up", "Basic local SEO"]},
        {"key": "pro", "name": "Tradie Pro", "for": "For busy teams that want steady enquiries",
         "items": ["Up to 12 pages, one per service and area", "Quote requests sent to your phone and email", "Reviews and photo gallery sections", "Local SEO for your service areas"]},
        {"key": "growth", "name": "Growth", "for": "For businesses ready to scale",
         "items": ["Everything in Tradie Pro", "Google Ads or Meta Ads set-up", "Lead follow-up automation", "Monthly report in plain English"]},
    ],
    "guarantee_kicker": "Our guarantee",
    "guarantee_h2": "You only pay in full when you're happy",
    "guarantee_label": "Guarantee to be confirmed",
    "guarantee": {
        "approval": "Pay 50% to start and the remaining 50% only after you approve the design.",
        "revisions": "Free revisions until you're happy with the design.",
    },
    "founding_kicker": "Founding client offer",
    "founding_h2": "Special pricing for our first two Australian clients",
    "founding_p": "We're building our reputation in Australia, so our first two Australian clients get a reduced price in return for an honest Google review once the site is live.",
    "founding_label": "Discount to be confirmed",
    "ba_kicker": "Concept work",
    "ba_h2": "Before and after: a plumber's website",
    "ba_before": "Before",
    "ba_after": "After",
    "ba_alt_before": "Concept: a dated plumber website with small text, no clear call button and a cluttered layout",
    "ba_alt_after": "Concept: a modern plumber website with a clear headline, call button and quick quote form on mobile",
    "ba_note": "Concept work created to show our approach. Not a client project; the business name is invented.",
    "faq_h2": "Questions from tradies",
    "faq": [
        ("Do you have an office in Australia?", "No. Our team is based in Islamabad, Pakistan, and works remotely with Australian businesses. Calls are booked on Australian time."),
        ("How do quotes and payments work?", "You get a written quote in AUD before any work starts. Invoices are also in AUD."),
        ("How fast can my site be ready?", "It depends on the package and how quickly content and photos come through. You'll get a clear timeline with your quote."),
        ("Will I own the website?", "Yes. The domain, website, Google profile and accounts stay in your name."),
    ],
    "cta_h2": "Want more calls from your website?",
    "cta_p": "Start with a free website audit. You'll get a short report with the fixes that matter most, whether or not you work with us.",
    "nav": "Australia",
}
