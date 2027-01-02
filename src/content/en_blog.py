"""Blog and Careers pages (English). Starter posts written by Markhor IT for owner review."""

BLOG = {
    "title": "Blog: Websites, Automation & Growth | Markhor IT",
    "desc": "Practical notes from Markhor IT on websites, business automation, SEO and digital marketing for small and growing businesses.",
    "kicker": "Blog",
    "h1": "Practical ideas for growing your business online",
    "sub": "Short, plain-English guides on websites, automation, SEO and marketing. No jargon, no hype.",
    "read": "Read article",
    "min": "min read",
    "by": "Markhor IT team",
    "back": "All articles",
    "cta_h2": "Want help putting this into practice?",
    "cta_p": "Book a free strategy call. We'll look at where you are today and suggest the first steps that matter most.",
}

POSTS = [
    {
        "slug": "website-losing-enquiries",
        "date": "2027-01-02", "date_label": "2 January 2027", "mins": 4, "ic": "app",
        "title": "5 signs your website is losing you enquiries",
        "desc": "Slow pages, hidden contact details and weak calls to action quietly cost businesses leads. Here are five signs to check and how to fix them.",
        "intro": "Most websites don't fail loudly. They just quietly send visitors away. These five signs are the ones we check first.",
        "sections": [
            ("1. It's slow on a phone", ["Most visitors arrive on a mobile phone, often on a weak connection. If your pages take more than a few seconds to show, many people leave before they see anything.",
                                         "Fix: compress images, remove unused plugins and scripts, and test your key pages with a free speed tool."]),
            ("2. Visitors can't tell what you do in five seconds", ["Your headline should say who you help and what you deliver. A vague slogan makes visitors work to understand you, and most won't."]),
            ("3. Contacting you takes too many steps", ["Phone number, email and a short enquiry form should be easy to find on every page. On mobile, the phone number should be one tap."]),
            ("4. There's no clear next step", ["Every page needs one obvious action, such as \"Get a quote\" or \"Book a call\". Several competing buttons, or none at all, lead to no action."]),
            ("5. It doesn't show up on Google for what you do", ["If people search for your service in your area and don't find you, the site can't help you. Page titles, descriptions and a Google Business Profile are the first things to get right."]),
        ],
        "outro": "If two or more of these sound familiar, a few focused fixes can make a real difference. Start with speed and a clear call to action.",
    },
    {
        "slug": "what-to-automate-first",
        "date": "2027-01-02", "date_label": "2 January 2027", "mins": 4, "ic": "flow",
        "title": "What to automate first in a small business",
        "desc": "A simple way to choose your first automation: start with repeated, rule-based tasks like lead follow-up, booking reminders and invoices.",
        "intro": "Automation sounds big, but the best first step is usually small: one repeated task that takes time every week and follows the same rules.",
        "sections": [
            ("Start with the tasks you repeat every day", ["Write down the tasks your team does again and again. Good candidates are predictable: the same trigger, the same steps, the same result."]),
            ("Three common first wins", ["These save time quickly for most small businesses:",
                                          ["Instant replies to new enquiries, so no lead waits hours for an answer",
                                           "Booking confirmations and reminders by email, SMS or WhatsApp",
                                           "Invoices and payment reminders sent on a schedule"]]),
            ("Put every lead in one place", ["Before automating, make sure enquiries from your website, phone, WhatsApp and social media land in one list or CRM. Automation works best when the data is in one place."]),
            ("Keep a person in the loop", ["Automate the routine, not the relationship. Let software send the reminder, and let your team handle questions and decisions."]),
        ],
        "outro": "Pick one task, automate it well, measure the time saved, then move to the next. Small steps add up quickly.",
    },
    {
        "slug": "local-seo-basics",
        "date": "2027-01-02", "date_label": "2 January 2027", "mins": 5, "ic": "search",
        "title": "Local SEO basics: how to get found on Google Maps",
        "desc": "A practical checklist for local SEO: Google Business Profile, consistent contact details, service pages and genuine customer reviews.",
        "intro": "When someone searches for a service near them, Google shows a map with a few local businesses. These basics help you appear there.",
        "sections": [
            ("Claim and complete your Google Business Profile", ["Add your business name, category, service area, opening hours, phone number, website and real photos. A complete profile is easier for Google to trust."]),
            ("Keep your details the same everywhere", ["Your business name, address and phone number should match on your website, Google profile, social pages and directories. Small differences cause confusion."]),
            ("Give each main service its own page", ["A page for each service, and for the main areas you serve, helps Google match you to specific searches. Write for people first, with clear headings and useful detail."]),
            ("Ask happy customers for honest reviews", ["Genuine reviews help people decide and help your ranking. Ask after a job is done, make it easy with a direct link, and reply to every review, good or bad. Never buy or fake reviews."]),
        ],
        "outro": "Local SEO takes steady work rather than tricks. Get these basics right and keep your profile active with new photos and posts.",
    },
]

CAREERS = {
    "title": "Careers at Markhor IT | Work With Us",
    "desc": "Interested in working with Markhor IT? Send your CV and portfolio. We work with developers, designers, automation specialists and marketers.",
    "kicker": "Careers",
    "h1": "Work with Markhor IT",
    "sub": "We build websites, automation and marketing systems for businesses around the world. If you enjoy solving real business problems, we'd like to hear from you.",
    "areas_h2": "Skills we work with",
    "areas": [
        {"ic": "code", "t": "Web development", "d": "Fast, accessible websites, web apps and e-commerce."},
        {"ic": "pen", "t": "UI/UX design", "d": "Clear layouts, brand visuals and user-friendly flows."},
        {"ic": "flow", "t": "Automation & CRM", "d": "CRM set-up, workflows, integrations and AI agents."},
        {"ic": "mega", "t": "Marketing & SEO", "d": "Paid ads, SEO and content that brings in customers."},
    ],
    "open_h2": "Open positions",
    "open_p": "We have no open positions listed right now. You're still welcome to send your CV. If a role fits your skills, we'll get in touch.",
    "look_h2": "What we look for",
    "look": ["Work you can show: a portfolio, live projects or code samples", "Clear, reliable communication", "Care for quality and deadlines", "Willingness to learn new tools"],
    "apply_h2": "How to apply",
    "apply_p": "Email your CV, a short note about yourself and links to your work. Put the role or skill in the subject line.",
    "apply_btn": "Email your CV",
    "mail_subject": "Careers: ",
}
