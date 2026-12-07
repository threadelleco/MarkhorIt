{
/* ====== EDIT CONTENT HERE ====== */
const I = { // small line icons
  code:'<path d="m8 8-4 4 4 4M16 8l4 4-4 4M14 5l-4 14"/>',
  layers:'<path d="m12 3 9 5-9 5-9-5 9-5Z"/><path d="m3 13 9 5 9-5"/>',
  cart:'<circle cx="9" cy="20" r="1.5"/><circle cx="18" cy="20" r="1.5"/><path d="M3 4h2l2.5 11h11L21 8H7"/>',
  phone:'<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18h2"/>',
  bot:'<rect x="4" y="8" width="16" height="12" rx="3"/><path d="M12 4v4M9 14h.01M15 14h.01"/>',
  flow:'<circle cx="5" cy="6" r="2"/><circle cx="19" cy="6" r="2"/><circle cx="12" cy="18" r="2"/><path d="M7 6h10M6 8l5 8M18 8l-5 8"/>',
  chat:'<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12Z"/>',
  plug:'<path d="M9 3v5M15 3v5M6 8h12v3a6 6 0 0 1-12 0V8ZM12 17v4"/>',
  mega:'<path d="M3 11v2a1 1 0 0 0 1 1h2l5 4V6L6 10H4a1 1 0 0 0-1 1ZM15 9a4 4 0 0 1 0 6M18 6a8 8 0 0 1 0 12"/>',
  heart:'<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10Z"/>',
  search:'<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',
  chart:'<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
  call:'<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2Z"/>',
  map:'<path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2-6-2ZM9 4v14M15 6v14"/>',
  rocket:'<path d="M5 15c-1 1-1.5 4-1.5 4s3-.5 4-1.5M14 4c3-1 6-1 6-1s0 3-1 6l-7 7-5-5 7-7ZM15 9h.01"/>'
};
const svg = k => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${I[k]}</svg>`;

const services = [
  {tab:'Build', title:'Build', lead:'Websites, apps and software that look premium and actually convert.',
   bullets:['Full-stack development','Custom software engineering','Clean, fast, secure code','Built to scale with you'],
   cards:[
    {i:'code',t:'Websites & web apps',d:'Fast, beautiful sites and dashboards built on modern stacks.',tags:['Next.js','React','Node']},
    {i:'layers',t:'Custom software',d:'Portals, SaaS products and internal tools shaped around how you work.',tags:['APIs','Cloud','Databases']},
    {i:'cart',t:'E-commerce',d:'Stores that load fast, look great and turn browsers into buyers.',tags:['Shopify','WooCommerce','Payments']},
    {i:'phone',t:'Mobile apps',d:'iOS and Android apps your customers will keep on their home screen.',tags:['React Native','Flutter']}]},
  {tab:'Automate', title:'Automate', lead:'AI agents and workflows that do the repetitive work, 24/7, without mistakes.',
   bullets:['AI agents & intelligent workflows','Business process automation','CRM and tool integrations','Hours saved, every week'],
   cards:[
    {i:'bot',t:'AI agents',d:'Agents that qualify leads, answer customers and handle back-office tasks.',tags:['LLMs','RAG','Voice']},
    {i:'flow',t:'Workflow automation',d:'Connect your apps so data moves itself. No more copy-paste.',tags:['n8n','Make','Zapier']},
    {i:'chat',t:'WhatsApp & chatbots',d:'Instant replies on WhatsApp, Instagram and your site, day and night.',tags:['WhatsApp API','Live chat']},
    {i:'plug',t:'CRM & integrations',d:'One clean pipeline from first click to paid invoice.',tags:['HubSpot','GoHighLevel','Sheets']}]},
  {tab:'Grow', title:'Grow', lead:'Marketing that brings in the right customers, and proves it in numbers.',
   bullets:['Full-stack digital marketing','Social media marketing','SEO, AEO and GEO','Ads that pay for themselves'],
   cards:[
    {i:'mega',t:'Performance ads',d:'Meta, Google and TikTok campaigns built around cost per customer.',tags:['Meta','Google','TikTok']},
    {i:'heart',t:'Social media',d:'Content, reels and community that make people stop scrolling.',tags:['Strategy','Content','Reels']},
    {i:'search',t:'SEO · AEO · GEO',d:'Rank on Google and get recommended by ChatGPT and AI search.',tags:['Technical','Content','Schema']},
    {i:'chart',t:'Funnels & CRO',d:'Landing pages, email and tracking that turn more visitors into leads.',tags:['Analytics','A/B tests','Email']}]}
];

const cases = [ // SAMPLE projects: replace with your own
  {cat:'Automate',client:'Clinic group',t:'AI receptionist on WhatsApp',d:'An agent books, reschedules and reminds patients across 4 branches.',r:[['72%','chats handled by AI'],['−40%','no-shows']],c:['#1b2b6b','#3d7bff']},
  {cat:'Build',client:'Fashion retailer',t:'Headless store rebuild',d:'A new storefront that loads in under a second on mobile.',r:[['2.1×','conversion rate'],['0.9s','load time']],c:['#24173f','#8b6cff']},
  {cat:'Grow',client:'Real estate developer',t:'Lead engine for a new launch',d:'Meta ads, landing pages and instant WhatsApp follow-up.',r:[['3,400','qualified leads'],['−55%','cost per lead']],c:['#0f2a3a','#2fb6c9']},
  {cat:'Build',client:'Logistics startup',t:'Dispatch dashboard & driver app',d:'Live tracking and routing that replaced three spreadsheets.',r:[['18 hrs','saved per week'],['4 mo','to launch']],c:['#18213a','#6ea0ff']},
  {cat:'Grow',client:'B2B software firm',t:'SEO + GEO program',d:'Content and schema that got the brand cited in AI answers.',r:[['+310%','organic traffic'],['#1','for 40 keywords']],c:['#1a1f33','#3ddc97']},
  {cat:'Automate',client:'Accounting firm',t:'Invoice & onboarding workflows',d:'Documents read by AI and pushed straight into their ledger.',r:[['90%','less manual entry'],['3 days','to 3 hours']],c:['#201a3a','#a48bff']}
];

const steps = [
  {i:'call',t:'Discover',d:'A free call to understand your business, goals and numbers.',w:'Week 1'},
  {i:'map',t:'Plan',d:'A clear roadmap with scope, timeline and a fixed quote.',w:'Week 1–2'},
  {i:'code',t:'Build',d:'We design, develop and automate, with demos every week.',w:'Week 2–8'},
  {i:'rocket',t:'Launch & grow',d:'We go live, track results and keep improving every month.',w:'Ongoing'}
];

const nums = [ // PLACEHOLDER figures: replace with your real ones
  {n:120,s:'+',l:'Projects delivered'},{n:15,s:'+',l:'Countries served'},{n:50,s:'k+',l:'Hours automated for clients'},{n:98,s:'%',l:'Client retention'}
];

const faqs = [
  ['How much does a project cost?','It depends on scope. A business website usually starts lower than a custom app or AI system. After our free call you get a fixed quote, so there are no surprises.'],
  ['How long does it take?','Most websites go live in 2 to 4 weeks. Automations and AI agents take 2 to 6 weeks. Larger software projects are planned in phases so you see progress early.'],
  ['What is AEO and GEO?','AEO (answer engine optimisation) helps you appear in direct answers, voice search and featured snippets. GEO (generative engine optimisation) helps AI tools like ChatGPT, Gemini and Perplexity mention and recommend your business.'],
  ['Can AI agents really work in my business?','If your team repeats the same tasks every day, like answering enquiries, booking, data entry or follow-ups, an AI agent can usually take most of it over. We’ll show you exactly where on the first call.'],
  ['Where are you based?','Our office is in New York and our team works with clients across the US and worldwide. Meetings are always scheduled in your time zone.'],
  ['What happens after launch?','We offer monthly support, growth and marketing plans. You can also take everything in-house, because you own all the code and accounts.']
];

const marquee = ['Full-stack development','AI agents','Business automation','Software engineering','Social media marketing','SEO','AEO','GEO','Performance ads','E-commerce','Mobile apps','CRM integrations'];

const shot = (c,k) => `<svg viewBox="0 0 320 200" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <defs><linearGradient id="cg${k}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${c.c[0]}"/><stop offset="1" stop-color="#0a1024"/></linearGradient></defs>
  <rect width="320" height="200" fill="url(#cg${k})"/><circle cx="270" cy="30" r="90" fill="${c.c[1]}" opacity=".25"/>
  <rect x="40" y="38" width="240" height="150" rx="10" fill="#0d1430" stroke="#ffffff" stroke-opacity=".12"/>
  <rect x="40" y="38" width="240" height="18" rx="10" fill="#ffffff" fill-opacity=".05"/><circle cx="52" cy="47" r="3" fill="#ffffff" opacity=".3"/><circle cx="62" cy="47" r="3" fill="#ffffff" opacity=".3"/>
  <rect x="56" y="70" width="90" height="10" rx="5" fill="#fff" opacity=".85"/><rect x="56" y="88" width="130" height="6" rx="3" fill="#fff" opacity=".25"/>
  <rect x="56" y="104" width="58" height="18" rx="9" fill="${c.c[1]}"/>
  <path d="M160 170 L190 150 L215 158 L240 128 L264 110" fill="none" stroke="${c.c[1]}" stroke-width="3" stroke-linecap="round"/>
  <rect x="56" y="136" width="40" height="38" rx="6" fill="#fff" opacity=".06"/><rect x="104" y="136" width="40" height="38" rx="6" fill="#fff" opacity=".06"/></svg>`;

/* ====== RENDER (each block runs only on pages that have its container) ====== */
const $ = s => document.querySelector(s);
const esc = s => String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const pickFor = ['Website / App','AI & Automation','Marketing & SEO'];

// active nav link + year
const here = (location.pathname.split('/').pop() || 'index.html');
document.querySelectorAll('.links a').forEach(a=>{ if(a.getAttribute('href')===here) a.setAttribute('aria-current','page') });
document.querySelectorAll('.yr').forEach(e=>e.textContent=new Date().getFullYear());

if($('#track')){ const mq = marquee.map(m=>`<span>${esc(m)}</span>`).join(''); $('#track').innerHTML = mq + mq; }

// hero diagram
if($('#stage')){
  const nodes = [
    {x:20,y:17,l:'Website',i:'code'},{x:80,y:17,l:'AI agent',i:'bot'},
    {x:17,y:52,l:'Ads & social',i:'mega'},{x:86,y:52,l:'CRM',i:'plug'},
    {x:25,y:86,l:'SEO · GEO',i:'search'},{x:75,y:86,l:'Automations',i:'flow'}];
  const core = {x:50,y:51}, sy = y => y*0.85;
  $('#wires').innerHTML = `<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#2f6bff" stop-opacity=".2"/><stop offset="1" stop-color="#7c5cff" stop-opacity=".6"/></linearGradient></defs>` +
    Array.from({length:9},(_,i)=>`<line x1="${i*12.5}" y1="0" x2="${i*12.5}" y2="85" stroke="#fff" stroke-opacity=".03" stroke-width=".2"/>`).join('') +
    nodes.map((n,k)=>`<path id="w${k}" d="M${n.x} ${sy(n.y)} C ${(n.x+core.x)/2} ${sy(n.y)}, ${(n.x+core.x)/2} ${sy(core.y)}, ${core.x} ${sy(core.y)}" fill="none" stroke="url(#g)" stroke-width=".5"/>
      <circle r=".9" fill="#9fc0ff"><animateMotion dur="${2.4+k*.35}s" repeatCount="indefinite"><mpath href="#w${k}"/></animateMotion></circle>`).join('');
  $('#stage').insertAdjacentHTML('beforeend',
    nodes.map(n=>`<div class="node" style="left:${n.x}%;top:${n.y}%"><em>${svg(n.i)}</em>${esc(n.l)}</div>`).join('') +
    `<div class="node core" style="left:${core.x}%;top:${core.y}%"><em>${svg('rocket')}</em><span>Growth engine</span></div>`);
  const ease = (el,to,fmt) => { const t0=performance.now(); const st=t=>{const p=Math.max(0,Math.min(1,(t-t0)/1400)); el.textContent=fmt(Math.round(to*(1-(1-p)**3))); if(p<1) requestAnimationFrame(st)}; requestAnimationFrame(st) };
  setTimeout(()=>{ ease($('#k1'),284,v=>v); ease($('#k2'),126,v=>v); ease($('#k3'),38,v=>'+'+v+'%') },400);
}

// home: three pillars
if($('#pillars')){
  $('#pillars').innerHTML = services.map((s,k)=>`<a class="pcard rv${k===1?' feat':''}" href="services.html" data-tab="${k}" style="transition-delay:${k*90}ms">
    <div class="ic">${svg(s.cards[0].i)}</div><h3 style="font-size:26px">${esc(s.title)}</h3><p>${esc(s.lead)}</p>
    <ul>${s.bullets.map(b=>`<li>${esc(b)}</li>`).join('')}</ul><span class="more">Explore ${esc(s.tab)} services →</span></a>`).join('');
}

// services: tabs
if($('#tabs')){
  const tabs=$('#tabs'), panel=$('#panel');
  tabs.innerHTML = services.map((s,k)=>`<button class="tab" role="tab" id="t${k}" aria-selected="false" data-k="${k}">${esc(s.tab)}</button>`).join('');
  const show = k => { const s=services[k];
    [...tabs.children].forEach((b,j)=>b.setAttribute('aria-selected', j===k));
    panel.setAttribute('aria-labelledby','t'+k);
    panel.innerHTML = `<div class="pillar fade"><p class="kick">${esc(s.tab)}</p><h3>${esc(s.lead)}</h3><ul>${s.bullets.map(b=>`<li>${esc(b)}</li>`).join('')}</ul>
      <a class="btn pri" href="contact.html" style="margin-top:26px;align-self:start;position:relative;z-index:1" data-pick="${pickFor[k]}">Start a ${esc(s.tab.toLowerCase())} project →</a></div>
      <div class="cards">${s.cards.map((c,j)=>`<article class="card fade" style="animation-delay:${j*70}ms"><div class="ic">${svg(c.i)}</div><h3>${esc(c.t)}</h3><p>${esc(c.d)}</p><div class="tags">${c.tags.map(t=>`<span>${esc(t)}</span>`).join('')}</div></article>`).join('')}</div>`;
    try{sessionStorage.setItem('mit-tab',k)}catch(_){}
  };
  tabs.addEventListener('click',e=>{const b=e.target.closest('.tab'); if(b) show(+b.dataset.k)});
  tabs.addEventListener('keydown',e=>{ if(!['ArrowLeft','ArrowRight'].includes(e.key)) return;
    const cur=[...tabs.children].findIndex(b=>b.getAttribute('aria-selected')==='true');
    const nx=(cur+(e.key==='ArrowRight'?1:-1)+services.length)%services.length; show(nx); tabs.children[nx].focus() });
  let start=0; try{start=+(sessionStorage.getItem('mit-tab')||0)||0}catch(_){}
  show(start);
}
document.addEventListener('click',e=>{const a=e.target.closest('[data-tab]'); if(a) try{sessionStorage.setItem('mit-tab',a.dataset.tab)}catch(_){}});

// case studies
if($('#cases')){
  const box=$('#cases'), limit=+(box.dataset.limit||0), filters=$('#filters'); let cat='All';
  const render = () => {
    let list = cases.map((c,k)=>({c,k})).filter(({c})=>cat==='All'||c.cat===cat);
    if(limit) list=list.slice(0,limit);
    box.innerHTML = list.map(({c,k},j)=>`<article class="case fade" style="animation-delay:${j*60}ms"><div class="shot">${shot(c,k)}</div><div class="cbody"><small>${esc(c.cat)} · ${esc(c.client)}</small><h3>${esc(c.t)}</h3><p>${esc(c.d)}</p>
      <div class="res3">${c.r.map(r=>`<div><b>${esc(r[0])}</b>${esc(r[1])}</div>`).join('')}</div></div></article>`).join('');
  };
  if(filters){
    filters.innerHTML = ['All','Build','Automate','Grow'].map(f=>`<button class="chip" aria-pressed="${f==='All'}" data-f="${f}">${f}</button>`).join('');
    filters.addEventListener('click',e=>{const b=e.target.closest('.chip'); if(!b) return; cat=b.dataset.f; [...filters.children].forEach(x=>x.setAttribute('aria-pressed',x===b)); render()});
  }
  render();
}

if($('#steps')) $('#steps').innerHTML = steps.map((s,k)=>`<div class="step rv" style="transition-delay:${k*90}ms"><div class="dot">${svg(s.i)}</div><h3>${esc(s.t)}</h3><p>${esc(s.d)}</p><small>${esc(s.w)}</small></div>`).join('');
if($('#nums')) $('#nums').innerHTML = nums.map(n=>`<div><b data-n="${n.n}" data-s="${esc(n.s)}">0${esc(n.s)}</b><span>${esc(n.l)}</span></div>`).join('');
if($('#faqs')){ const box=$('#faqs'), lim=+(box.dataset.limit||0); box.innerHTML = (lim?faqs.slice(0,lim):faqs).map(f=>`<details class="rv"><summary>${esc(f[0])}</summary><p>${esc(f[1])}</p></details>`).join(''); }

// reveal on scroll + counters
const count = (el,to,suf) => { const t0=performance.now(); const st=t=>{const p=Math.max(0,Math.min(1,(t-t0)/1400)); el.textContent=Math.round(to*(1-(1-p)**3)).toLocaleString()+suf; if(p<1) requestAnimationFrame(st)}; requestAnimationFrame(st) };
const io = new IntersectionObserver(es=>es.forEach(e=>{ if(!e.isIntersecting) return; e.target.classList.add('in');
  if(e.target.id==='nums') e.target.querySelectorAll('b').forEach(b=>count(b,+b.dataset.n,b.dataset.s));
  io.unobserve(e.target) }),{threshold:.12});
document.querySelectorAll('.rv').forEach(el=>io.observe(el));

// header, mobile menu, sticky CTA
const hdr=$('header'), mbar=$('#mbar');
const onScroll=()=>{ hdr.classList.toggle('on',scrollY>10); if(mbar){ const f=$('#form'); const far=!f||f.getBoundingClientRect().top>innerHeight; mbar.classList.toggle('show',scrollY>500&&far) } };
addEventListener('scroll',onScroll,{passive:true}); onScroll();
const burger=$('#burger'), links=$('#links');
burger.addEventListener('click',()=>{const o=links.classList.toggle('open'); burger.setAttribute('aria-expanded',o); burger.textContent=o?'✕':'☰'});

// remember a chosen service for the contact form
document.addEventListener('click',e=>{const a=e.target.closest('[data-pick]'); if(a) try{sessionStorage.setItem('mit-pick',a.dataset.pick)}catch(_){}});

// contact form
if($('#form')){
  const need = ['Website / App','Custom software','AI & Automation','Marketing & SEO','Social media','Full partnership'];
  const opts=$('#opts'), picked=new Set(), form=$('#form'), F=['fname','femail','fco','fmsg'];
  opts.innerHTML = need.map(n=>`<button type="button" aria-pressed="false" data-v="${esc(n)}">${esc(n)}</button>`).join('');
  const pick=(v,on)=>{const b=[...opts.children].find(x=>x.dataset.v===v); if(!b) return; on=on??!picked.has(v); on?picked.add(v):picked.delete(v); b.setAttribute('aria-pressed',on)};
  opts.addEventListener('click',e=>{const b=e.target.closest('button'); if(b) pick(b.dataset.v)});
  try{ const p=sessionStorage.getItem('mit-pick'); if(p){pick(p,true); sessionStorage.removeItem('mit-pick')} }catch(_){}
  try{ const d=JSON.parse(localStorage.getItem('mit-draft')||'{}'); F.forEach(id=>{if(d[id]) $('#'+id).value=d[id]}) }catch(_){}
  form.addEventListener('input',()=>{ try{localStorage.setItem('mit-draft',JSON.stringify(Object.fromEntries(F.map(id=>[id,$('#'+id).value]))))}catch(_){} });
  form.addEventListener('submit',e=>{
    e.preventDefault(); const err=$('#err'), name=$('#fname').value.trim(), email=$('#femail').value.trim();
    if(!name){err.textContent='Please add your name.';$('#fname').focus();return}
    if(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)){err.textContent='Please add a valid email so we can reply.';$('#femail').focus();return}
    err.textContent='';
    /* CONNECT YOUR FORM HERE: send {name,email,company,budget,message,services:[...picked]} to Formspree, Web3Forms, your CRM or a webhook. */
    $('#who').textContent=name.split(' ')[0];
    form.classList.add('sent'); try{localStorage.removeItem('mit-draft')}catch(_){}
  });
}
}
