# Legal pages for Markhor IT. Run through build.py (uses page(), phero(), D).
# Have a qualified lawyer review these before the site goes live.
import re as _re
EFFECTIVE='December 7, 2026'
CO='Markhor IT'
EMAIL='hello@markhorit.com'
ADDR='123 Madison Ave, Suite 400, New York, NY 10016, USA'
PHONE='+1 (212) 555-0147'

def slug(t): return _re.sub(r'[^a-z0-9]+','-',t.lower()).strip('-')

def legal(fn,title,crumb,intro,sections,desc):
    toc=''.join(f'<a href="#{slug(h)}">{h}</a>' for h,_ in sections)
    body=''.join(f'<h2 id="{slug(h)}">{h}</h2>{b}' for h,b in sections)
    others=[('privacy.html','Privacy Policy'),('terms.html','Terms of Service'),('cookies.html','Cookie Policy')]
    rel=' · '.join(f'<a href="{h}">{t}</a>' for h,t in others if h!=fn)
    html=phero(crumb,title,intro).replace('</p></div></section>',f'</p><div class="meta"><span>Effective {EFFECTIVE}</span><span>Last updated {EFFECTIVE}</span></div></div></section>',1)
    html+=f'''<section class="band"><div class="wrap doc">
  <nav class="toc" aria-label="On this page">{toc}</nav>
  <article class="prose">{body}
    <div class="box"><p><strong>Questions?</strong> Email <a href="mailto:{EMAIL}">{EMAIL}</a>, call {PHONE}, or write to {CO}, {ADDR}.</p></div>
    <p class="fine" style="margin-top:22px">Related: {rel}</p>
  </article>
</div></section>'''
    page(fn,f'{title} — {CO}',desc,html)

ul=lambda *xs:'<ul>'+''.join(f'<li>{x}</li>' for x in xs)+'</ul>'
P=lambda *xs:''.join(f'<p>{x}</p>' for x in xs)

legal('privacy.html','Privacy Policy','Privacy Policy',
 f'How {CO} collects, uses and protects your personal information when you visit our website or work with us.',[
 ('Who we are',P(f'{CO} ("we", "us", "our") is a digital agency providing software development, business automation, AI agents, digital marketing, social media marketing and search optimisation services. This policy explains how we handle personal information collected through our website and in the course of providing our services.',
   f'For any privacy question, contact us at <a href="mailto:{EMAIL}">{EMAIL}</a>.')),
 ('Information we collect',P('<strong>Information you give us.</strong> When you fill in our contact form, book a consultation, email us or become a client, we may collect:')+ul('Your name, email address, phone number and company name','Your website, budget range and the services you are interested in','The content of your messages and any files you send us','Billing details needed to invoice you, if you become a client')+
   P('<strong>Information collected automatically.</strong> When you visit our website we may collect technical information such as your IP address, browser type, device, pages viewed, referring website and approximate location, using cookies and similar technologies. See our <a href="cookies.html">Cookie Policy</a>.')),
 ('How we use your information',ul('To reply to your enquiry and schedule consultations','To prepare proposals, deliver our services and manage our client relationship','To send invoices and handle payments','To improve our website, services and marketing','To send you updates or marketing emails, only where you have agreed or where the law allows; you can unsubscribe at any time','To meet legal, tax and accounting obligations and to protect our rights')),
 ('Legal bases for processing',P('Where data protection laws such as the GDPR or UK GDPR apply, we rely on: your consent; the need to perform a contract with you or take steps before entering one; our legitimate interests in running and growing our business, balanced against your rights; and compliance with legal obligations.')),
 ('How we share information',P('We do not sell your personal information. We share it only with:')+ul('Service providers who help us run our business, such as hosting, email, CRM, analytics, scheduling and payment providers, under contracts that require them to protect it','Professional advisers such as accountants and lawyers','Authorities, when required by law or to protect our rights, safety or property','A buyer or successor, if our business is involved in a merger or sale')),
 ('Client data we process for you',P('When we build software, automations or AI agents for you, we may process your customers\' data on your behalf. In that case you are the data controller and we act as your processor, following your instructions and the terms of our service agreement or data processing agreement.')),
 ('AI tools and automation',P('Some of our services use third-party AI models and automation platforms. We only send data to these tools when needed to deliver the service, we choose providers with appropriate security commitments, and we do not use your confidential data to train public AI models.')),
 ('Data retention',P('We keep personal information only as long as needed for the purposes above. Enquiries that do not lead to a project are normally deleted within 24 months. Client and billing records are kept for as long as required by tax and accounting law.')),
 ('Security',P('We use reasonable technical and organisational measures to protect your information, including encryption in transit, access controls and trusted providers. No method of transmission or storage is completely secure, so we cannot guarantee absolute security.')),
 ('Your privacy rights',P('Depending on where you live, you may have the right to:')+ul('Access the personal information we hold about you','Correct inaccurate information','Ask us to delete your information','Object to or restrict certain processing','Receive your information in a portable format','Withdraw consent at any time','Opt out of marketing emails')+
   P(f'To use any of these rights, email <a href="mailto:{EMAIL}">{EMAIL}</a>. We will respond within the time required by law and will not treat you differently for exercising your rights.')),
 ('California residents',P('If you live in California, the CCPA as amended by the CPRA gives you the rights to know, delete, correct and limit the use of your personal information, and to opt out of its sale or sharing. We do not sell personal information and do not share it for cross-context behavioural advertising without your consent. You may use an authorised agent to make a request on your behalf.')),
 ('International transfers',P('We work with clients and service providers in several countries, so your information may be transferred to and processed in countries other than your own, including the United States. Where required, we use appropriate safeguards such as standard contractual clauses.')),
 ('Children\'s privacy',P('Our website and services are intended for businesses and are not directed at children under 16. We do not knowingly collect personal information from children.')),
 ('Third-party links',P('Our website may link to other websites. We are not responsible for their content or privacy practices, so please read their policies.')),
 ('Changes to this policy',P('We may update this policy from time to time. The "Last updated" date at the top shows when it last changed. Significant changes will be highlighted on our website.')),
 ],f'Privacy Policy for {CO}: what personal information we collect, how we use it, and your privacy rights.')

legal('terms.html','Terms of Service','Terms of Service',
 f'The terms that apply when you use the {CO} website or engage us for services.',[
 ('Agreement to these terms',P(f'By using this website or engaging {CO} for services, you agree to these Terms of Service. If you do not agree, please do not use the website. Where we sign a separate proposal, statement of work or service agreement with you, that document takes priority over these terms if they conflict.')),
 ('Our services',P('We provide full-stack development, software engineering, business automation, AI agents and workflows, digital marketing, social media marketing, SEO, AEO, GEO and related online services. The scope, deliverables, timeline and fees for each project are set out in a written proposal or statement of work.')),
 ('Quotes and payment',ul('Quotes are valid for 30 days unless stated otherwise.','Projects usually require a deposit before work begins, with the balance due on the milestones in your proposal.','Monthly retainers are billed in advance.','Invoices are due within 14 days unless agreed otherwise. We may pause work on overdue accounts.','Third-party costs such as ad spend, software licences, hosting and API usage are paid by you unless your proposal says otherwise.')),
 ('Your responsibilities',P('You agree to provide accurate information, timely feedback, content and access needed for the project, and to make sure that any materials you give us do not infringe anyone else\'s rights. Delays in providing these may change the timeline.')),
 ('Changes and revisions',P('Each proposal includes a set number of revision rounds. Work outside the agreed scope is treated as a change request and quoted separately before we start it.')),
 ('Intellectual property',P('When you have paid in full, you own the final deliverables we create specifically for you, including code, designs and content. We keep ownership of our pre-existing tools, libraries, templates and know-how, and grant you a licence to use them as part of your deliverables. Open-source and third-party components remain subject to their own licences.',
   'Unless you ask us not to, we may show non-confidential work in our portfolio and marketing.')),
 ('Results and performance',P('We work hard to deliver great results, but marketing, SEO, AEO, GEO and AI performance depend on factors outside our control, such as search engine and platform algorithms, competition and market conditions. We do not guarantee specific rankings, traffic, leads, sales or AI citations. Any figures shared in case studies or proposals are examples or estimates, not promises.')),
 ('AI-generated output',P('Some deliverables may use AI-assisted tools. We review this output, but you are responsible for checking that content, decisions and automated actions suit your business and comply with the laws that apply to you.')),
 ('Confidentiality',P('Both parties agree to keep each other\'s confidential information private and use it only for the project. This does not apply to information that is public, already known, or required to be disclosed by law.')),
 ('Warranties and liability',P('We will perform our services with reasonable skill and care. Except as stated in a signed agreement, the website and services are provided "as is". To the maximum extent permitted by law, we are not liable for indirect, incidental or consequential losses, including lost profits or data, and our total liability for any claim is limited to the fees you paid us for the services in question during the 3 months before the claim.')),
 ('Termination',P('Either party may end an engagement with 30 days\' written notice, unless the proposal says otherwise. You will pay for work completed up to the end date. Sections on payment, intellectual property, confidentiality and liability continue after termination.')),
 ('Website use',P('You may not misuse this website, try to gain unauthorised access, copy its content for commercial use without permission, or use it for anything unlawful. Content on this site is provided for general information.')),
 ('Governing law',P('These terms are governed by the laws of the State of New York, USA, without regard to conflict-of-law rules. Any dispute will be handled in the state or federal courts located in New York County, unless a signed agreement says otherwise.')),
 ('Changes to these terms',P('We may update these terms from time to time. The version on this page, with its "Last updated" date, is the one that applies.')),
 ],f'Terms of Service for {CO}: project terms, payments, intellectual property and website use.')

legal('cookies.html','Cookie Policy','Cookie Policy',
 f'How {CO} uses cookies and similar technologies on this website, and how you can control them.',[
 ('What cookies are',P('Cookies are small text files stored on your device when you visit a website. Similar technologies include local storage, pixels and tags. They help websites work, remember your preferences and understand how visitors use them.')),
 ('Cookies we use',P('<strong>Strictly necessary.</strong> Needed for the website to work, such as remembering an unsent contact form draft in your browser or keeping the site secure. These cannot be switched off.')+
   P('<strong>Analytics.</strong> Help us understand which pages are visited and how people find us, so we can improve the site. We use these only with your consent where the law requires it.')+
   P('<strong>Marketing.</strong> Set by advertising partners such as Google, Meta, LinkedIn or TikTok to measure campaigns and show relevant ads. We use these only with your consent where the law requires it.')),
 ('Third-party cookies',P('Some cookies are set by third parties whose services we use, such as analytics, scheduling, embedded content and advertising platforms. These providers have their own privacy and cookie policies.')),
 ('How to control cookies',P('You can accept or refuse non-essential cookies through our cookie banner where shown, and change your choice at any time. You can also block or delete cookies in your browser settings. Blocking some cookies may affect how the website works.')+
   ul('Chrome: Settings, then Privacy and security, then Cookies','Safari: Settings, then Privacy','Firefox: Settings, then Privacy and Security','Edge: Settings, then Cookies and site permissions')),
 ('Do Not Track and Global Privacy Control',P('Where required by law, we treat a Global Privacy Control signal from your browser as a request to opt out of the sale or sharing of your personal information.')),
 ('Changes to this policy',P(f'We may update this Cookie Policy when we change the tools we use. Please also read our <a href="privacy.html">Privacy Policy</a>.')),
 ],f'Cookie Policy for {CO}: which cookies we use and how to manage them.')
