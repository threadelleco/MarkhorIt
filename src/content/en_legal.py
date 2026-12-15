"""English legal pages.

These are a careful starting point written for how this website actually works
(static site on GitHub Pages, self-hosted fonts, no analytics, no tracking
cookies). They are not legal advice. Have them reviewed by a qualified lawyer
for the countries you work in before launch, and update them whenever you add
analytics, a form service, a booking tool or chat.

Placeholders in {braces} are filled from src/config.py at build time.
Each section is (heading, [blocks]); a block is a paragraph string or
("ul", [items]).
"""

UPDATED = "15 December 2026"

DRAFT_NOTE = ("Some business details on this page are still being confirmed. "
              "This page will be completed before the website is officially launched.")

FORM_ROUTE = {
    "endpoint": "When you send the project form, your answers are transmitted securely to our form service, {provider}, which forwards them to our inbox. The provider processes the data only on our behalf.",
    "mailto": "When you send the project form, nothing is uploaded by this website. Your own email app opens with your answers filled in, and the message only reaches us if you press send. It is then handled by our email provider.",
}

PAGES = {
    "privacy": {
        "title": "Privacy Policy | Markhor IT Solution",
        "desc": "How Markhor IT Solution handles personal information on this website and when you contact us.",
        "h1": "Privacy Policy",
        "intro": "This policy explains what personal information we collect through this website, why, and the choices you have.",
        "sections": [
            ("Who is responsible", [
                "{legal_name}, trading as {brand}, {address}, is responsible for personal information collected through this website.",
                "Contact for privacy questions: {email}.",
            ]),
            ("What we collect", [
                "We only collect what you choose to send us and what is technically needed to deliver the website.",
                ("ul", [
                    "Enquiry details: when you use the project form, we receive your name, email address and the answers you give (for example service, country, business type, budget range, project description and how you prefer to be contacted). Phone or WhatsApp number and company are optional.",
                    "Emails and messages you send us directly.",
                    "Server logs: our hosting provider records technical data such as IP address, date and time, page requested and browser type, to deliver the site and keep it secure.",
                ]),
                "We do not use analytics, advertising pixels or tracking cookies on this website.",
            ]),
            ("How we use it and on what legal basis", [
                ("ul", [
                    "To reply to your enquiry and prepare a proposal: steps you request before a contract, or our legitimate interest in answering business enquiries (GDPR Art. 6(1)(b) and (f)).",
                    "To deliver and secure the website: our legitimate interest in a working, secure website (GDPR Art. 6(1)(f)).",
                    "To meet legal obligations such as keeping business records (GDPR Art. 6(1)(c)).",
                ]),
                "We never sell your personal information and we do not use it for automated decisions about you.",
            ]),
            ("Hosting", [
                "This website is hosted on GitHub Pages, a service of GitHub, Inc., USA. GitHub processes server log data, including IP addresses, to deliver the site. GitHub participates in the EU-U.S. Data Privacy Framework. More information: GitHub's Privacy Statement.",
            ]),
            ("How enquiries reach us", [
                "{form_route}",
            ]),
            ("Fonts", [
                "All fonts are stored on our own website. Your browser does not contact Google Fonts or any other font service.",
            ]),
            ("WhatsApp and booking links", [
                "If you choose to contact us on WhatsApp or book a call through a scheduling link, you leave this website and the provider's own privacy policy applies to that service.",
            ]),
            ("Storage in your browser", [
                "If you choose a language with the language switcher, your browser remembers that choice locally (localStorage) so the site does not ask again. This stays on your device, is not sent to us and is not used for tracking. You can delete it at any time in your browser settings.",
            ]),
            ("How long we keep data", [
                "Enquiries that do not lead to a project are deleted within 24 months. Client records are kept for as long as the law requires. Server logs are kept by the hosting provider for a short period for security.",
            ]),
            ("Your rights", [
                "Depending on where you live, you can ask to access, correct, delete or export your personal information, object to or restrict how we use it, and withdraw consent at any time. Email {email}. You can also complain to your local data protection authority.",
            ]),
            ("Changes", [
                "We will update this page when the way we handle data changes, for example if we add analytics or a booking tool. The date at the top shows the latest version.",
            ]),
        ],
    },
    "terms": {
        "title": "Terms of Use | Markhor IT Solution",
        "desc": "The terms that apply when you use the Markhor IT Solution website, including information, liability and governing law.",
        "h1": "Terms of Use",
        "intro": "These terms apply to your use of this website. Projects are governed by a separate written proposal or agreement.",
        "sections": [
            ("About these terms", [
                "This website is operated by {legal_name}, trading as {brand}. By using it, you agree to these terms.",
            ]),
            ("Information on this website", [
                "We write the content on this site carefully, but it is general information and not professional advice for your specific situation. Descriptions of services do not form an offer. Scope, timeline and price for any project are set out in a written proposal that you approve.",
                "Projects marked as demonstration projects are concepts that show our approach. They are not client work and make no claims about results.",
            ]),
            ("No guaranteed results", [
                "We do not promise specific rankings, traffic, leads or revenue. Search engines, ad platforms and markets are outside our control. We commit to the work and reporting agreed in your proposal.",
            ]),
            ("Intellectual property", [
                "Text, design, graphics and code on this website belong to {brand} or are used with permission. Product and platform names are trademarks of their owners.",
            ]),
            ("Links to other websites", [
                "We link to other websites for convenience. We are not responsible for their content or practices.",
            ]),
            ("Liability", [
                "To the extent the law allows, we are not liable for loss arising from use of this website. Nothing in these terms limits liability that cannot be limited by law.",
            ]),
            ("Governing law", [
                "These terms are governed by the laws of {country}, unless the law of your country of residence gives you rights that cannot be waived.",
            ]),
            ("Contact", ["Questions about these terms: {email}."]),
        ],
    },
    "cookies": {
        "title": "Cookie Policy | Markhor IT Solution",
        "desc": "This website uses no tracking cookies. Here is what is stored in your browser and why.",
        "h1": "Cookie Policy",
        "intro": "Short version: this website does not use cookies for tracking, analytics or advertising.",
        "sections": [
            ("What we use", [
                ("ul", [
                    "No cookies are set by this website.",
                    "Language choice: if you pick a language, your browser stores that choice in localStorage under the key mk-lang. It is used only to show the site in your language and is never sent to us.",
                ]),
            ]),
            ("Third-party services", [
                "Our hosting provider may use technically necessary mechanisms to deliver the site securely. If we add analytics, chat or a booking tool in the future, we will update this page first and ask for your consent where the law requires it.",
            ]),
            ("How to remove stored data", [
                "You can clear site data at any time in your browser settings. The site works normally without it.",
            ]),
        ],
    },
    "legal-notice": {
        "title": "Legal Notice | Markhor IT Solution",
        "desc": "Legal notice and provider identification for the Markhor IT Solution website.",
        "h1": "Legal Notice",
        "intro": "Provider information for this website.",
        "sections": [
            ("Website provider", [
                "{legal_name}",
                "{address}",
            ]),
            ("Contact", ["Email: {email}", "{phone_line}"]),
            ("Responsible for content", ["{legal_name}, address as above."]),
            ("Liability for content and links", [
                "We keep the content of this site accurate and up to date, but cannot guarantee it is complete at all times. We are not responsible for the content of external websites we link to; the operators of those sites are responsible for them.",
            ]),
        ],
    },
}
