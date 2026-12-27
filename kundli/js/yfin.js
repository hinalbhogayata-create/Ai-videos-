/* yfin.js — मुहूर्त (पोर्टल के अंदर): यजमान का लौटा फ़ॉर्म (WhatsApp संदेश) पोर्टल-ऐप के अंदर ही खोलें।
   iPhone पर WhatsApp का लिंक हमेशा Safari में खुलता है (होम-स्क्रीन ऐप में नहीं) — इसलिए संदेश कॉपी करें, यहाँ बटन दबाएँ। */
(function () {
  "use strict";
  var PATH = { m: "/muhurat/", s: "/granthalaya/sanskar-paddhati/", k: "/kundli/", n: "/namkaran/" };
  var RX = /(\/(?:muhurat|kundli|namkaran|granthalaya\/sanskar-paddhati)\/)?#yf=([A-Za-z0-9_-]+)/;
  function dec(c) { try { c = c.replace(/-/g, "+").replace(/_/g, "/"); while (c.length % 4) c += "="; var b = atob(c), u = new Uint8Array(b.length); for (var i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); var d = JSON.parse(new TextDecoder().decode(u)); return d && d.v === 1 ? d : null; } catch (e) { return null; } }
  function go(t, er) {
    var m = RX.exec(t || ""), d = m && dec(m[2]);
    if (!d) { er.textContent = "⚠️ इसमें यजमान के फ़ॉर्म का लिंक नहीं मिला। WhatsApp में पूरा संदेश (लिंक सहित) कॉपी करें।"; return false; }
    var to = d.k === "s" && d.t === "namkaran" && /\/namkaran\//.test(location.pathname) ? "n" : d.k === "m" ? "m" : d.k === "s" ? "s" : "k";
    if (PATH[to] === location.pathname) { location.hash = "yf=" + m[2]; return true; }
    location.href = PATH[to] + "#yf=" + m[2]; return true;
  }
  function ui() {
    var host = document.getElementById("tabMuhurat"), ln = document.getElementById("lkN");
    if (!host && ln && /\/namkaran\//.test(location.pathname)) host = ln.closest(".card") || ln.parentNode;
    if (!host || document.getElementById("yfIn")) return;
    var w = document.createElement("div"); w.id = "yfIn";
    w.innerHTML = '<style>#yfIn{margin:0 0 1rem;padding:12px 14px;border-radius:16px;background:#eef8ee;border:1.5px solid #6fae6f;color:#1b3d1b;font:500 15px/1.45 Mukta,"Noto Sans Devanagari",sans-serif}#yfIn b{display:block;font-size:16.5px;color:#1b5e20}#yfIn .r{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}#yfIn button{border:0;border-radius:999px;padding:9px 16px;font:700 15px Mukta,sans-serif;cursor:pointer;background:#2e7d32;color:#fff}#yfIn button.l{background:#fff;color:#1b5e20;border:1px solid #6fae6f}#yfIn textarea{display:none;width:100%;min-height:90px;margin-top:8px;border-radius:10px;border:1px solid #9cc79c;padding:8px;font:15px Mukta,sans-serif;box-sizing:border-box}#yfIn.p textarea{display:block}#yfIn .e{color:#b3261e;margin:6px 0 0;font-size:14px}</style>' +
      '<b>👤 यजमान का फ़ॉर्म</b><span>📲 फ़ॉर्म भेजें → यजमान भरकर WhatsApp पर लौटाएँगे → उस संदेश को दबाकर रखें, <i>Copy</i> करें → 📋 बटन दबाएँ। विवरण यहीं भर जाएगा।</span>' +
      '<div class="r"><button type="button" id="yfInB">📋 कॉपी किया संदेश खोलें</button><button type="button" class="l" id="yfInP">✍️ स्वयं चिपकाएँ</button></div><textarea id="yfInT" placeholder="यहाँ यजमान का पूरा संदेश चिपकाएँ…"></textarea><p class="e" id="yfInE"></p>';
    host.insertBefore(w, host.firstChild);
    var er = w.querySelector("#yfInE"), ta = w.querySelector("#yfInT");
    w.querySelector("#yfInB").onclick = function () {
      er.textContent = "";
      if (w.classList.contains("p") && ta.value.trim()) { go(ta.value, er); return; }
      if (navigator.clipboard && navigator.clipboard.readText) navigator.clipboard.readText().then(function (t) { if (!go(t, er)) { w.classList.add("p"); } }).catch(function () { w.classList.add("p"); er.textContent = "नीचे संदेश चिपकाएँ (दबाकर रखें → Paste), फिर ऊपर का बटन दबाएँ।"; ta.focus(); });
      else { w.classList.add("p"); ta.focus(); }
    };
    w.querySelector("#yfInP").onclick = function () { w.classList.add("p"); er.textContent = ""; ta.focus(); };
    ta.addEventListener("input", function () { if (RX.test(ta.value)) go(ta.value, er); });
    // पुरानी yf-bar के दोनों बटन इसी डिब्बे में: "फ़ॉर्म भेजें" यहाँ आए, "विवरण भरें" (वही काम) हटे
    var n = 0; (function mv() { var bar = document.querySelector(".yf-bar"); if (!bar) { if (n++ < 40) setTimeout(mv, 150); return; }
      var sb = bar.querySelector('[data-a="s"]'), row = w.querySelector(".r"); if (sb) { sb.className = "l"; sb.style.cssText = ""; row.insertBefore(sb, row.firstChild); }
      bar.style.display = "none"; })();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", ui); else ui();
})();
