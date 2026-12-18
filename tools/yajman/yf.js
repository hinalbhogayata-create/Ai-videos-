/* yf.js — यजमान विवरण फ़ॉर्म: (१) यजमान को फ़ॉर्म का लिंक WhatsApp पर भेजें, (२) यजमान का भरा विवरण अपने-आप भरें।
 * कुंडली, मुहूर्त पोर्टल और संस्कार पद्धति — तीनों में। विवरण केवल लिंक के # भाग में आता है (सर्वर तक नहीं जाता)। */
(function () {
  "use strict";
  var KEY = "yf_pending";
  // ---- १. लिंक का #yf=… तुरन्त पकड़ें (राउटर से पहले) ----
  var m = /(?:^#|[#&])yf=([A-Za-z0-9_-]+)/.exec(location.hash || "");
  if (m) {
    try { sessionStorage.setItem(KEY, m[1]); } catch (e) { /* */ }
    try { history.replaceState(null, "", location.pathname + location.search); } catch (e) { /* */ }
  }
  // कुंडली: स्थान-नियंत्रक पकड़ें ताकि अक्षांश-देशान्तर सीधे भर सकें
  if (window.PlaceSearch && PlaceSearch.bindPlace && !PlaceSearch.__yf) {
    var bp = PlaceSearch.bindPlace; window.__PSB = {};
    PlaceSearch.bindPlace = function (pre) { var c = bp.apply(this, arguments); window.__PSB[pre] = c; return c; };
    PlaceSearch.__yf = 1;
  }

  var P = location.pathname, PAGE = /\/kundli\//.test(P) ? "k" : /\/muhurat\//.test(P) ? "m" : /sanskar-paddhati/.test(P) ? "s" : "";
  if (!PAGE) return;
  var $ = function (i) { return document.getElementById(i); };
  var ORIGIN = /niyatiweddings|localhost|127\.0\.0\.1/.test(location.host) ? location.origin : "https://niyatiweddings.co.uk";
  var FORM = ORIGIN + "/yajman/?f=";
  var PATH = { k: "/kundli/", m: "/muhurat/", s: "/granthalaya/sanskar-paddhati/" };

  var KD = [["kundli", "🕉️", "जन्म कुंडली · फलादेश · भविष्य"], ["bhut", "◷", "भूतकाल विचार"], ["milan", "💞", "गुण मिलान"], ["prashna", "❓", "प्रश्न कुंडली"]];
  var MT = [["m-grihapravesh", "🏠", "गृहप्रवेश"], ["m-bhoomipujan", "⛏️", "भूमिपूजन / शिलान्यास"], ["m-vyapar", "🏪", "व्यापार / दुकान आरम्भ"], ["m-vahan", "🚗", "वाहन क्रय / पूजा"], ["m-pratishtha", "🛕", "देव प्रतिष्ठा"], ["m-vivah", "💍", "विवाह मुहूर्त"]];
  var SKN = { garbhadhan: "गर्भाधान", pumsavan: "पुंसवन", simant: "सीमन्तोन्नयन (श्रीमंत)", shashthi: "षष्ठी पूजन", sutika: "सूतिका-स्नान", namkaran: "नामकरण", dolarohan: "दोलारोहण (पालना)", dugdhapan: "दुग्धपान", nishkraman: "निष्क्रमण", annaprashan: "अन्नप्राशन", mundan: "चूडाकर्म (मुण्डन)", karnavedh: "कर्णवेध", vidyarambh: "विद्यारम्भ", upanayan: "उपनयन (जनोई)", keshant: "केशान्त", vardhapan: "वर्धापन (जन्मदिन)", markandeya: "मार्कण्डेय पूजन" };
  var EN = { kundli: "Birth chart · predictions · future", bhut: "Past events", milan: "Kundli matching", prashna: "Prashna kundli (a question)", "m-grihapravesh": "Griha Pravesh muhurat", "m-bhoomipujan": "Bhoomi Pujan muhurat", "m-vyapar": "Business opening muhurat", "m-vahan": "Vehicle muhurat", "m-pratishtha": "Deity installation muhurat", "m-vivah": "Wedding muhurat",
    "s-garbhadhan": "Garbhadhana muhurat", "s-pumsavan": "Pumsavana muhurat", "s-simant": "Simantonnayana (Shrimant) muhurat", "s-shashthi": "Shashthi Pujan muhurat", "s-sutika": "Sutika Snan muhurat", "s-namkaran": "Namkaran (naming) muhurat", "s-dolarohan": "Dolarohan (cradle) muhurat", "s-dugdhapan": "Dugdhapan muhurat", "s-nishkraman": "Nishkraman muhurat", "s-annaprashan": "Annaprashan muhurat", "s-mundan": "Mundan muhurat", "s-karnavedh": "Karnavedh (ear piercing) muhurat", "s-vidyarambh": "Vidyarambh muhurat", "s-upanayan": "Upanayan (Janoi) muhurat", "s-keshant": "Keshant muhurat", "s-vardhapan": "Vardhapan (birthday) muhurat", "s-markandeya": "Markandeya Pujan muhurat" };
  var ST = Object.keys(SKN).map(function (k) { return ["s-" + k, "🪔", SKN[k]]; });

  function unlocked() {
    var h = document.documentElement;
    if (h.classList.contains("nlock")) return false;
    if (PAGE === "k") return h.classList.contains("is-acharya") || document.body.classList.contains("is-acharya");
    if (PAGE === "m") return !!$("app") && !$("app").hidden;
    return true;
  }

  // ---- शैली ----
  var css = document.createElement("style");
  css.textContent = ".yf-bar{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:10px auto;max-width:900px;padding:0 10px}" +
    ".yf-b{all:unset;box-sizing:border-box;cursor:pointer;display:inline-flex;align-items:center;gap:6px;padding:10px 16px;border-radius:999px;font:600 15px/1.2 Mukta,system-ui,sans-serif;border:1.5px solid #d9ad3c;background:#fff;color:#7a1520}" +
    ".yf-b.wa{background:linear-gradient(135deg,#25d366,#128c4a);color:#fff;border-color:#128c4a}" +
    ".yf-sh{position:fixed;inset:0;z-index:2147482000;background:rgba(40,10,10,.55);display:flex;align-items:flex-end;justify-content:center}" +
    ".yf-in{background:#fffaf2;width:min(560px,100%);max-height:86vh;overflow:auto;border-radius:20px 20px 0 0;padding:16px 16px calc(18px + env(safe-area-inset-bottom));font:16px/1.5 Mukta,system-ui,sans-serif;color:#3b2a20}" +
    ".yf-in h3{margin:4px 0 4px;color:#7a1520;font-size:19px}.yf-in h4{margin:14px 0 4px;color:#7a1520;font-size:15px}.yf-in p{margin:0 0 8px;color:#7a6050;font-size:14.5px}" +
    ".yf-in .yf-o{all:unset;box-sizing:border-box;cursor:pointer;display:flex;gap:10px;align-items:center;width:100%;padding:11px 12px;margin:6px 0;border-radius:12px;background:#fff;border:1.5px solid #ecd9b4;font-weight:600}" +
    ".yf-in .yf-o.cur{border-color:#25d366;background:#effbf3}.yf-in .yf-o span{font-size:22px}" +
    ".yf-in textarea{width:100%;box-sizing:border-box;min-height:110px;padding:10px;border:1.5px solid #e1cdb2;border-radius:12px;font:inherit}" +
    ".yf-lg{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin:0 0 8px;font-weight:600;color:#7a1520}.yf-lg button{all:unset;cursor:pointer;padding:6px 14px;border-radius:999px;border:1.5px solid #d9ad3c;color:#7a1520;font-weight:600}.yf-lg button.on{background:#7a1520;border-color:#7a1520;color:#fff}" +
    ".yf-x{all:unset;cursor:pointer;float:right;font-size:26px;line-height:1;color:#7a1520;padding:2px 6px}" +
    ".yf-t{position:fixed;left:50%;bottom:22px;transform:translateX(-50%);z-index:2147482500;background:#1f5130;color:#fff;padding:12px 18px;border-radius:14px;font:600 15px/1.4 Mukta,system-ui,sans-serif;box-shadow:0 10px 30px rgba(0,0,0,.25);max-width:92vw;text-align:center}" +
    ".yf-hl{animation:yfHl 2.4s ease}@keyframes yfHl{0%,60%{box-shadow:0 0 0 4px rgba(37,211,102,.55)}100%{box-shadow:none}}";
  document.head.appendChild(css);

  function toast(t, ms) { var e = document.createElement("div"); e.className = "yf-t"; e.textContent = t; document.body.appendChild(e); setTimeout(function () { e.remove(); }, ms || 4200); }
  function sheet(html) {
    var s = document.createElement("div"); s.className = "yf-sh";
    s.innerHTML = '<div class="yf-in"><button type="button" class="yf-x" aria-label="बंद करें">×</button>' + html + "</div>";
    s.addEventListener("click", function (e) { if (e.target === s || e.target.classList.contains("yf-x")) s.remove(); });
    document.body.appendChild(s); return s;
  }

  // ---- २. यजमान को फ़ॉर्म भेजें ----
  function current() {
    if (PAGE === "k") { var a = document.querySelector(".tab.svc.active"), v = a && a.dataset.view; return { kundliView: "kundli", milanView: "milan", prashnaView: "prashna", bhutView: "bhut" }[v] || ""; }
    if (PAGE === "m") { var t = document.querySelector("#typeGrid .tile.sel"); if (!t) return ""; var id = t.dataset.t || t.dataset.pd; return id ? "m-" + id : ""; }
    var h = decodeURIComponent(location.hash.slice(1)).split("/")[0]; return SKN[h] ? "s-" + h : "";
  }
  var LANG = "hi"; try { LANG = localStorage.getItem("yf_send_lang") === "en" ? "en" : "hi"; } catch (e) { /* */ }
  function sendTo(f, name, en) {
    var u = FORM + f + (LANG === "en" ? "&l=en" : "");
    var txt = LANG === "en"
      ? "🙏 Namaste 🙏\nAcharya Shri Hinalbhai Bhogayata — for *" + en + "*, please fill in this short form and send it back on WhatsApp with the green button at the end:\n" + u
      : "🙏 नमस्ते 🙏\nआचार्य श्री हिनलभाई भोगायता — *" + name + "* के लिए कृपया यह छोटा फ़ॉर्म भरें और अन्त में हरा बटन दबाकर WhatsApp पर भेज दें:\n" + u;
    window.open("https://wa.me/?text=" + encodeURIComponent(txt), "_blank");
  }
  function opts(list, cur) {
    return list.map(function (x) { return '<button type="button" class="yf-o' + (x[0] === cur ? " cur" : "") + '" data-f="' + x[0] + '" data-n="' + x[2] + '" data-e="' + (EN[x[0]] || x[2]) + '"><span>' + x[1] + "</span>" + x[2] + (x[0] === cur ? " <small>· अभी खुला</small>" : "") + "</button>"; }).join("");
  }
  function openSend() {
    var cur = current(), h = "<h3>📲 यजमान को फ़ॉर्म भेजें</h3><div class='yf-lg'>फ़ॉर्म की भाषा · Form language: <button type='button' data-l='hi'>हिंदी</button><button type='button' data-l='en'>English</button></div><p>जिस कार्य का विवरण चाहिए वह चुनें — WhatsApp खुलेगा, यजमान चुनकर भेज दें। यजमान फ़ॉर्म भरकर आपको WhatsApp पर लौटाएँगे; उस संदेश के लिंक से सब अपने-आप भर जाएगा।</p>";
    var all = PAGE === "k" ? [["ज्योतिष", KD], ["मुहूर्त", MT]] : PAGE === "m" ? [["मुहूर्त", MT], ["ज्योतिष", KD]] : [["संस्कार मुहूर्त", ST], ["मुहूर्त", MT]];
    if (cur) { var f = [].concat(KD, MT, ST).filter(function (x) { return x[0] === cur; })[0]; if (f) h += "<h4>अभी खुला कार्य</h4>" + opts([f], cur); }
    all.forEach(function (g) { h += "<h4>" + g[0] + "</h4>" + opts(g[1].filter(function (x) { return x[0] !== cur; }), cur); });
    var s = sheet(h);
    var lg = function () { s.querySelectorAll(".yf-lg button").forEach(function (b) { b.classList.toggle("on", b.dataset.l === LANG); }); };
    s.querySelectorAll(".yf-lg button").forEach(function (b) { b.addEventListener("click", function () { LANG = b.dataset.l; try { localStorage.setItem("yf_send_lang", LANG); } catch (e) { /* */ } lg(); }); }); lg();
    s.querySelectorAll(".yf-o").forEach(function (b) { b.addEventListener("click", function () { sendTo(b.dataset.f, b.dataset.n, b.dataset.e); s.remove(); }); });
  }

  // ---- ३. आया हुआ विवरण भरें ----
  function dec(c) {
    try { c = c.replace(/-/g, "+").replace(/_/g, "/"); while (c.length % 4) c += "="; var b = atob(c), u = new Uint8Array(b.length); for (var i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); var d = JSON.parse(new TextDecoder().decode(u)); return d && d.v === 1 ? d : null; }
    catch (e) { return null; }
  }
  function openPaste() {
    var s = sheet('<h3>📥 यजमान का भरा विवरण भरें</h3><p>यजमान का WhatsApp संदेश पूरा कॉपी करके नीचे चिपकाएँ (या संदेश में दिया लिंक सीधे दबाएँ)।</p><textarea id="yfTa" placeholder="यहाँ चिपकाएँ…"></textarea><button type="button" class="yf-b wa" id="yfGo" style="margin-top:10px;width:100%;justify-content:center">✅ विवरण भरें</button><p id="yfEr" style="color:#b3261e;margin-top:8px"></p>');
    s.querySelector("#yfGo").addEventListener("click", function () {
      var t = s.querySelector("#yfTa").value, mm = /yf=([A-Za-z0-9_-]+)/.exec(t), d = mm && dec(mm[1]);
      if (!d) { s.querySelector("#yfEr").textContent = "⚠️ इस संदेश में फ़ॉर्म का लिंक नहीं मिला। पूरा संदेश (लिंक सहित) चिपकाएँ।"; return; }
      s.remove(); apply(d, mm[1]);
    });
  }

  var dmy = function (x) { return x ? x.split("-").reverse().join("-") : ""; };
  function setV(id, val, ev) { var e = $(id); if (!e || val == null || val === "") return; e.value = val; e.dispatchEvent(new Event(ev || "change", { bubbles: true })); }
  function offMin(date, time, tz) {
    try { var a = (date || "2000-01-01").split("-").map(Number), t = (time || "12:00").split(":").map(Number); return window.Astro && Astro.offsetForLocal ? Astro.offsetForLocal(a[0], a[1], a[2], t[0], t[1], tz) : 0; }
    catch (e) { return 0; }
  }
  function kPlace(pre, pl, date, time) {
    if (!pl) return;
    var c = window.__PSB && window.__PSB[pre];
    if (pl.lat == null) { setV(pre + "place", pl.n, "input"); return; }
    if (c && c.load) c.load({ place: pl.n, lat: pl.lat, lon: pl.lon, tzOffsetMin: offMin(date, time, pl.tz), tzName: pl.tz });
    else { $(pre + "place").value = pl.n; $(pre + "lat").value = pl.lat; $(pre + "lon").value = pl.lon; $(pre + "tzName").value = pl.tz; $(pre + "tz").value = offMin(date, time, pl.tz) / 60; }
  }
  function kPerson(pre, p, nameId) {
    if (!p) return;
    setV(nameId || pre + "name", p.n, "input");
    if (p.g) setV(pre + "gender", p.g);
    setV(pre + "dob", p.d); setV(pre + "tob", p.t);
    kPlace(pre, p.pl, p.d, p.t);
  }
  function tab(view) { var b = document.querySelector('.tab.svc[data-view="' + view + '"]'); if (b) b.click(); }
  function focus(el) { if (!el) return; el.scrollIntoView({ behavior: "smooth", block: "start" }); el.classList.remove("yf-hl"); void el.offsetWidth; el.classList.add("yf-hl"); }
  function who(d) { var p = d.p1 || {}; return p.n || d.yn || (d.p2 && d.p2.n) || "यजमान"; }

  function apply(d, code) {
    var want = d.k === "m" ? "m" : d.k === "s" ? "s" : "k";
    if (want !== PAGE) { location.href = PATH[want] + "#yf=" + code; return; }
    try {
      if (PAGE === "k") applyK(d); else if (PAGE === "m") applyM(d); else applyS(d);
      toast("✅ " + who(d) + " का विवरण भर दिया — एक बार जाँचकर बटन दबाएँ।", 5000);
    } catch (e) { toast("⚠️ विवरण भरने में समस्या: " + e.message, 6000); }
  }
  function applyK(d) {
    if (d.k === "kundli") { tab("kundliView"); kPerson("", d.p1); focus($("formCard")); }
    else if (d.k === "bhut") { tab("bhutView"); kPerson("u_", d.p1); focus($("bhutForm")); }
    else if (d.k === "milan") { tab("milanView"); kPerson("b_", d.p1); kPerson("g_", d.p2); focus($("milanForm")); }
    else if (d.k === "prashna") {
      tab("prashnaView");
      setV("q_text", d.qq, "input"); setV("q_name", d.yn, "input");
      setV("q_dob", d.qd, "input"); setV("q_tob", d.qt, "input"); setV("q_dob", d.qd); setV("q_tob", d.qt);
      var pl = d.qp;
      if (pl && pl.lat != null) kPlace("q_", { n: pl.n, lat: pl.lat, lon: pl.lon, tz: pl.tz || d.qz }, d.qd, d.qt);
      else if (pl) { setV("q_place", pl.n, "input"); if (d.qz && $("q_tzName")) { $("q_tzName").value = d.qz; $("q_tz").value = offMin(d.qd, d.qt, d.qz) / 60; } }
      focus($("prashnaForm"));
    }
  }
  function mPlace(pre, pl) {
    if (!pl || !$(pre + "Place")) return;
    var inp = $(pre + "Place"); inp.value = pl.n; inp.dataset.picked = pl.n;
    if (pl.lat != null) { $(pre + "Lat").value = (+pl.lat).toFixed(4); $(pre + "Lon").value = (+pl.lon).toFixed(4); $(pre + "Zone").value = pl.tz || ""; }
    var co = $(pre + "Co"); if (co) co.textContent = pl.lat != null ? "✅ " + pl.n : "";
    inp.dispatchEvent(new Event("change", { bubbles: true }));
  }
  function mPerson(pre, p) {
    if (!p) return;
    setV(pre + "Name", p.n); setV(pre + "Date", p.d); setV(pre + "Time", p.t); mPlace(pre, p.pl);
  }
  function applyM(d) {
    var tb = document.querySelector('.mtabs [data-tab="tabMuhurat"]'); if (tb) tb.click();
    var t = d.t || "";
    if (t === "pratishtha") {
      var pt = document.querySelector('#typeGrid [data-pd="pratishtha"]'); if (pt) pt.click();
      mPlace("c", d.cp); focus($("mOut")); return;
    }
    var tile = document.querySelector('#typeGrid .tile[data-t="' + t + '"]'); if (tile) tile.click();
    mPlace("c", d.cp);
    if (d.tr) setV("mTrad", d.tr);
    var op = document.querySelector("#personsBox details.optp"); if (op && (d.p1 || d.p2)) op.open = true;
    mPerson("a", d.p1);
    if (d.p2) { var two = $("twoP"); if (two && !two.checked) { two.checked = true; two.dispatchEvent(new Event("change", { bubbles: true })); } mPerson("b", d.p2); }
    if (d.fr && d.to && $("ownRange")) { $("ownRange").checked = true; $("ownRange").dispatchEvent(new Event("change", { bubbles: true })); setV("mFrom", d.fr); setV("mTo", d.to); }
    focus($("s2") || $("typeGrid"));
  }
  function applyS(d) {
    var t = d.t || "";
    if (location.hash.slice(1).split("/")[0] !== t) location.hash = "#" + t + "/mu";
    setTimeout(function () {
      var b = document.querySelector('#v-' + t + ' .tabs button[data-p="mu"]'); if (b) b.click();
      if (window.__SKF) window.__SKF(d);
      focus($("mform"));
    }, 120);
  }

  // ---- बटन जोड़ें, लंबित विवरण भरें ----
  function bar() {
    var b = document.createElement("div"); b.className = "yf-bar";
    b.innerHTML = '<button type="button" class="yf-b wa" data-a="s">📲 यजमान को फ़ॉर्म भेजें</button><button type="button" class="yf-b" data-a="p">📥 यजमान का विवरण भरें</button>';
    b.querySelector('[data-a="s"]').addEventListener("click", openSend);
    b.querySelector('[data-a="p"]').addEventListener("click", openPaste);
    return b;
  }
  function mount() {
    if (document.querySelector(".yf-bar")) return;
    if (PAGE === "k") { var n = document.querySelector("nav.tabs.services"); if (n) { var x = bar(); x.classList.add("only-acharya", "no-print"); n.insertAdjacentElement("afterend", x); } }
    else if (PAGE === "m") { var s1 = $("s1"); if (s1) s1.insertAdjacentElement("beforebegin", bar()); }
    else { var mf = $("mform"); if (mf) mf.insertAdjacentElement("afterbegin", bar()); }
  }
  function pending() {
    var c = null; try { c = sessionStorage.getItem(KEY); } catch (e) { /* */ }
    if (!c) return;
    if (!unlocked()) { setTimeout(pending, 800); return; }
    try { sessionStorage.removeItem(KEY); } catch (e) { /* */ }
    var d = dec(c); if (!d) { toast("⚠️ फ़ॉर्म का लिंक पढ़ा नहीं जा सका।"); return; }
    setTimeout(function () { apply(d, c); }, 300);
  }
  function start() { mount(); pending(); }
  if (document.readyState === "complete") setTimeout(start, 50); else window.addEventListener("load", function () { setTimeout(start, 50); });
  window.addEventListener("hashchange", function () {
    var mm = /(?:^#|[#&])yf=([A-Za-z0-9_-]+)/.exec(location.hash || ""); if (!mm) return;
    try { sessionStorage.setItem(KEY, mm[1]); history.replaceState(null, "", location.pathname + location.search); } catch (e) { /* */ }
    pending();
  });
  window.YF = { openSend: openSend, openPaste: openPaste, apply: apply, dec: dec };
})();
