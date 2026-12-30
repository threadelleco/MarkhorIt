/* Markhor IT "Aurora ridge" theme: WebGL background and motion.
   Adds decoration only; no page text, link or form is added or changed.
   Everything stops under prefers-reduced-motion; without WebGL a CSS gradient is used. */
(function () {
  "use strict";
  var doc = document, html = doc.documentElement, body = doc.body;
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var isHome = !!doc.querySelector(".hero");
  var rtl = html.dir === "rtl";

  /* ---------------- Background scene ---------------- */
  var FS = [
    "precision highp float;",
    "uniform vec2 r;uniform float t,s,k;uniform vec2 m;",
    "float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}",
    "float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}",
    "float fbm(vec2 p){return n(p)*.55+n(p*2.03+17.1)*.27+n(p*4.1+31.)*.13+n(p*8.3+5.)*.05;}",
    "float fbm3(vec2 p){return n(p)*.57+n(p*2.03+17.1)*.29+n(p*4.1+31.)*.14;}",
    "float stars(vec2 p,float q0){vec2 g=floor(p*q0),f=fract(p*q0)-.5;float q=h(g);float d=length(f-(vec2(h(g+3.1),h(g+7.7))-.5)*.7);return smoothstep(.06,0.,d)*step(.93,q)*(.5+.5*sin(t*1.5+q*40.));}",
    "void main(){",
    " vec2 uv=(gl_FragCoord.xy-.5*r)/r.y;",
    " float away=smoothstep(0.,.2,s),back=smoothstep(.8,.97,s),mid=away*(1.-back),off=mid*.95;",
    " vec3 col=mix(vec3(.004,.02,.03),vec3(.012,.01,.045),uv.y*.5+.5);",
    " col+=stars(uv+vec2(0.,s*1.4),70.)*.75*smoothstep(-.3,.3,uv.y+off);",
    " col+=stars(uv*1.4+vec2(3.,s*2.),120.)*.35;",
    " float sh=(m.x-.5)*.4+s*1.2;",
    " float amp=1.-.35*mid;",
    " for(int i=0;i<3;i++){",
    "  float fi=float(i);",
    "  float x=uv.x*(.9+fi*.25)+sh*(1.+fi*.3)+fi*3.7;",
    "  float y0=-.02+fi*.12-off*(.35+fi*.1)+(fbm3(vec2(x*.9,t*.025+fi+s*2.))-.5)*.7;",
    "  float dy=uv.y-y0;",
    "  float curtain=dy>0.?exp(-dy*(2.6+fi)):exp(dy*55.);",
    "  float streak=.35+.65*n(vec2(x*28.+n(vec2(x*2.,t*.05))*6.,t*.15+fi));",
    "  float a=curtain*streak*(.55-fi*.12)*amp;",
    "  vec3 c=mix(vec3(.25,1.,.78),vec3(.55,.45,1.),smoothstep(0.,.55,dy)+fi*.2+.25*sin(s*5.+fi));",
    "  col+=c*a*.75;",
    " }",
    " float low=off+k*.26;",
    " float rx=uv.x*1.4;",
    " float ridge=-.27-low+(fbm(vec2(rx*1.6,1.3))-.5)*.36+(n(vec2(rx*7.,4.))-.5)*.05-pow(abs(uv.x)*.25,2.);",
    " float ridge2=-.42-low*1.2+(fbm(vec2(rx*1.1+8.,2.))-.5)*.22;",
    " float s1=smoothstep(.002,-.002,uv.y-ridge),s2=smoothstep(.002,-.002,uv.y-ridge2);",
    " col=mix(col,vec3(.008,.016,.022)+col*.06,s1);",
    " col=mix(col,vec3(.003,.006,.01),s2);",
    " col+=vec3(.4,.9,.8)*exp(-abs(uv.y-ridge)*160.)*.18*(1.-s2);",
    " gl_FragColor=vec4(col+h(gl_FragCoord.xy+t)*.012,1.);",
    "}"
  ].join("\n");

  var cv = doc.createElement("canvas");
  cv.id = "aurora";
  cv.setAttribute("aria-hidden", "true");
  body.insertBefore(cv, body.firstChild);
  var gl = null, P = null, u = {};
  try { gl = cv.getContext("webgl", { antialias: false, alpha: false, powerPreference: "low-power" }); } catch (e) { gl = null; }
  if (gl) {
    var sh = function (type, src) { var o = gl.createShader(type); gl.shaderSource(o, src); gl.compileShader(o); return gl.getShaderParameter(o, gl.COMPILE_STATUS) ? o : null; };
    var vs = sh(gl.VERTEX_SHADER, "attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}"), fs = sh(gl.FRAGMENT_SHADER, FS);
    if (vs && fs) {
      P = gl.createProgram(); gl.attachShader(P, vs); gl.attachShader(P, fs); gl.linkProgram(P);
      if (!gl.getProgramParameter(P, gl.LINK_STATUS)) P = null;
    }
    if (P) {
      gl.useProgram(P);
      var bf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, bf);
      gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
      var al = gl.getAttribLocation(P, "a"); gl.enableVertexAttribArray(al); gl.vertexAttribPointer(al, 2, gl.FLOAT, false, 0, 0);
      ["r", "t", "s", "m", "k"].forEach(function (n) { u[n] = gl.getUniformLocation(P, n); });
    }
  }
  if (!P) { cv.remove(); html.classList.add("no-webgl"); }

  var mouse = { x: .5, tx: .5 }, sp = 0, ss = 0, t0 = performance.now(), raf = 0;
  function draw(now) {
    if (!P) return;
    mouse.x += (mouse.tx - mouse.x) * .04;
    ss += (sp - ss) * (reduce ? 1 : .08);
    gl.uniform2f(u.r, cv.width, cv.height);
    gl.uniform1f(u.t, reduce ? 40 : (now - t0) / 1000 + 40);
    gl.uniform1f(u.s, reduce ? 0 : ss);
    gl.uniform1f(u.k, isHome ? 0 : 1);
    gl.uniform2f(u.m, mouse.x, .5);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  }
  function size() {
    if (!P) return;
    var scale = Math.min(window.devicePixelRatio || 1, 1.5) * (window.innerWidth > 1400 ? .6 : .75);
    cv.width = Math.round(window.innerWidth * scale);
    cv.height = Math.round(window.innerHeight * scale);
    gl.viewport(0, 0, cv.width, cv.height);
    draw(performance.now());
  }
  function loop(now) { draw(now); raf = requestAnimationFrame(loop); }
  if (P) {
    window.addEventListener("resize", size);
    if (!reduce) {
      window.addEventListener("pointermove", function (e) { mouse.tx = e.clientX / window.innerWidth; }, { passive: true });
      doc.addEventListener("visibilitychange", function () {
        cancelAnimationFrame(raf);
        if (!doc.hidden) raf = requestAnimationFrame(loop);
      });
    }
    size();
    if (!reduce) raf = requestAnimationFrame(loop);
  }

  /* ---------------- Decoration on existing content ---------------- */
  var header = doc.querySelector(".site-header");

  // small stagger for revealed items that sit side by side
  doc.querySelectorAll(".grid, .steps, .faq").forEach(function (g) {
    var i = 0;
    Array.prototype.forEach.call(g.children, function (c) { if (c.classList.contains("rv")) c.style.setProperty("--i", String(i++ % 6)); });
  });
  doc.querySelectorAll(".tech-group").forEach(function (g) {
    g.querySelectorAll(".chip").forEach(function (c, i) { c.style.setProperty("--i", String(i)); });
  });

  // light pulse across the Build / Automate / Grow pillars
  var pillarGrids = [];
  doc.querySelectorAll(".pillar").forEach(function (p) { var g = p.parentElement; if (pillarGrids.indexOf(g) < 0) pillarGrids.push(g); });
  pillarGrids.forEach(function (g) {
    if (g.children.length < 2) return;
    g.classList.add("x-pillars");
    var pulse = doc.createElement("span"); pulse.className = "x-pulse"; pulse.setAttribute("aria-hidden", "true");
    g.appendChild(pulse);
  });

  // intro statement heading lights up word by word
  var words = [], statement = isHome ? doc.querySelector(".intro h2") : null;
  if (statement && !reduce) {
    var walk = function (node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (ch) {
        if (ch.nodeType === 3) {
          var parts = ch.textContent.split(/(\s+)/), frag = doc.createDocumentFragment();
          parts.forEach(function (w) {
            if (!w) return;
            if (/^\s+$/.test(w)) { frag.appendChild(doc.createTextNode(w)); return; }
            var s = doc.createElement("span"); s.className = "w"; s.textContent = w; frag.appendChild(s); words.push(s);
          });
          node.replaceChild(frag, ch);
        } else if (ch.nodeType === 1) { walk(ch); }
      });
    };
    walk(statement);
    statement.classList.add("x-words");
  }

  // process steps light up in order while a line fills
  var procs = [];
  doc.querySelectorAll(".steps").forEach(function (st) {
    if (st.closest(".retainer")) return;
    var steps = st.querySelectorAll(".step");
    if (steps.length < 3) return;
    st.classList.add("x-proc");
    var track = doc.createElement("div"); track.className = "x-track"; track.setAttribute("aria-hidden", "true");
    var fill = doc.createElement("div"); fill.className = "x-fill"; track.appendChild(fill);
    st.insertBefore(track, st.firstChild);
    procs.push({ el: st, fill: fill, steps: Array.prototype.slice.call(steps) });
  });

  // service cards tilt a little under the pointer
  if (!reduce && window.matchMedia("(hover: hover) and (pointer: fine)").matches) {
    doc.addEventListener("pointermove", function (e) {
      var c = e.target.closest && e.target.closest("a.card.has-img");
      if (!c) return;
      var b = c.getBoundingClientRect();
      c.style.setProperty("--ry", (((e.clientX - b.left) / b.width - .5) * 8).toFixed(2) + "deg");
      c.style.setProperty("--rx", (-((e.clientY - b.top) / b.height - .5) * 8).toFixed(2) + "deg");
    }, { passive: true });
    doc.addEventListener("pointerout", function (e) {
      var c = e.target.closest && e.target.closest("a.card.has-img");
      if (c && !c.contains(e.relatedTarget)) { c.style.removeProperty("--rx"); c.style.removeProperty("--ry"); }
    });
  }

  // pillar pulse starts when the pillars come into view
  if ("IntersectionObserver" in window && !reduce) {
    var po = new IntersectionObserver(function (es) {
      es.forEach(function (e) { e.target.classList.toggle("x-on", e.isIntersecting); });
    }, { threshold: .2 });
    pillarGrids.forEach(function (g) { if (g.classList.contains("x-pillars")) po.observe(g); });
  }

  /* ---------------- Scroll-linked state ---------------- */
  function clamp(v) { return Math.min(1, Math.max(0, v)); }
  function onScroll() {
    var y = window.scrollY, vh = window.innerHeight;
    if (header) header.classList.toggle("solid", y > 24);
    sp = clamp(y / Math.max(1, doc.documentElement.scrollHeight - vh));
    if (words.length) {
      var b = statement.getBoundingClientRect();
      var p = clamp((vh * .85 - b.top) / (b.height + vh * .35));
      var n = Math.round(p * words.length);
      for (var i = 0; i < words.length; i++) words[i].classList.toggle("lit", i < n);
    }
    procs.forEach(function (pr) {
      var r = pr.el.getBoundingClientRect();
      var vert = window.innerWidth <= 640;
      var pp = reduce ? 1 : clamp((vh * .7 - r.top) / (r.height * .9));
      pr.fill.style[vert ? "height" : "width"] = (pp * 100) + "%";
      pr.fill.style[vert ? "width" : "height"] = "";
      pr.steps.forEach(function (s, i) { s.classList.toggle("on", pp >= (i + .15) / pr.steps.length || pp === 1); });
    });
    if (P && reduce) draw(0);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);
  onScroll();
})();
