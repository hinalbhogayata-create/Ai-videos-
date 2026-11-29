/* home.js — मुख्य पृष्ठ: सेवा-कार्ड, मेनू की सक्रिय कड़ी */
(function () {
  "use strict";
  const isAch = () => document.documentElement.classList.contains("is-acharya");
  const L = (hi, en) => (window.I18N && window.I18N.lang === "en" ? en : hi);
  const go = (el) => el && el.scrollIntoView({ behavior: "smooth", block: "start" });

  for (const c of document.querySelectorAll(".sv-card")) {
    c.addEventListener("click", () => {
      const svc = c.dataset.svc, topic = L(c.dataset.topicHi, c.dataset.topicEn);
      if (isAch()) {
        const tab = document.querySelector(`.tab.svc[data-view="${svc}View"]`);
        if (tab) tab.click();
        go(document.getElementById("tools"));
        return;
      }
      const r = document.querySelector(`#reqForm input[name="rsvc"][value="${svc === "prashna" ? "prashna" : svc}"]`);
      if (r) { r.checked = true; r.dispatchEvent(new Event("change")); }
      const msg = document.getElementById("r_msg");
      if (msg) {
        const pre = L("विषय: ", "Topic: ");
        const rest = msg.value.replace(/^(विषय|Topic): [^\n]*\n?/, "");
        msg.value = `${pre}${topic}\n${rest}`.trim() + "\n";
      }
      go(document.getElementById("requestView"));
      setTimeout(() => { const n = document.getElementById("r_name"); if (n) n.focus({ preventScroll: true }); }, 700);
    });
  }

  // नित्य पंचांग — केवल बटन दबाने पर खुले
  const pchBtn = document.getElementById("pchToggle"), pchSlot = document.getElementById("panchangSlot");
  const pchSet = (open) => { if (!pchBtn || !pchSlot) return; pchSlot.hidden = !open; pchBtn.setAttribute("aria-expanded", String(open)); pchBtn.classList.toggle("open", open); };
  if (pchBtn) pchBtn.addEventListener("click", () => pchSet(pchSlot.hidden));
  for (const a of document.querySelectorAll('a[href="#panchang"]')) a.addEventListener("click", (e) => { e.preventDefault(); pchSet(true); setTimeout(() => document.getElementById("panchang").scrollIntoView({ behavior: "smooth", block: "start" }), 30); });
  if (location.hash === "#panchang") pchSet(true);
  // परिचय — केवल “परिचय” दबाने पर
  const abBtn = document.getElementById("aboutToggle"), abSec = document.getElementById("about");
  const abSet = (open) => { if (!abBtn || !abSec) return; abSec.hidden = !open; abBtn.setAttribute("aria-expanded", String(open)); abBtn.classList.toggle("open", open); };
  if (abBtn) abBtn.addEventListener("click", () => abSet(abSec.hidden));
  for (const a of document.querySelectorAll('a[href="#about"]')) a.addEventListener("click", (e) => { e.preventDefault(); abSet(true); setTimeout(() => abSec.scrollIntoView({ behavior: "smooth", block: "start" }), 30); });
  if (location.hash === "#about") abSet(true);

  // मेनू: जिस खंड पर हैं उसकी कड़ी सक्रिय
  const links = [...document.querySelectorAll(".sh-links .sh-link")];
  const ids = ["home", "about", "services", "requestView", "tools", "panchang", "contact"];
  const mark = () => {
    let cur = "home";
    for (const id of ids) { const el = document.getElementById(id); if (el && el.offsetParent !== null && el.getBoundingClientRect().top < 160) cur = id; }
    for (const a of links) a.classList.toggle("on", (a.getAttribute("href") || "#home") === "#" + cur || (cur === "home" && a.id === "homeBtn"));
  };
  addEventListener("scroll", mark, { passive: true });
  mark();
})();
