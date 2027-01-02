/* प्रमाण-फलादेश टैब — विषय चुनें, केवल उसी विषय के लागू मूल श्लोक */
(function () {
  "use strict";
  const DN = (s) => String(s).replace(/\d/g, (d) => "०१२३४५६७८९"[d]);
  const RASHI = ["मेष", "वृषभ", "मिथुन", "कर्क", "सिंह", "कन्या", "तुला", "वृश्चिक", "धनु", "मकर", "कुम्भ", "मीन"];
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const TAG = { 1: ["शुभ", "pg"], 0: ["सावधानी", "pb"], 2: ["विचारणीय", "pm"] };
  const AYU7 = ["एवं बहुविधा विद्वन्नायुर्योगाः प्रकीर्तिताः।", "एषु यो बलवांस्तस्याऽनुसारादायुरादिशेत्‌॥ ७॥"];

  function verse(it) {
    const [tl, tc] = it.kind === "rule" ? TAG[it.g] : ["भावेश-स्थिति", "pl"];
    return `<article class="pv ${tc}">
      <div class="pv-h"><span class="pv-tag">${tl}</span><span class="pv-n">${esc(it.n)}</span></div>
      <blockquote class="pv-sh">${(it.t.map(esc).join("<br>") + (it.kind === "rule" ? "" : ` ॥ ${DN(it.v)}॥`)).replace(/\s*॥\s*([०-९–]+)\s*॥/g, '<span class="pv-no">॥&nbsp;$1&nbsp;॥</span>')}</blockquote>
      <div class="pv-ref">— ${esc(it.src)}, श्लोक ${DN(it.v)}${it.fix ? ` <span class="pv-fix" title="मुद्रित पाठ में स्पष्ट टंकण-दोष सुधारा">पाठ-शुद्धि: ${esc(it.fix)}</span>` : ""}</div>
    </article>`;
  }

  function bhavaCard(r, b) {
    const Pr = window.Pramana, H = r.houses[b.h - 1];
    const occ = H.occupants.map((p) => Pr.GN[p]).join(", ") || "कोई ग्रह नहीं";
    const good = b.items.filter((i) => i.kind === "rule" && i.g === 1).length, bad = b.items.filter((i) => i.kind === "rule" && i.g === 0).length;
    return `<section class="card pb-card">
      <header class="pb-head">
        <div class="pb-no">${DN(b.h)}</div>
        <div><h3>${Pr.ORDN[b.h]} भाव <small>(${Pr.BH[b.h]})</small></h3>
        <p>राशि ${RASHI[H.sign]} · भावेश <b>${Pr.GN[b.lord]}</b> ${Pr.ORDN[b.at]} भाव में · स्थित: ${occ}</p></div>
        <div class="pb-cnt"><span class="g">${DN(good)} शुभ</span><span class="b">${DN(bad)} सावधानी</span></div>
      </header>
      ${b.items.map(verse).join("")}
    </section>`;
  }

  function body(r, id) {
    const Pr = window.Pramana, o = Pr.topic(r, id);
    let h = o.bhavas.map((b) => bhavaCard(r, b)).join("");
    if (o.topic.id === "ayu" || o.topic.id === "health") h += `<section class="card pb-note"><h4>आयु-विचार का नियम</h4><blockquote class="pv-sh">${AYU7.join("<br>")}</blockquote>
      <div class="pv-ref">— बृहत्पाराशरहोराशास्त्र — आयुर्भावफलाध्याय, श्लोक ७</div>
      <p class="note">अनेक आयु-योगों में जो बलवान् हो उसी के अनुसार निर्णय — यहाँ मृत्यु की कोई तिथि नहीं बताई जाती; अन्तिम निर्णय आचार्य का।</p></section>`;
    return h;
  }

  function html(r, topicId) {
    const Pr = window.Pramana;
    if (!Pr) return "";
    const id = Pr.TOPICS.some((t) => t.id === topicId) ? topicId : "all";
    return `<section class="card pram-intro">
      <h2>📜 प्रमाण-फलादेश <span class="src">बृहत्पाराशरहोराशास्त्र के मूल श्लोक</span></h2>
      <p class="note">“सम्पूर्ण” में बारहों भाव; कोई विषय चुनें तो केवल उसी के भाव। हर श्लोक तभी दिखाया गया है जब उसका योग <b>इसी कुंडली</b> में बनता है; निष्कर्ष केवल कुछ शब्दों में, अर्थ का विस्तार आचार्य करें।</p>
      <div class="ptopics" role="tablist">${Pr.TOPICS.map((t) => `<button type="button" data-ptopic="${t.id}" class="${t.id === id ? "on" : ""}"><span class="pt-b">${t.id === "all" ? "१–१२" : DN(t.b.join("·"))}</span>${t.t}</button>`).join("")}</div>
    </section>
    <div class="pram-body" data-ptopic-body="${id}">${body(r, id)}</div>
    <section class="card pb-note"><h4>बलाबल का नियम</h4><blockquote class="pv-sh">विभिन्नयोस्तु फलयोर्द्वयोः प्राप्तिर्भवेद्‌ध्रुवम्‌।<br>ग्रहे पूर्णबले पुर्णमर्धमर्धबले फलम्‌॥ १४७॥<br>पादं हीनबले खेटे ज्ञेयमित्थं बुधैरिति।</blockquote>
      <div class="pv-ref">— बृहत्पाराशरहोराशास्त्र — भावेशफलाध्याय, श्लोक १४७–१४८</div></section>`;
  }

  function bind(rep, r) {
    if (rep._pramH) rep.removeEventListener("click", rep._pramH);
    rep._pramH = (e) => {
      const b = e.target.closest("[data-ptopic]");
      if (!b) return;
      const box = rep.querySelector(".pram-body");
      if (!box) return;
      rep.querySelectorAll("[data-ptopic]").forEach((x) => x.classList.toggle("on", x === b));
      box.innerHTML = body(r, b.dataset.ptopic);
      box.dataset.ptopicBody = b.dataset.ptopic;
      try { localStorage.setItem("kundli-ptopic", b.dataset.ptopic); } catch (_) { }
    };
    rep.addEventListener("click", rep._pramH);
  }

  window.PramanaUI = { html, bind };
})();
