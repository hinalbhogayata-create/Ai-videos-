/* ऐप-मोड — होम-स्क्रीन से खुलने पर (या ?app=1) कुंडली एक पूर्ण मोबाइल ऐप: स्प्लैश, डैशबोर्ड-होम, ऐप-बार, नीचे टैब-पट्टी */
(function () {
  "use strict";
  var root = document.documentElement;
  var q = /[?&]app=1\b/.test(location.search);
  var standalone = (window.matchMedia && matchMedia("(display-mode: standalone)").matches) || navigator.standalone === true;
  if (!(q || standalone)) return;
  root.classList.add("app-mode", "ah-home");

  function svg(p, w) { return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="' + (w || 1.8) + '" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + p + "</svg>"; }
  var IC = {
    home: '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-5h4v5"/>',
    kundli: '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 3l18 18M21 3L3 21"/><path d="M12 3l9 9-9 9-9-9z"/>',
    prashna: '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.6 2.2c-.8.4-1.1 1-1.1 1.8"/><circle cx="12" cy="17" r=".8" fill="currentColor"/>',
    milan: '<circle cx="9" cy="14.5" r="5"/><circle cx="15" cy="14.5" r="5"/><path d="M15 9.5l-1.6-2.2h3.2z"/>',
    muhurta: '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/><circle cx="12" cy="15.5" r="1.6"/>',
    bhut: '<path d="M7 3h10M7 21h10"/><path d="M8 3c0 4.5 8 5 8 9s-8 4.5-8 9"/><path d="M16 3c0 4.5-8 5-8 9s8 4.5 8 9"/>',
    book: '<path d="M4 19V5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M8 7h7M8 11h7"/>',
    arrow: '<path d="M9 5l7 7-7 7"/>',
    sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    moon: '<path d="M20 14.5A8 8 0 1 1 9.5 4 6.5 6.5 0 0 0 20 14.5z"/>',
    star: '<path d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.5 6.7 19.4l1.2-6L3.4 9.3l6-.7z"/>',
    alert: '<path d="M12 3l9 16H3z"/><path d="M12 10v4M12 17v.5"/>',
  };
  var TABS = [["home", "होम", IC.home], ["kundliView", "कुंडली", IC.kundli], ["prashnaView", "प्रश्न", IC.prashna], ["milanView", "मिलान", IC.milan], ["muhurtaView", "मुहूर्त", IC.muhurta]];
  var TILES = [
    ["prashnaView", "प्रश्न कुंडली", "कार्य सिद्ध होगा या नहीं", IC.prashna, "#7c2d12", "#c2410c"],
    ["milanView", "गुण मिलान", "अष्टकूट · मांगलिक", IC.milan, "#831843", "#db2777"],
    ["muhurtaView", "शुभ मुहूर्त", "संस्कार · विवाह · गृहप्रवेश", IC.muhurta, "#14532d", "#16a34a"],
    ["bhutView", "भूतकाल विचार", "क्या-क्या हो चुका है", IC.bhut, "#1e3a8a", "#2563eb"],
    ["@granth", "ग्रंथालय", "शास्त्र · पद्धति · कथा", IC.book, "#713f12", "#ca8a04"],
    ["@pram", "प्रमाण-फलादेश", "विषय-वार मूल श्लोक", '<path d="M6 3h9l3 3v15H6z"/><path d="M9 9h6M9 13h6M9 17h4"/>', "#5b0f0b", "#a32a14"],
  ];
  var MANDALA = '<svg class="ah-mandala" viewBox="0 0 200 200" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width=".7">' +
    Array.from({ length: 16 }, function (_, i) { return '<ellipse cx="100" cy="55" rx="14" ry="45" transform="rotate(' + i * 22.5 + ' 100 100)"/>'; }).join("") +
    '<circle cx="100" cy="100" r="30"/><circle cx="100" cy="100" r="62"/><circle cx="100" cy="100" r="92"/><circle cx="100" cy="100" r="97" stroke-dasharray="2 4"/></g></svg>';
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };

  function splash() {
    if (sessionStorage.getItem("ah-splash")) return;
    sessionStorage.setItem("ah-splash", "1");
    var s = document.createElement("div");
    s.id = "ahSplash";
    s.innerHTML = MANDALA + '<div class="ahs-in"><div class="ahs-ring"><img src="img/logo-round.webp" alt=""></div><b>नियति कुंडली</b><small>॥ श्री गणेशाय नमः ॥</small><i></i></div>';
    document.body.appendChild(s);
    setTimeout(function () { s.classList.add("out"); setTimeout(function () { s.remove(); }, 700); }, 1500);
  }

  function greet() { var h = new Date().getHours(); return h < 12 ? "सुप्रभात" : h < 17 ? "शुभ दोपहर" : "शुभ संध्या"; }

  function panchangHTML() {
    var f = window.__todayPanchang; if (!f) return "";
    try {
      var t = f(), p = t.r.panchang;
      var ds = t.date.toLocaleDateString("hi-IN", { weekday: "long", day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });
      var chip = function (ic, k, v) { return '<div class="ah-pc"><span>' + svg(ic) + "</span><small>" + k + "</small><b>" + esc(v) + "</b></div>"; };
      return '<p class="ah-date">' + esc(ds) + " · विक्रम संवत " + esc(t.masa.vs) + "</p>" +
        '<div class="ah-pch">' + chip(IC.moon, "तिथि", p.tithi) + chip(IC.star, "नक्षत्र", t.r.moonNk.name) +
        chip(IC.sun, "सूर्योदय", t.sun ? t.hm(t.sun.rise) : "—") + chip(IC.alert, "राहुकाल", t.rahu || "—") + "</div>" + '<button type="button" class="ah-full" data-go="@panchang">सम्पूर्ण पंचांग व नामाक्षर ' + svg(IC.arrow) + "</button>";
    } catch (e) { return ""; }
  }

  function recentHTML() {
    var l = []; try { l = JSON.parse(localStorage.getItem("kundli-saved-v1") || "[]"); } catch (e) { }
    if (!l.length) return '<div class="ah-empty">' + svg(IC.kundli, 1.4) + "<p>अभी कोई कुंडली सहेजी नहीं गई। पहली कुंडली बनाइए — वह यहाँ दिखेगी।</p></div>";
    return '<div class="ah-rec">' + l.slice(0, 6).map(function (d, i) {
      var n = String(d.name || "?").trim();
      return '<button type="button" class="ah-ri" data-rec="' + i + '"><span class="ah-av">' + esc(Array.from(n)[0] || "?") + '</span><span class="ah-rt"><b>' + esc(n) + "</b><small>" +
        esc(d.day + "/" + d.month + "/" + d.year) + (d.place ? " · " + esc(String(d.place).split(",")[0]) : "") + "</small></span>" + svg(IC.arrow) + "</button>";
    }).join("") + "</div>";
  }

  function renderHome() {
    var h = document.getElementById("appHome"); if (!h) return;
    h.innerHTML =
      '<section class="ah-hero">' + MANDALA + '<div class="ah-hi"><p class="ah-g">' + greet() + ", आचार्य श्री 🙏</p><h1>आज का दिन</h1>" + panchangHTML() + "</div></section>" +
      '<button type="button" class="ah-cta" data-go="kundliView"><span class="ah-cta-ic">' + svg(IC.kundli, 1.6) + '</span><span><b>नई जन्म कुंडली बनाएँ</b><small>लग्न · दशा · गोचर · विषय-वार प्रमाण-फलादेश</small></span>' + svg(IC.arrow) + "</button>" +
      '<h2 class="ah-h">सेवाएँ</h2><div class="ah-tiles">' + TILES.map(function (t) {
        return '<button type="button" class="ah-tile" data-go="' + t[0] + '" style="--a:' + t[4] + ";--b:" + t[5] + '"><span class="ah-ti">' + svg(t[3], 1.7) + "</span><b>" + t[1] + "</b><small>" + t[2] + "</small></button>";
      }).join("") + "</div>" +
      '<h2 class="ah-h">हाल की कुंडलियाँ</h2>' + recentHTML() +
      '<p class="ah-foot">आचार्य श्री हिनलभाई भोगायता · नियति ज्योतिष कार्यालय</p>';
  }

  function go(v) {
    if (v === "home") { root.classList.add("ah-home"); renderHome(); sync(); scrollTo(0, 0); return; }
    if (v === "@panchang") { root.classList.remove("ah-home"); sync(); var pt = document.getElementById("pchToggle"); if (pt) { if (pt.getAttribute("aria-expanded") !== "true") pt.click(); setTimeout(function () { pt.scrollIntoView({ behavior: "smooth", block: "start" }); }, 80); } return; }
    if (v === "@granth") { location.href = "../granthalaya/"; return; }
    var pram = v === "@pram"; if (pram) v = "kundliView";
    root.classList.remove("ah-home");
    var src = document.querySelector('.tab.svc[data-view="' + v + '"]'); if (src) src.click();
    sync(); scrollTo(0, 0);
    if (pram) { var b = document.querySelector('.rtabs [data-rt="pram"]'); if (b) b.click(); else { var f = document.getElementById("ftopic"); if (f) { f.focus(); } } }
  }

  function build() {
    if (document.getElementById("appBar")) return;
    var bar = document.createElement("header");
    bar.id = "appBar"; bar.className = "no-print";
    bar.innerHTML = '<button type="button" class="ab-home" data-go="home" aria-label="होम"><img src="img/logo-round.webp" alt="" class="ab-logo"></button><div class="ab-t"><b>नियति कुंडली</b><small>॥ श्री गणेशाय नमः ॥</small></div>' +
      '<a class="ab-btn" href="../granthalaya/" aria-label="ग्रंथालय">' + svg(IC.book) + "</a>";
    document.body.insertBefore(bar, document.body.firstChild);
    var home = document.createElement("div");
    home.id = "appHome"; home.className = "no-print";
    var main = document.querySelector("main"); (main ? main.parentNode : document.body).insertBefore(home, main || null);
    var nav = document.createElement("nav");
    nav.id = "appTabs"; nav.className = "no-print"; nav.setAttribute("aria-label", "ऐप टैब");
    nav.innerHTML = TABS.map(function (t) { return '<button type="button" data-go="' + t[0] + '">' + svg(t[2]) + "<span>" + t[1] + "</span></button>"; }).join("");
    document.body.appendChild(nav);
    document.addEventListener("click", function (e) {
      var r = e.target.closest("#appHome [data-rec]");
      if (r) { var a = document.querySelectorAll("#saved .chip a")[+r.dataset.rec]; go("kundliView"); if (a) a.click(); return; }
      var b = e.target.closest("#appBar [data-go], #appTabs [data-go], #appHome [data-go]"); if (b) go(b.dataset.go);
    });
    var svc = document.querySelector("nav.tabs.services");
    if (svc) new MutationObserver(sync).observe(svc, { subtree: true, attributes: true, attributeFilter: ["class"] });
    renderHome(); sync(); splash();
    setTimeout(renderHome, 900); // पंचांग-स्क्रिप्ट बाद में लोड हो तो
  }
  function sync() {
    var a = document.querySelector(".tab.svc.active"), v = root.classList.contains("ah-home") ? "home" : a && a.dataset.view;
    document.querySelectorAll("#appTabs [data-go]").forEach(function (b) { b.classList.toggle("on", b.dataset.go === v || (v === "bhutView" && b.dataset.go === "kundliView" && false)); });
  }
  /* होम-स्क्रीन ऐप की storage Safari से अलग होती है — आचार्य लॉगिन न हो तो सीधे पासवर्ड-स्क्रीन (अनुरोध-फ़ॉर्म नहीं) */
  var HASH = "726641d49087d4c9ff612dbc80a9325ad3691e6d1ea4f00e681c08435c7a8b97", SALT = "niyati-jyotish-karyalaya:";
  function sha(t) { return crypto.subtle.digest("SHA-256", new TextEncoder().encode(t)).then(function (b) { return Array.from(new Uint8Array(b)).map(function (x) { return x.toString(16).padStart(2, "0"); }).join(""); }); }
  function lockScreen() {
    if (root.classList.contains("is-acharya") || document.getElementById("ahLock")) return;
    var d = document.createElement("div"); d.id = "ahLock";
    d.innerHTML = MANDALA + '<form class="ahl-box" autocomplete="on"><p class="ahl-inv">॥ श्री गणेशाय नमः ॥</p><div class="ahs-ring"><img src="img/logo-round.webp" alt=""></div><b>नियति कुंडली</b><small>आचार्य श्री का निजी ऐप</small>' +
      '<input type="password" id="ahPw" placeholder="आचार्य पासवर्ड" autocomplete="current-password" required><button type="submit">🔓 खोलें</button><p class="ahl-err" id="ahErr"></p><p class="ahl-n">एक बार पासवर्ड डालने पर यह ऐप इस फ़ोन पर याद रखेगा।</p></form>';
    document.body.appendChild(d);
    d.querySelector("form").addEventListener("submit", function (e) {
      e.preventDefault(); var err = document.getElementById("ahErr"); err.textContent = "जाँच हो रही है…";
      sha(SALT + document.getElementById("ahPw").value.trim()).then(function (h) {
        if (h !== HASH) { err.textContent = "पासवर्ड ग़लत है"; return; }
        try { localStorage.setItem("niyati-acharya", HASH); } catch (x) { }
        root.classList.add("is-acharya"); d.classList.add("out"); setTimeout(function () { d.remove(); }, 500); renderHome(); sync();
      }).catch(function () { err.textContent = "यह ब्राउज़र सुरक्षित लॉगिन नहीं कर सकता"; });
    });
  }
  function start() { build(); setTimeout(lockScreen, 50); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();
