/* Markhor IT Solution: site behaviour. No external libraries, no tracking. */
(function () {
  "use strict";
  window.MK_READY = true;
  var doc = document, html = doc.documentElement;
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var LANG_KEY = "mk-lang";

  function store(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  function read(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }

  /* ---- Mobile menu ---- */
  var burger = doc.querySelector(".burger");
  var menu = burger && doc.getElementById(burger.getAttribute("aria-controls"));
  function setMenu(open) {
    if (!menu) return;
    menu.classList.toggle("open", open);
    burger.setAttribute("aria-expanded", String(open));
    burger.setAttribute("aria-label", open ? burger.dataset.close : burger.dataset.open);
    burger.innerHTML = open
      ? '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>'
      : '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>';
  }
  if (burger) burger.addEventListener("click", function () { setMenu(!menu.classList.contains("open")); });

  /* ---- Services mega menu ---- */
  var mt = doc.querySelector(".mtoggle");
  var mli = mt && mt.closest(".has-mega");
  function setMega(open) {
    if (!mt) return;
    mli.classList.toggle("open", open);
    mt.setAttribute("aria-expanded", String(open));
  }
  if (mt) {
    mt.addEventListener("click", function (e) { e.stopPropagation(); setMega(!mli.classList.contains("open")); });
    doc.addEventListener("click", function (e) { if (!mli.contains(e.target)) setMega(false); });
  }

  /* ---- Language menu: close on outside click; remember choice ---- */
  var lang = doc.querySelector("details.lang");
  doc.addEventListener("click", function (e) { if (lang && lang.open && !lang.contains(e.target)) lang.open = false; });
  doc.querySelectorAll("a[data-lang]").forEach(function (a) {
    a.addEventListener("click", function () { store(LANG_KEY, a.dataset.lang); });
  });

  /* ---- Escape closes whatever is open ---- */
  doc.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    if (mli && mli.classList.contains("open")) { setMega(false); mt.focus(); return; }
    if (lang && lang.open) { lang.open = false; lang.querySelector("summary").focus(); return; }
    if (menu && menu.classList.contains("open")) { setMenu(false); burger.focus(); }
  });

  /* ---- Suggest German (or Urdu) without redirecting ---- */
  (function () {
    var hint = doc.getElementById("lang-hint");
    var cur = html.lang;
    if (!hint || read(LANG_KEY)) return;
    var prefs = (navigator.languages || [navigator.language || ""]).map(function (l) { return String(l).slice(0, 2).toLowerCase(); });
    var want = prefs[0];
    if (want === cur || (want !== "de" && want !== "ur")) return;
    var alt = doc.querySelector('link[rel="alternate"][hreflang="' + want + '"]');
    var target = doc.querySelector('.lang a[data-lang="' + want + '"]');
    if (!alt || !target) return;
    var t = {
      de: { msg: "Diese Seite gibt es auch auf Deutsch.", go: "Auf Deutsch ansehen", stay: "Weiter auf Englisch" },
      ur: { msg: "یہ صفحہ اردو میں بھی دستیاب ہے۔", go: "اردو میں دیکھیں", stay: "انگریزی میں جاری رکھیں" }
    }[want];
    hint.innerHTML = '<div class="wrap"><span lang="' + want + '"></span><a lang="' + want + '"></a><button type="button"></button></div>';
    var s = hint.querySelector("span"), a = hint.querySelector("a"), b = hint.querySelector("button");
    s.textContent = t.msg; a.textContent = t.go; b.textContent = t.stay;
    if (want === "ur") { s.dir = "rtl"; a.dir = "rtl"; }
    a.href = target.getAttribute("href");
    a.addEventListener("click", function () { store(LANG_KEY, want); });
    b.addEventListener("click", function () { store(LANG_KEY, cur); hint.hidden = true; });
    hint.hidden = false;
  })();

  /* ---- Reveal on scroll ---- */
  var rv = doc.querySelectorAll(".rv");
  if (reduce || !("IntersectionObserver" in window)) {
    rv.forEach(function (el) { el.classList.add("in"); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -8% 0px" });
    rv.forEach(function (el) { io.observe(el); });
  }

  /* ---- Sticky mobile call button after the first screen ---- */
  var mcta = doc.getElementById("mcta");
  if (mcta && !/\/contact\/?$/.test(location.pathname.replace(/index\.html$/, ""))) {
    var onScroll = function () { mcta.classList.toggle("show", window.scrollY > window.innerHeight * 0.9); };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* ---- Project inquiry form ---- */
  var form = doc.getElementById("inquiry");
  if (!form) return;
  var status = form.querySelector(".form-status");
  var submit = form.querySelector('button[type="submit"]');
  var params = new URLSearchParams(location.search);
  if (params.get("service")) {
    var pre = form.querySelector('input[name="service"][value="' + params.get("service").replace(/[^a-z-]/g, "") + '"]');
    if (pre) pre.checked = true;
  }
  if (location.hash === "#start") { var hh = doc.getElementById("start"); if (hh) hh.focus({ preventScroll: true }); }

  function err(id, show) {
    var p = doc.getElementById("e-" + id);
    var input = form.querySelector('[aria-describedby="e-' + id + '"]');
    p.textContent = show ? p.dataset.msg : "";
    if (input) input.setAttribute("aria-invalid", show ? "true" : "false");
    return show;
  }
  function validate() {
    var bad = [];
    if (err("service", !form.querySelector('input[name="service"]:checked'))) bad.push(form.querySelector('input[name="service"]'));
    var name = form.elements.name;
    if (err("name", !name.value.trim())) bad.push(name);
    var email = form.elements.email;
    if (err("email", !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email.value.trim()))) bad.push(email);
    var msg = form.elements.message;
    if (err("message", msg.value.trim().length < 10)) bad.push(msg);
    var c = form.elements.consent;
    if (err("consent", !c.checked)) bad.push(c);
    if (bad.length) bad[0].focus();
    return !bad.length;
  }
  function collect() {
    var services = Array.prototype.map.call(form.querySelectorAll('input[name="service"]:checked'), function (i) { return i.dataset.label; });
    var pref = form.querySelector('input[name="pref"]:checked');
    return {
      services: services.join(", "),
      name: form.elements.name.value.trim(),
      email: form.elements.email.value.trim(),
      phone: form.elements.phone.value.trim(),
      company: form.elements.company.value.trim(),
      country: form.elements.country.value.trim(),
      business_type: form.elements.business_type.value,
      budget: form.elements.budget.value,
      message: form.elements.message.value.trim(),
      contact_preference: pref ? pref.dataset.label : "",
      language: form.dataset.lang,
      page: location.href.split("?")[0]
    };
  }
  function show(tplId) {
    var t = doc.getElementById(tplId);
    status.innerHTML = "";
    status.appendChild(t.content.cloneNode(true));
    status.focus();
  }
  function setSending(on) {
    form.dataset.state = on ? "sending" : "";
    submit.firstChild.nodeValue = (on ? form.dataset.msgSending : form.dataset.msgSubmit) + " ";
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (form.dataset.mode === "setup") return;
    if (form.elements._gotcha.value) return; /* bot */
    if (!validate()) return;
    var data = collect();

    if (form.dataset.mode === "endpoint") {
      setSending(true);
      fetch(form.dataset.endpoint, {
        method: "POST",
        headers: { "Content-Type": "application/json", "Accept": "application/json" },
        body: JSON.stringify(Object.assign({ _subject: form.dataset.subject }, data))
      }).then(function (r) {
        if (!r.ok) throw new Error(r.status);
        form.reset(); show("t-ok");
      }).catch(function () { show("t-fail"); })
        .then(function () { setSending(false); });
      return;
    }

    /* mailto: open the visitor's email app with everything filled in */
    var labels = {
      services: "Services", name: "Name", email: "Email", phone: "Phone / WhatsApp", company: "Company / website",
      country: "Country", business_type: "Business type", budget: "Budget", contact_preference: "Preferred contact",
      language: "Site language", page: "Sent from", message: "Project"
    };
    var lines = Object.keys(labels).filter(function (k) { return data[k]; }).map(function (k) {
      return k === "message" ? "\n" + labels[k] + ":\n" + data[k] : labels[k] + ": " + data[k];
    });
    var href = "mailto:" + form.dataset.email + "?subject=" + encodeURIComponent(form.dataset.subject + " – " + data.name) +
      "&body=" + encodeURIComponent(lines.join("\n"));
    window.location.href = href;
    show("t-mail");
  });
})();
