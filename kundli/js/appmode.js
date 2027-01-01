/* ऐप-मोड — होम-स्क्रीन से खुलने पर (या ?app=1) कुंडली एक सधे हुए मोबाइल ऐप की तरह: ऊपर ऐप-बार, नीचे टैब-पट्टी */
(function () {
  "use strict";
  var root = document.documentElement;
  var q = /[?&]app=1\b/.test(location.search);
  var standalone = (window.matchMedia && matchMedia("(display-mode: standalone)").matches) || navigator.standalone === true;
  try { if (q) localStorage.setItem("kundli-app", "1"); } catch (e) { }
  var want = q || standalone || (function () { try { return localStorage.getItem("kundli-app") === "1" && standalone; } catch (e) { return false; } })();
  if (!want) return;
  root.classList.add("app-mode");

  var TABS = [
    ["kundliView", "जन्म कुंडली", '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 3l18 18M21 3L3 21"/><path d="M12 3l9 9-9 9-9-9z"/>'],
    ["prashnaView", "प्रश्न", '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.6 2.2c-.8.4-1.1 1-1.1 1.8"/><circle cx="12" cy="17" r=".8" fill="currentColor"/>'],
    ["milanView", "गुण मिलान", '<circle cx="9" cy="14.5" r="5"/><circle cx="15" cy="14.5" r="5"/><path d="M15 9.5l-1.6-2.2h3.2z"/>'],
    ["muhurtaView", "मुहूर्त", '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/><circle cx="12" cy="15.5" r="1.6"/>'],
    ["bhutView", "भूतकाल", '<path d="M7 3h10M7 21h10"/><path d="M8 3c0 4.5 8 5 8 9s-8 4.5-8 9"/><path d="M16 3c0 4.5-8 5-8 9s8 4.5 8 9"/>'],
  ];
  function svg(p) { return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + p + "</svg>"; }

  function build() {
    if (document.getElementById("appBar")) return;
    var bar = document.createElement("header");
    bar.id = "appBar"; bar.className = "no-print";
    bar.innerHTML = '<img src="img/logo-round.webp" alt="" class="ab-logo"><div class="ab-t"><b>नियति कुंडली</b><small>॥ श्री गणेशाय नमः ॥</small></div>' +
      '<a class="ab-btn" href="../granthalaya/" aria-label="ग्रंथालय">' + svg('<path d="M4 19V5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M8 7h7M8 11h7"/>') + "</a>";
    document.body.insertBefore(bar, document.body.firstChild);
    var nav = document.createElement("nav");
    nav.id = "appTabs"; nav.className = "no-print"; nav.setAttribute("aria-label", "ऐप टैब");
    nav.innerHTML = TABS.map(function (t) { return '<button type="button" data-av="' + t[0] + '">' + svg(t[2]) + "<span>" + t[1] + "</span></button>"; }).join("");
    document.body.appendChild(nav);
    nav.addEventListener("click", function (e) {
      var b = e.target.closest("[data-av]"); if (!b) return;
      var src = document.querySelector('.tab.svc[data-view="' + b.dataset.av + '"]');
      if (src) src.click();
      sync(); window.scrollTo({ top: 0, behavior: "smooth" });
    });
    var svc = document.querySelector("nav.tabs.services");
    if (svc) new MutationObserver(sync).observe(svc, { subtree: true, attributes: true, attributeFilter: ["class"] });
    sync();
  }
  function sync() {
    var a = document.querySelector(".tab.svc.active"), v = a && a.dataset.view;
    document.querySelectorAll("#appTabs [data-av]").forEach(function (b) { b.classList.toggle("on", b.dataset.av === v); });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", build); else build();
})();
