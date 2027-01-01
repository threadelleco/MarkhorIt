"""Site settings and business details.

Everything marked PLACEHOLDER must be replaced with real information before
the site is published. `python3 src/build.py --check` lists what is left.
"""

# Public address of the site, no trailing slash. Change this when you move to
# your own domain (for example "https://markhorit.com").
BASE_URL = "https://markhotit.com"

# Where the site is hosted: "cloudflare" (Cloudflare Pages, uses a _redirects
# file for old addresses) or "github" (GitHub Pages, uses small redirect pages).
HOST = "cloudflare"

BRAND = "Markhor IT"
BRAND_SHORT = "MIT"

# ---- Business details -------------------------------------------------------
# Leave a value as None to hide it on the site. Strings that start with
# "PLACEHOLDER" are shown with a visible "to be confirmed" label.
EMAIL = "andrewjhon831@gmail.com"              # shown on the site; the form sends enquiries here
PHONE = None                                   # e.g. "+92 300 0000000" (shown and used for tel: links)
WHATSAPP = None                                # digits only with country code, e.g. "923000000000"
LOCATION = "First Floor, ARK Business Center, Block C Faisal Town, Islamabad, 44000, Pakistan"  # shown on contact page and footer
CONTACT_PERSON = "Andrew Jhon"
LEGAL_NAME = "Andrew Jhon"                     # person or registered company behind the brand
LEGAL_ADDRESS = "First Floor, ARK Business Center, Block C Faisal Town, Islamabad, 44000, Pakistan"
ADDRESS_PARTS = {"streetAddress": "First Floor, ARK Business Center, Block C Faisal Town", "addressLocality": "Islamabad", "postalCode": "44000", "addressCountry": "PK"}
LEGAL_COUNTRY = "Pakistan"

# ---- Integrations (need your approval before they are switched on) ----------
# Form service endpoint that accepts a POST with JSON (Formspree, Web3Forms,
# a GoHighLevel inbound webhook, ...). None = the form opens the visitor's
# email app with every answer filled in, addressed to EMAIL.
FORM_ENDPOINT = None
FORM_PROVIDER = None                           # name shown in the privacy policy, e.g. "Formspree, Inc. (USA)"
# Public scheduling link (Calendly, Cal.com, GoHighLevel calendar). None = the
# "Book a Strategy Call" button opens the contact form with "Strategy call" selected.
BOOKING_URL = None

# Social profiles that really exist, e.g. {"LinkedIn": "https://..."}
SOCIAL = {}

LANGS = ["en", "de", "ur"]
DEFAULT_LANG = "en"


def is_placeholder(v):
    return isinstance(v, str) and v.startswith("PLACEHOLDER")
