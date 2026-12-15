"""Site settings and business details.

Everything marked PLACEHOLDER must be replaced with real information before
the site is published. `python3 src/build.py --check` lists what is left.
"""

# Public address of the site, no trailing slash. Change this when you move to
# your own domain (for example "https://markhorit.com").
BASE_URL = "https://threadelleco.github.io/MarkhorIt"

BRAND = "Markhor IT"

# ---- Business details -------------------------------------------------------
# Leave a value as None to hide it on the site. Strings that start with
# "PLACEHOLDER" are shown with a visible "to be confirmed" label.
EMAIL = "PLACEHOLDER: enquiry email"          # e.g. "hello@markhorit.com"
PHONE = None                                   # e.g. "+92 300 0000000" (shown and used for tel: links)
WHATSAPP = None                                # digits only with country code, e.g. "923000000000"
LOCATION = "PLACEHOLDER: country / city"     # e.g. "Lahore, Pakistan · working worldwide"
LEGAL_NAME = "PLACEHOLDER: legal business name"
LEGAL_ADDRESS = "PLACEHOLDER: registered business address"
LEGAL_COUNTRY = "PLACEHOLDER: country whose law applies"

# ---- Integrations (need your approval before they are switched on) ----------
# Form service endpoint that accepts a POST with JSON (Formspree, Web3Forms,
# a GoHighLevel inbound webhook, ...). None = the form opens the visitor's
# email app with every answer filled in, addressed to EMAIL.
FORM_ENDPOINT = None
# Public scheduling link (Calendly, Cal.com, GoHighLevel calendar). None = the
# "Book a Strategy Call" button opens the contact form with "Strategy call" selected.
BOOKING_URL = None

# Social profiles that really exist, e.g. {"LinkedIn": "https://..."}
SOCIAL = {}

LANGS = ["en", "de", "ur"]
DEFAULT_LANG = "en"


def is_placeholder(v):
    return isinstance(v, str) and v.startswith("PLACEHOLDER")
