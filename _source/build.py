import re, os
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+os.sep
old=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'old-index.html'),encoding='utf-8').read()
MARK='<svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="16" fill="url(#mkg)"/><defs><linearGradient id="mkg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2f6bff"/><stop offset="1" stop-color="#7c5cff"/></linearGradient></defs><g fill="none" stroke="#fff" stroke-width="5.4" stroke-linecap="round" stroke-linejoin="round"><path d="M19.5 50V32C19.5 22 15.5 15.5 9.5 11"/><path d="M44.5 50V32C44.5 22 48.5 15.5 54.5 11"/><path d="M19.5 31L32 43L44.5 31"/></g></svg>'
def cut(start,end='</section>'):
    i=old.index(start); j=old.index(end,i)+len(end); return old[i:j]
hero=cut('<section class="hero">')
search=cut('<section class="band" id="search">')
why=cut('<section class="band light">\n  <div class="wrap why">')
contact=cut('<section class="band contact" id="contact">')
ld=re.search(r'<script type="application/ld\+json">.*?</script>',old,re.S).group(0)

# --- adapt pieces ---
hero=hero.replace('href="#contact"','href="contact.html"').replace('href="#work"','href="work.html"').replace('class="btn ghost"','class="btn sec"')
hero=hero.replace('<b><span style="margin:0;color:inherit;font-size:inherit" id="k3">+0%</span></b>','<b id="k3">+0%</b>')
search=search.replace('<section class="band" id="search">','<section class="band white" id="search">')
why=why.replace('<section class="band light">','<section class="band white">').replace('href="#contact"','href="contact.html"')
why=why.replace('<p class="kick">Ways to work with us</p>','<p class="kick">Ways to work with us</p><h2 style="margin-bottom:24px">Pick how you want to start</h2>')
# contact: split info and form
ci=contact.index('<div class="cinfo">'); fe=contact.index('<form'); 
cinfo_block=contact[ci:fe]
cinfo_block=cinfo_block[:cinfo_block.rindex('</div>')]  # drop the closing of the left column
form=contact[fe:contact.index('</form>')+7].replace('<h3>Book your free consultation</h3>','<h2>Book your free consultation</h2>').replace(' class="rv" novalidate',' novalidate')

NAV=[('index.html','Home'),('services.html','Services'),('work.html','Work'),('about.html','About'),('contact.html','Contact')]
FONTS='''<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@600;700;800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">'''
SEARCHMETA='A multi-page website for Markhor IT, a digital agency for software development, AI agents and automation, marketing, SEO, AEO and GEO. Bright white pages with deep navy and electric blue accents, an animated growth-system diagram, service tabs, case studies, process, FAQ and a contact form with a location card. Similar to a premium tech studio or agency website.'
HEADER='''<header><div class="wrap nav">
  <a class="logo" href="index.html" aria-label="Markhor IT home">'''+MARK+'''<span>Markhor <b>IT</b></span></a>
  <nav class="links" id="links" aria-label="Main">'''+''.join(f'<a href="{h}">{t}</a>' for h,t in NAV)+'''</nav>
  <a class="btn pri" href="contact.html">Book a Free Consultation</a>
  <button class="burger" id="burger" aria-label="Open menu" aria-expanded="false" aria-controls="links">☰</button>
</div></header>'''
FOOTER='''<footer><div class="wrap">
  <div class="fgrid">
    <div><a class="logo" href="index.html">'''+MARK+'''<span>Markhor <b>IT</b></span></a><p style="margin-top:14px;max-width:340px">Software, automation and marketing for businesses that want to grow without the guesswork.</p>
      <p style="margin-top:14px;max-width:340px">123 Madison Ave, Suite 400, New York, NY 10016, USA<br><a href="tel:+12125550147">+1 (212) 555-0147</a> · <a href="mailto:hello@markhorit.com">hello@markhorit.com</a></p></div>
    <div><h4>Company</h4><ul><li><a href="about.html">About us</a></li><li><a href="work.html">Our work</a></li><li><a href="about.html#faq">FAQ</a></li><li><a href="contact.html">Contact</a></li></ul></div>
    <div><h4>Services</h4><ul><li><a href="services.html" data-tab="0">Build</a></li><li><a href="services.html" data-tab="1">Automate</a></li><li><a href="services.html" data-tab="2">Grow</a></li><li><a href="services.html#search">SEO · AEO · GEO</a></li></ul></div>
    <div><h4>Get started</h4><ul><li><a href="contact.html">Book a free consultation</a></li><li><a href="tel:+12125550147">Call us</a></li><li><a href="mailto:hello@markhorit.com">Email us</a></li></ul></div>
  </div>
  <div class="legal"><span>© <span class="yr"></span> Markhor IT. All rights reserved.</span><span class="llinks"><a href="privacy.html">Privacy Policy</a><a href="terms.html">Terms of Service</a><a href="cookies.html">Cookie Policy</a></span></div>
</div></footer>
<div class="mbar" id="mbar"><a class="btn pri" href="contact.html">Book a Free Consultation →</a></div>
<script src="app.js"></script>'''
def ctaband(h='Ready to grow faster with less effort?',p='Book a free 30-minute consultation. You’ll leave with a clear plan, even if you don’t hire us.'):
    return f'''<section class="band"><div class="wrap"><div class="ctab rv"><div><h2>{h}</h2><p>{p}</p></div>
  <div class="cta"><a class="btn pri" href="contact.html">Let’s Build Something Great <span class="arrow">→</span></a><a class="btn sec" href="tel:+12125550147">+1 (212) 555-0147</a></div></div></div></section>'''
def phero(crumb,h,p):
    return f'''<section class="phero"><div class="wrap"><p class="crumb"><a href="index.html">Home</a> / {crumb}</p><h1>{h}</h1><p class="sub">{p}</p></div></section>'''
def page(fn,title,desc,body,schema=False):
    html=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{SEARCHMETA}">
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<meta name="theme-color" content="#ffffff">
{FONTS}
<link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="stylesheet" href="styles.css">
{ld if schema else ''}
</head>
<body>
{HEADER}
<main>
{body}
</main>
{FOOTER}
</body>
</html>
'''
    open(D+fn,'w',encoding='utf-8',newline='\n').write(html)

home = hero + '''
<div class="marq" aria-hidden="true"><div class="track" id="track"></div></div>
<section class="band"><div class="wrap">
  <div class="head rv"><div><p class="kick">What we do</p><h2>Three ways we grow your business</h2><p class="sub">Build the product, automate the busywork, bring in the customers. Use one, or let one team run all three.</p></div><a class="btn sec" href="services.html">All services <span class="arrow">→</span></a></div>
  <div class="pillars" id="pillars"></div>
</div></section>
<section class="band white"><div class="wrap">
  <div class="head rv"><div><p class="kick">Selected work</p><h2>Real problems. Measurable wins.</h2></div><a class="btn sec" href="work.html">See all work <span class="arrow">→</span></a></div>
  <div class="work" id="cases" data-limit="3"></div>
  <p class="sample">Sample case studies shown for layout. Replace with your own in app.js.</p>
</div></section>
<section class="band dark"><div class="wrap">
  <div class="center rv" style="margin-bottom:44px"><p class="kick">By the numbers</p><h2 style="color:#fff">Built for results you can measure</h2></div>
  <div class="nums rv" id="nums"></div><p class="note">Placeholder figures. Edit the nums list in app.js.</p>
</div></section>
''' + ctaband()
page('index.html','Markhor IT — Software, AI Automation & Digital Marketing','Markhor IT builds websites and software, automates businesses with AI agents, and grows them with marketing, SEO, AEO and GEO. Book a free consultation.',home,schema=True)

services = phero('Services','Everything your business needs to win online','Pick what you need today and add the rest when you’re ready. It all works together, because one team builds it.') + '''
<section class="band"><div class="wrap">
  <div class="head rv"><div><p class="kick">Our services</p><h2>Build, automate, grow</h2></div><div class="tabs" role="tablist" id="tabs" aria-label="Service groups"></div></div>
  <div class="sgrid" id="panel" role="tabpanel"></div>
</div></section>
''' + search + '''
<section class="band"><div class="wrap">
  <div class="center rv"><p class="kick">Ways to work with us</p><h2>Pick how you want to start</h2></div>
  <div class="plans rv" style="max-width:860px;margin:40px auto 0">
    <div class="plan"><h3>Launch</h3><p>A new website, app or store, built fast and built right.</p><a class="btn" href="contact.html" data-pick="Website / App">Get a quote</a></div>
    <div class="plan hot"><h3>Automate <span class="badge">Most popular</span></h3><p>AI agents and workflows that take hours of manual work off your team.</p><a class="btn" href="contact.html" data-pick="AI & Automation">Get a quote</a></div>
    <div class="plan"><h3>Grow</h3><p>Monthly marketing, social and SEO/AEO/GEO that brings in leads.</p><a class="btn" href="contact.html" data-pick="Marketing & SEO">Get a quote</a></div>
    <div class="plan"><h3>Partner</h3><p>All of it, with a dedicated team that acts like your in-house department.</p><a class="btn" href="contact.html" data-pick="Full partnership">Talk to us</a></div>
  </div>
</div></section>
''' + ctaband('Not sure what you need?','Tell us about your business. We’ll recommend the shortest path to results, free.')
page('services.html','Services — Markhor IT','Full-stack development, software engineering, AI agents, business automation, digital and social media marketing, SEO, AEO and GEO.',services)

work = phero('Work','Real problems. Measurable wins.','A look at the kind of projects we deliver: products that ship, automations that save hours, and campaigns that pay for themselves.') + '''
<section class="band"><div class="wrap">
  <div class="head rv"><div><p class="kick">Case studies</p><h2>Filter by what you need</h2></div><div class="filters" id="filters"></div></div>
  <div class="work" id="cases"></div>
  <p class="sample">Sample case studies shown for layout. Replace with your own projects and numbers in the cases list in app.js.</p>
</div></section>
<section class="band dark"><div class="wrap"><div class="nums rv" id="nums"></div><p class="note">Placeholder figures. Edit the nums list in app.js.</p></div></section>
''' + ctaband('Want results like these?')
page('work.html','Our Work — Markhor IT','Case studies from Markhor IT: web and software builds, AI automation and growth marketing.',work)

# about: why list only (left column of why) + values
whyl=why[why.index('<div class="rv">'):why.index('<div class="rv">\n      <p class="kick">Ways to work with us')]
about = phero('About','One team for your tech, automation and growth','Markhor IT is a team of engineers, automation specialists and marketers. We help businesses build, automate and grow, all under one roof.') + '''
<section class="band white"><div class="wrap why">
''' + whyl + '''
  <div class="rv"><div class="serp" style="gap:18px;padding:30px">
    <p class="kick" style="color:var(--blue2)">Our promise</p>
    <h3 style="font-size:26px;color:#fff">Clear plans, honest timelines and work that pays for itself.</h3>
    <p style="color:var(--dmute)">We start every project with your numbers: where the leads come from, where time is lost, and what growth looks like. Then we build only what moves those numbers.</p>
    <a class="btn pri" href="contact.html" style="justify-self:start">Book a Free Consultation <span class="arrow">→</span></a>
  </div></div>
</div></section>
<section class="band" id="process"><div class="wrap">
  <div class="center rv"><p class="kick">How we work</p><h2>From first call to real results, without the chaos</h2><p class="sub">A clear plan, weekly updates and one point of contact. You always know what’s happening and why.</p></div>
  <div class="steps" id="steps"></div>
</div></section>
<section class="band white" id="faq"><div class="wrap">
  <div class="center rv"><p class="kick">FAQ</p><h2>Questions we hear a lot</h2></div>
  <div class="faq" id="faqs"></div>
</div></section>
''' + ctaband()
page('about.html','About — Markhor IT','Meet Markhor IT: engineers, automation specialists and marketers helping businesses build, automate and grow.',about)

contactp = phero('Contact','Tell us where you want to be. We’ll show you how to get there.','Book a free 30-minute consultation. We reply within 24 hours.') + f'''
<section class="band"><div class="wrap cgrid">
  <div class="rv">{cinfo_block}</div>
  <div class="rv">{form}</div>
</div></section>
<section class="band white"><div class="wrap">
  <div class="center rv"><p class="kick">Before you ask</p><h2>Quick answers</h2></div>
  <div class="faq" id="faqs" data-limit="3"></div>
</div></section>'''
page('contact.html','Contact — Markhor IT','Contact Markhor IT in New York. Call +1 (212) 555-0147 or email hello@markhorit.com to book a free consultation.',contactp)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'legal.py'),encoding='utf-8').read())
print('built')
