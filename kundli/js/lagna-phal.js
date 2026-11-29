/*
 * lagna-phal.js — लग्नानुसार ग्रह-भाव फल
 * आधार: “भृगुसंहिता फलित-दर्पण (फलित-प्रकाश)” — पं. राजेश दीक्षित, देहाती पुस्तक भण्डार, दिल्ली
 * (द्वितीय खण्ड: बारह लग्नों में प्रत्येक ग्रह के बारह भावों का फल)।
 * यहाँ पाठ ग्रंथ के फल का स्वयं लिखा संक्षिप्त भावार्थ है — शब्दशः प्रति नहीं; पृष्ठ-संख्या सन्दर्भ हेतु।
 * DATA[lagna 0–11][planet][house 1–12] = [हिन्दी, English, पृष्ठ]
 */
(function (root) {
  "use strict";
  const J = root.Jyotish;
  const DATA = root.LAGNA_PHAL_DATA || {};

  function analyze(r) {
    const L = J.L, G = J.GRAHA, ORD = J.ORD, P = r.planets;
    const D = DATA[r.lagnaSign];
    if (!D) return null;
    const order = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"];
    const items = [];
    for (const p of order) {
      const e = D[p] && D[p][P[p].house];
      if (!e) continue;
      const own = r.houses.filter((h) => h.lord === p).map((h) => h.h);
      const dk = P[p].dignity && P[p].dignity.key;
      items.push({
        title: L(`${J.RASHI[r.lagnaSign]} लग्न — ${G[p]} ${ORD(P[p].house)} भाव में (${J.RASHI[P[p].sign]})`, `${J.RASHI[r.lagnaSign]} Lagna — ${G[p]} in the ${ORD(P[p].house)} house (${J.RASHI[P[p].sign]})`),
        text: `${L(e[0], e[1])}${own.length ? `<div class="note" style="margin-top:6px">${L(`${G[p]} इस लग्न में ${own.map(ORD).join(", ")} भाव का स्वामी है।`, `${G[p]} lords the ${own.map(ORD).join(", ")} house(s) for this Lagna.`)} ${L("पृष्ठ", "Page")} ${e[2]}</div>` : `<div class="note" style="margin-top:6px">${L("पृष्ठ", "Page")} ${e[2]}</div>`}`,
        good: !(["debil"].includes(dk) || [6, 8, 12].includes(P[p].house)),
      });
    }
    if (!items.length) return null;
    return {
      granth: L("भृगुसंहिता फलित-दर्पण (लग्नानुसार)", "Bhrigu Samhita Phalit-Darpan (by Lagna)"),
      author: L("पं. राजेश दीक्षित · देहाती पुस्तक भण्डार, दिल्ली", "Pt. Rajesh Dikshit · Dehati Pustak Bhandar, Delhi"),
      note: L("इस ग्रंथ में बारह लग्नों के लिए प्रत्येक ग्रह का हर भाव में अलग फल दिया है — ग्रह किस भाव का स्वामी है और उसकी दृष्टि किन भावों पर है, यह सब आपकी लग्न के अनुसार। यहाँ आपकी लग्न का फल, ग्रंथ के भावार्थ रूप में।", "This text gives, for each of the twelve Lagnas, the result of every planet in every house — taking into account which houses the planet rules and aspects for that Lagna. Shown here for your Lagna, as a summary of the text."),
      items,
    };
  }
  root.LagnaPhal = { analyze };
})(typeof window !== "undefined" ? window : globalThis);
