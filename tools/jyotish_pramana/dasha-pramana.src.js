/* दशा-प्रमाण — बृहत्पाराशरहोराशास्त्र अ.४७ (दशाफलाध्याय) के मूल श्लोक; केवल वही जिनकी शर्त इस कुंडली में बनती है।
   पाठ: sa.wikisource (केवल स्पष्ट टंकण-दोष सुधारे)। निष्कर्ष कुछ शब्दों में; पूरा अर्थ नहीं लिखा। */
(function () {
  "use strict";
  const V = /*V47*/null;
  const VAD = /*VAD*/null;
  const SRC = "बृहत्पाराशरहोराशास्त्र, अ.४७ दशाफलाध्याय";
  const KT11 = [1, 4, 5, 7, 9, 10, 11], DUS = [6, 8, 12];
  // [ग्रह, श्लोक-सूची, शर्त(x,p), निष्कर्ष, शुभ1/अशुभ0/मिश्र2]
  const R = [
    ["Sun", ["7", "8", "11"], (x, p) => (x.own(p) || x.ex(p) || x.in(p, KT11)) && !x.weak(p), "बली सूर्य — सुख, धन, राज-सम्मान", 1],
    ["Sun", ["9"], (x, p) => x.with(p, x.L(5)), "पञ्चमेश से युति — पुत्र-लाभ", 1],
    ["Sun", ["10a"], (x, p) => x.with(p, x.L(2)), "धनेश से सम्बन्ध — ऐश्वर्य", 1],
    ["Sun", ["10b"], (x, p) => x.with(p, x.L(4)), "चतुर्थेश से सम्बन्ध — वाहन-लाभ", 1],
    ["Sun", ["12", "13", "14", "15"], (x, p) => x.deb(p) || x.in(p, DUS) || x.weak(p) || x.withMal(p) || DUS.some((h) => x.with(p, x.L(h))), "दुर्बल/दुःस्थ सूर्य — पीड़ा, धन-हानि, राज-कोप", 0],
    ["Moon", ["17", "18", "19", "20"], (x, p) => (x.own(p) || x.ex(p) || x.in(p, KT11)) && x.moonBen && !x.weak(p), "बली चन्द्र — ऐश्वर्य, सौभाग्य, गृह-सुख", 1],
    ["Moon", ["21b", "22"], (x, p) => x.hs(p) === 2 && (x.ex(p) || x.own(p)), "धन-भाव में उच्च/स्वगृही चन्द्र — अनेक धन-लाभ", 1],
    ["Moon", ["23a"], (x, p) => x.deb(p) || !x.moonBen, "नीच या क्षीण चन्द्र — धन-हानि", 0],
    ["Moon", ["23b"], (x, p) => x.hs(p) === 3 && x.strong(p), "तृतीय में बली चन्द्र — कहीं सुख, कहीं धन", 2],
    ["Moon", ["24"], (x, p) => x.weak(p) && x.withMal(p), "दुर्बल, पापयुक्त चन्द्र — देह-जड़ता, मनोरोग", 0],
    ["Moon", ["25", "26"], (x, p) => x.in(p, DUS), "६/८/१२ में चन्द्र — मनोदुःख, मातृ-क्लेश", 0],
    ["Mars", ["28", "29", "30"], (x, p) => (x.ex(p) || x.own(p) || x.in(p, [1, 4, 5, 7, 9, 10, 11, 2])) && !x.weak(p), "बली मंगल — राज्य, भूमि, धन-लाभ", 1],
    ["Mars", ["31", "32"], (x, p) => x.in(p, [1, 4, 7, 10]) || (x.hs(p) === 3 && x.strong(p)), "केन्द्र/तृतीय में मंगल — पराक्रम से धन; दशान्त में कष्ट", 2],
    ["Mars", ["33"], (x, p) => x.deb(p) || x.in(p, DUS) || (x.weak(p) && (x.withMal(p) || x.aspMalP(p))), "दुर्बल/पापयुक्त मंगल — दशा अनिष्टकारी", 0],
    ["Rahu", ["35", "36a"], () => true, "राहु-केतु के उच्च, मूलत्रिकोण, गृह (ग्रन्थ-मत)", 2],
    ["Rahu", ["36b", "37", "38", "39", "40a"], (x, p) => [1, 2, 10, 5].includes(x.sg(p)) || x.withBen(p) || x.aspBenP(p) || (x.in(p, [1, 4, 5, 7, 9, 10, 11, 3]) && [1, 2, 3, 5, 6, 8, 11].includes(x.sg(p))), "शुभ स्थिति में राहु — सुख, सम्पदा, सम्मान", 1],
    ["Rahu", ["40b", "41", "42", "43"], (x, p) => x.in(p, [8, 12]) || x.withMal(p) || x.sg(p) === 7, "८/१२ या पापयुक्त राहु — कष्ट, स्थान-भ्रंश; दशा-मध्य में कुछ सुख", 0],
    ["Jupiter", ["45", "46", "47", "48", "49a"], (x, p) => (x.ex(p) || x.own(p) || x.in(p, KT11)) && !x.weak(p), "बली गुरु — राज-सम्मान, यज्ञ-कर्म, दार-पुत्र-सुख", 1],
    ["Jupiter", ["49b", "50", "51"], (x, p) => x.deb(p) || x.comb(p) || x.withMal(p) || x.in(p, [8, 12]), "नीच/अस्त/पापयुक्त गुरु — आरम्भ में कष्ट, मध्य-अन्त में सुख", 0],
    ["Saturn", ["53", "54", "55", "56"], (x, p) => (x.ex(p) || x.own(p) || x.friendly(p) || x.in(p, [9, 3, 11])) && !x.weak(p), "बली शनि — राज-सम्मान, कीर्ति, धन", 1],
    ["Saturn", ["57", "58"], (x, p) => x.in(p, DUS) || x.deb(p) || x.comb(p), "६/८/१२, नीच या अस्त शनि — भय, वियोग, बन्धन", 0],
    ["Saturn", ["59", "60"], (x, p) => (x.withBen(p) || x.aspBenP(p)) && (x.in(p, [1, 4, 5, 7, 9, 10, 11]) || [8, 11].includes(x.sg(p))), "शुभयुक्त/दृष्ट शनि केन्द्र-त्रिकोण में — राज्य-लाभ", 1],
    ["Mercury", ["62", "63", "64"], (x, p) => (x.ex(p) || x.own(p) || x.friendly(p) || x.in(p, KT11)) && !x.weak(p), "बली बुध — ज्ञान, धन, व्यापार से लाभ", 1],
    ["Mercury", ["65"], (x, p) => (x.aspBenP(p) || x.withBen(p)) && (x.L(9) === p || x.L(10) === p), "भाग्येश/कर्मेश बुध, शुभदृष्ट — पूर्ण फल", 1],
    ["Mercury", ["66"], (x, p) => x.withMal(p) || x.aspMalP(p), "पापयुक्त/दृष्ट बुध — राज-द्वेष, बन्धु-विरोध", 0],
    ["Mercury", ["67b", "68", "69", "70"], (x, p) => x.in(p, DUS), "६/८/१२ में बुध — लाभ-नाश, रोग; दशादि में सुख, अन्त में दुःख", 0],
    ["Ketu", ["72", "73"], (x, p) => (x.in(p, [1, 4, 7, 10, 11, 5, 9]) && (x.aspBenP(p) || x.withBen(p))) || x.sg(p) === 7, "शुभदृष्ट केतु केन्द्र-त्रिकोण में — राज-प्रीति, सुख", 1],
    ["Ketu", ["74", "75", "76a"], (x, p) => x.in(p, [3, 6, 11]), "३/६/११ में केतु — सुख; दशा-मध्य में भय", 2],
    ["Ketu", ["76b", "77"], (x, p) => x.in(p, [2, 8, 12]) && (x.withMal(p) || x.aspMalP(p)), "२/८/१२ में पापदृष्ट केतु — बन्धन, रोग", 0],
    ["Venus", ["79", "80", "81a"], (x, p) => (x.ex(p) || x.own(p)) || (x.in(p, [1, 4, 7, 10]) && !x.weak(p)), "उच्च/स्वगृही/केन्द्रस्थ शुक्र — वैभव, वाहन, मिष्टान्न", 1],
    ["Venus", ["81b", "82", "83a"], (x, p) => x.in(p, [5, 9]) && x.own(p), "त्रिकोण में स्वगृही शुक्र — विवाहोत्सव, राज्य-लाभ", 1],
    ["Venus", ["83b", "84", "85a"], (x, p) => x.in(p, DUS) || x.deb(p), "६/८/१२ या नीच शुक्र — बन्धु-द्वेष, दार-पीड़ा", 0],
    ["Venus", ["85b", "86", "87"], (x, p) => (x.L(9) === p || x.L(10) === p) && x.in(p, [1, 4]), "भाग्येश/कर्मेश शुक्र लग्न या चतुर्थ में — महत् सुख, पुण्य-कर्म", 1],
    ["*", ["88", "89"], (x, p) => p !== "Rahu" && p !== "Ketu" && (x.L(2) === p || x.L(7) === p), "द्वितीयेश/सप्तमेश की दशा — देह-पीड़ा; शान्ति: रुद्र/त्र्यम्बक जप, श्वेत गौ-दान", 0]
  ];
  function lines(ref) {
    const m = /^(\d+)([ab]?)$/.exec(ref), L = V[m[1]] || [];
    if (!m[2]) return L;
    const h = Math.ceil(L.length / 2);
    return m[2] === "a" ? L.slice(0, h) : L.slice(h);
  }
  const DN = (s) => String(s).replace(/\d/g, (d) => "०१२३४५६७८९"[d]);
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  function items(r, lord) {
    if (!window.Pramana || !V) return [];
    const x = window.Pramana.ctx(r), out = [];
    for (const [p, refs, c, n, g] of R) {
      if (p !== lord && p !== "*") continue;
      let ok = false; try { ok = !!c(x, lord); } catch (e) { ok = false; }
      if (ok) out.push({ refs, n, g, t: refs.flatMap(lines) });
    }
    return out;
  }
  const TAG = { 1: ["शुभ", "pg"], 0: ["सावधानी", "pb"], 2: ["मिश्र", "pm"] };
  function card(r, lord, title) {
    const L = items(r, lord);
    if (!L.length) return "";
    const GN = window.Pramana.GN;
    return `<div class="dpr-g"><h3>${esc(title || (GN[lord] + " महादशा"))}</h3>` + L.map((it) => `<article class="pv ${TAG[it.g][1]}">
      <div class="pv-h"><span class="pv-tag">${TAG[it.g][0]}</span><span class="pv-n">${esc(it.n)}</span></div>
      <blockquote class="pv-sh">${it.t.map(esc).join("<br>").replace(/\s*॥\s*([०-९]+)\s*॥/g, '<span class="pv-no">॥&nbsp;$1&nbsp;॥</span>')}</blockquote>
      <div class="pv-ref">— ${SRC}, श्लोक ${DN(it.refs.map((x) => x.replace(/[ab]$/, "")).filter((v, i, a) => a.indexOf(v) === i).join(", "))}</div></article>`).join("") + `</div>`;
  }
  function adCard(r, cur) {
    if (!VAD || !cur.ad) return "";
    const md = cur.md.lord, ad = cur.ad.lord, seg = VAD[md] && VAD[md][ad];
    if (!seg || !seg.length) return "";
    const x = window.Pramana.ctx(r), GN = window.Pramana.GN, O = window.Pramana.ORDN, P = r.planets[ad];
    const fromMd = x.rel(x.hs(md), x.hs(ad));
    const f = [`लग्न से ${O[x.hs(ad)]} भाव`, `दशानाथ (${GN[md]}) से ${O[fromMd]} स्थान`, P.dignity && P.dignity.label ? P.dignity.label : "", x.withMal(ad) ? "पापयुक्त" : "", x.withBen(ad) ? "शुभयुक्त" : "", (x.L(2) === ad || x.L(7) === ad) && ad !== "Rahu" && ad !== "Ketu" ? "द्वितीयेश/सप्तमेश (मारक)" : ""].filter(Boolean);
    const ch = { Sun: "५२", Moon: "५३", Mars: "५४", Rahu: "५५", Jupiter: "५६", Saturn: "५७", Mercury: "५८", Ketu: "५९", Venus: "६०" }[md];
    return `<div class="dpr-g"><h3>${esc(GN[md])} महादशा में ${esc(GN[ad])} अन्तर्दशा</h3>
      <p class="dpr-f"><b>इस कुंडली में ${esc(GN[ad])}:</b> ${f.map(esc).join(" · ")}</p>
      <p class="note">ग्रन्थ इस अन्तर्दशा का फल इन्हीं बातों पर बाँटता है — लग्न से केन्द्र-त्रिकोण, उच्च/स्वगृह (शुभ); दशानाथ से ६/८/१२, नीच, पापयोग (अशुभ); द्वितीयेश-सप्तमेश होने पर शान्ति-विधान। ऊपर दी कुंडली-स्थिति से श्लोक मिलाएँ।</p>
      <details class="dpr-d" open><summary>मूल श्लोक — अ.${ch}</summary><blockquote class="pv-sh">${seg.map(esc).join("<br>").replace(/\s*॥\s*([०-९]+)\s*॥/g, '<span class="pv-no">॥&nbsp;$1&nbsp;॥</span>')}</blockquote>
      <div class="pv-ref">— बृहत्पाराशरहोराशास्त्र, अ.${ch} (विंशोत्तरी अन्तर्दशाफल), sa.wikisource पाठ यथावत्</div></details></div>`;
  }
  function html(r, cur) {
    if (!cur || !cur.md) return "";
    const a = card(r, cur.md.lord) + adCard(r, cur);
    if (!a) return "";
    return `<section class="card dpr"><h2>📜 ग्रन्थ-प्रमाण — चल रही महादशा-अन्तर्दशा के मूल श्लोक</h2>
      <p class="note">केवल वे श्लोक जिनकी शर्त (दशानाथ की राशि, भाव, बल, युति-दृष्टि) इस कुंडली में सचमुच बनती है। नीचे छोटा निष्कर्ष ही है, पूरा अर्थ नहीं।</p>${a}
      <p class="pv-ref">आधार: ${SRC} (sa.wikisource पाठ; केवल स्पष्ट टंकण-दोष सुधारे)।</p></section>`;
  }
  window.DashaPramana = { html, items };
})();
