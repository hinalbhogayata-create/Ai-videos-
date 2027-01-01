/* प्रश्न-प्रमाण — षट्पञ्चाशिका (पृथुयशा, वराहमिहिर-पुत्र) के मूल श्लोक, जो इस प्रश्न-कुंडली में लागू हों।
 * पाठ-आधार: (१) षट्पञ्चाशिका, भट्टोत्पल-विवृति सहित, सं. रामकृष्ण पण्डित, 1959 (archive.org in.ernet.dli.2015.312521)
 *           (२) षट्पञ्चाशिका, V. Subrahmanya Sastri, 1941 (archive.org dli.ministry.22678)
 * दोनों संस्करणों के OCR और भट्टोत्पल-टीका के प्रतीकों से मिलान कर केवल पूर्ण-प्रमाणित श्लोक रखे गए; छन्द-जाँच भी की गई।
 * निष्कर्ष केवल कुछ शब्दों में — अर्थ-विस्तार आचार्य करें। */
(function (root) {
  "use strict";
  const SRC = "षट्पञ्चाशिका (पृथुयशा)";
  const ADH = { 1: "होराध्याय", 2: "गमागमाध्याय", 4: "चतुर्थ अध्याय", 5: "प्रवासचिन्ताध्याय", 6: "नष्टप्राप्त्यध्याय", 7: "मिश्रकाध्याय" };
  const V = {
    "1.3": ["यो यो भावः स्वामिदृष्टो युतो वा सौम्यैर्वा स्यात्तस्य तस्यास्ति वृद्धिः ।", "पापैरेवं तस्य भावस्य हानिर्निर्देष्टव्या पृच्छतां जन्मतो वा ॥"],
    "1.4": ["सौम्ये विलग्ने यदि वास्य वर्गे शीर्षोदये सिद्धिमुपैति कार्यम् ।", "अतो विपर्यस्तमसिद्धिहेतुः कृच्छ्रेण संसिद्धिकरं विमिश्रम् ॥"],
    "1.7": ["धातुं मूलं जीवमित्योजराशौ युग्मे विन्द्यादेतदेव प्रतीपम् ।", "लग्ने योंऽशस्तत्क्रमाद्गण्य एव संक्षेपोऽयं विस्तरात्तत्प्रभेदः ॥"],
    "2.1": ["वृषसिंहवृश्चिकघटैर्विद्धि स्थानं गमागमौ न स्तः ।", "न मृतं न चापि नष्टं न रोगशान्तिर्न चाभिभवः ॥"],
    "4.1": ["केन्द्रत्रिकोणेषु शुभस्थितेषु पापेषु केन्द्राष्टमवर्जितेषु ।", "सर्वार्थसिद्धिं प्रवदेन्नराणां विपर्ययस्थेषु विपर्ययः स्यात् ॥"],
    "4.2": ["त्रिपञ्चलाभास्तमयेषु सौम्याः शुभप्रदा नेष्टफलाश्च पापाः ।", "तुलाथ कन्या मिथुनं घटश्च नृराशयस्तेषु शुभं वदन्ति ॥"],
    "4.5": ["शुभग्रहाः सौम्यनिरीक्षिताश्च विलग्नसप्ताष्टमपञ्चमस्थाः ।", "त्रिषड्दशाये च निशाकरः स्याच्छुभं भवेद्रोगनिपीडितानाम् ॥"],
    "5.1": ["दूरगतस्यागमनं सुतधनसहजस्थितैर्ग्रहैर्ब्रूयात् ।", "सौम्यैर्नष्टप्राप्तिर्लघ्वागमनं गुरुसिताभ्याम् ॥"],
    "5.2": ["जामित्रे त्वथवा षष्ठे ग्रहः केन्द्रेऽथ वाक्पतिः ।", "प्रोषितागमनं विद्यात् त्रिकोणे ज्ञे सितेऽपि वा ॥"],
    "5.3": ["अष्टमस्थे निशानाथे कण्टकैः पापवर्जितैः ।", "प्रवासी सुखमायाति सौम्यैर्लाभसमन्वितः ॥"],
    "5.4": ["पृष्ठोदये पापनिरीक्षिते वा पापास्तृतीये रिपुकेन्द्रगे वा ।", "सौम्यैरदृष्टा वधबन्धदाः स्युर्नष्टा विनष्टा मुषिताश्च वाच्याः ॥"],
    "6.1": ["स्थिरोदये स्थिरांशे वा वर्गोत्तमगतेऽपि वा ।", "स्थितं तत्रैव तद्द्रव्यं स्वकीयेनैव चोरितम् ॥"],
    "7.1": ["विषमस्थितेऽर्कपुत्रे सुतस्य जन्मान्यथाङ्गनायाश्च ।", "लभ्या वरस्य नारी समस्थितेऽतोऽन्यथा वामम् ॥"],
  };
  const RL = ["Mars", "Venus", "Mercury", "Moon", "Sun", "Mercury", "Venus", "Mars", "Jupiter", "Saturn", "Saturn", "Jupiter"];
  const SEVEN = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"];
  const FIXED = [1, 4, 7, 10], SHIRSHA = [2, 4, 5, 6, 7, 10], NRI = [2, 5, 6, 10];
  const NUM = ["", "प्रथम", "द्वितीय", "तृतीय", "चतुर्थ", "पंचम", "षष्ठ", "सप्तम", "अष्टम", "नवम", "दशम", "एकादश", "द्वादश"];

  function navNo(r) { const s = r.lagnaSign, st = [s, s + 8, s + 4][s % 3]; return ((r.ascNav - st) % 12 + 12) % 12 + 1; }
  function chinta(r) { // १.७ — लग्न-नवांश क्रम से धातु/मूल/जीव
    const n = navNo(r), odd = r.lagnaSign % 2 === 0, k = (n - 1) % 3;
    const seq = odd ? ["धातु", "मूल", "जीव"] : ["जीव", "मूल", "धातु"];
    return { n, odd, type: seq[k] };
  }

  function evaluate(r, topic) {
    const C = root.Pramana.ctx(r), G = (root.Jyotish || {}).GRAHA || {};
    const P = r.planets, lg = r.lagnaSign, kh = topic.h, karyesh = C.L(kh);
    const nm = (a) => a.map((p) => G[p] || p).join(", ");
    const out = [];
    const push = (id, g, n, note) => { const [a, v] = id.split("."); out.push({ v: +v, t: V[id], src: `${SRC} — ${ADH[a]}`, ref: `अध्याय ${a}, श्लोक ${v}`, g, n, note, kind: "prashna" }); };
    const ben7 = SEVEN.filter(C.ben), mal7 = SEVEN.filter(C.mal).concat(["Rahu", "Ketu"]);
    const inH = (p, hs) => hs.includes(C.hs(p));

    // १.४ — लग्न में सौम्य / सौम्य-वर्ग, शीर्षोदय
    const lagBen = C.occ(1).some(C.ben) || C.ben(RL[lg]) || C.ben(RL[r.ascNav]);
    const lagMal = C.occ(1).some(C.mal) && !C.occ(1).some(C.ben);
    const shir = SHIRSHA.includes(lg), prish = !shir && lg !== 11;
    if (lagBen && shir) push("1.4", 1, "लग्न सौम्य-युत/सौम्य-वर्ग + शीर्षोदय — कार्य सिद्धि को प्राप्त");
    else if ((lagMal || !lagBen) && prish) push("1.4", 0, `${lagMal ? "लग्न में पाप ग्रह" : "लग्न/लग्न-वर्ग में सौम्य नहीं"} + पृष्ठोदय लग्न — असिद्धि का हेतु`);
    else push("1.4", 2, "योग मिश्रित — कठिनाई से सिद्धि (कृच्छ्रेण संसिद्धि)");

    // १.३ — कार्य-भाव
    const lordSees = C.sees(karyesh, kh), benSee = SEVEN.some((p) => C.ben(p) && C.sees(p, kh)), malSee = mal7.some((p) => C.mal(p) && (C.hs(p) === kh || (p !== "Rahu" && p !== "Ketu" && C.aspects(p, kh))));
    if (lordSees || benSee) push("1.3", malSee ? 2 : 1, `${NUM[kh]} (कार्य) भाव ${lordSees ? "स्वामी " + (G[karyesh] || karyesh) + " से" : ""}${lordSees && benSee ? " व " : ""}${benSee ? "सौम्य ग्रह से" : ""} युत/दृष्ट — भाव की वृद्धि${malSee ? "; पाप-दृष्टि भी (मिश्र)" : ""}`);
    else if (malSee) push("1.3", 0, `${NUM[kh]} (कार्य) भाव केवल पाप-ग्रह से युत/दृष्ट — भाव की हानि`);

    // ४.१ — केन्द्र-त्रिकोण में शुभ, केन्द्र/अष्टम पाप-रहित
    const K = [1, 4, 7, 10], KT = [1, 4, 5, 7, 9, 10];
    const benKT = ben7.filter((p) => inH(p, KT)), malK8 = mal7.filter((p) => C.mal(p) && inH(p, [1, 4, 7, 8, 10]));
    if (benKT.length && !malK8.length) push("4.1", 1, `शुभ ग्रह (${nm(benKT)}) केन्द्र/त्रिकोण में, केन्द्र व अष्टम पाप-रहित — सर्वार्थसिद्धि`);
    else if (!benKT.length && malK8.length) push("4.1", 0, `पाप ग्रह (${nm(malK8)}) केन्द्र/अष्टम में, शुभ केन्द्र-त्रिकोण में नहीं — विपर्यय`);

    // ४.२ — ३/५/११/७ में सौम्य; नृ-राशि लग्न
    const ben4 = ben7.filter((p) => inH(p, [3, 5, 7, 11]));
    if (NRI.includes(lg) || ben4.length) push("4.2", 1, [NRI.includes(lg) ? "प्रश्न-लग्न नृराशि (मिथुन/कन्या/तुला/कुम्भ) — शुभ" : "", ben4.length ? `सौम्य (${nm(ben4)}) ३/५/७/११ में — शुभप्रद` : ""].filter(Boolean).join("; "));

    // १.७ — चिन्ता (मन का प्रश्न किस प्रकार का)
    const ch = chinta(r);
    push("1.7", 2, `लग्न ${ch.odd ? "विषम" : "सम"} राशि, उदित नवांश ${ch.n} — प्रश्नकर्ता के मन में “${ch.type}”-चिन्ता`, "धातु = सोना-चाँदी, धन, भूमि-वस्तु आदि निर्जीव पदार्थ; मूल = वृक्ष, खेती, वनस्पति; जीव = मनुष्य/प्राणी (व्यक्ति, सम्बन्ध, संतान आदि)। — भट्टोत्पल-विवृति के अनुसार");

    const fixedLag = FIXED.includes(lg);
    // २.१ — स्थिर लग्न
    if (fixedLag && ["yatra", "rog", "mukadma", "vastu", "naukri", "kary"].includes(topic.id))
      push("2.1", 2, "स्थिर लग्न — स्थान-परिवर्तन/आना-जाना नहीं; रोग-शान्ति तुरन्त नहीं, पराभव भी नहीं");

    if (topic.id === "rog") {
      const benH = ben7.filter((p) => p !== "Moon" && inH(p, [1, 5, 7, 8]) && C.aspBenP(p)), moonOk = inH("Moon", [3, 6, 10, 11]);
      if (benH.length || moonOk) push("4.5", benH.length && moonOk ? 1 : 2, [benH.length ? `सौम्य-दृष्ट शुभ ग्रह (${nm(benH)}) १/५/७/८ में` : "", moonOk ? `चन्द्र ${NUM[C.hs("Moon")]} भाव में` : ""].filter(Boolean).join("; ") + (benH.length && moonOk ? " — रोगी के लिए शुभ" : " — योग आंशिक"));
    }
    if (topic.id === "yatra") {
      const g523 = SEVEN.filter((p) => inH(p, [2, 3, 5]));
      if (g523.length) push("5.1", 1, `ग्रह (${nm(g523)}) ५/२/३ में — दूर गए व्यक्ति का आगमन${g523.some((p) => p === "Jupiter" || p === "Venus") ? "; गुरु/शुक्र से शीघ्र" : ""}`);
      const g76 = SEVEN.filter((p) => inH(p, [6, 7])), jk = inH("Jupiter", K), bm = ["Mercury", "Venus"].filter((p) => inH(p, [5, 9]));
      if (g76.length || jk || bm.length) push("5.2", 1, [g76.length ? `${nm(g76)} ६/७ में` : "", jk ? "गुरु केन्द्र में" : "", bm.length ? `${nm(bm)} त्रिकोण में` : ""].filter(Boolean).join("; ") + " — प्रवासी का आगमन");
      const kMal = mal7.some((p) => inH(p, K));
      if (C.hs("Moon") === 8 && !kMal) push("5.3", 1, "चन्द्र अष्टम में, केन्द्र पाप-रहित — प्रवासी सुख से लौटे" + (ben7.some((p) => inH(p, K)) ? "; सौम्य से लाभ-सहित" : ""));
      const malL = prish && SEVEN.some((p) => C.mal(p) && p !== "Rahu" && C.aspects(p, 1));
      const mal36 = mal7.filter((p) => inH(p, [3, 6]) || (p !== "Rahu" && p !== "Ketu" && inH(p, K) && C.mal(p)));
      if ((malL || mal36.length) && !C.aspB(1)) push("5.4", 0, "पृष्ठोदय लग्न पर पाप-दृष्टि / पाप ३-६-केन्द्र में, सौम्य-दृष्टि नहीं — यात्रा में कष्ट, सावधानी");
    }
    if (topic.id === "vastu") {
      const vg = P && r.ascNav === lg, fixNav = FIXED.includes(r.ascNav);
      if (fixedLag || fixNav || vg) push("6.1", 2, `${fixedLag ? "स्थिर लग्न" : fixNav ? "स्थिर नवांश" : "वर्गोत्तम लग्न"} — वस्तु वहीं है; किसी अपने ने ही हटाई`);
    }
    if (topic.id === "vivah") {
      const sh = C.hs("Saturn"), even = sh % 2 === 0;
      push("7.1", even ? 1 : 0, `शनि ${NUM[sh]} (${even ? "सम" : "विषम"}) भाव में — ${even ? "वर को कन्या की प्राप्ति" : "प्राप्ति में बाधा (विपरीत)"}`, "भट्टोत्पल: विषम स्थान = ३, ५, ७, ९, ११; सम = २, ४, ६, ८, १०, १२।");
    }
    const order = { 1: 0, 2: 1, 0: 2 };
    return { items: out.sort((a, b) => order[a.g] - order[b.g]), chinta: ch };
  }
  const DN = (n) => String(n).replace(/\d/g, (d) => "०१२३४५६७८९"[d]);
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  function html(r, topic) {
    if (!root.Pramana) return "";
    const { items, chinta: ch } = evaluate(r, topic);
    const GN = ["सावधानी", "शुभ", "विचारणीय"], CL = ["pb", "pg", "pm"];
    const card = `<div class="pq-chinta"><span class="pq-ci">${{ "धातु": "धा", "मूल": "मू", "जीव": "जी" }[ch.type]}</span><div><small>मन का प्रश्न (चिन्ता) — षट्पञ्चाशिका १.७</small><b>${ch.type}-चिन्ता</b><span>${{ "धातु": "धन, आभूषण, भूमि-भवन, वस्तु सम्बन्धी", "मूल": "खेती, वृक्ष, वनस्पति, औषधि सम्बन्धी", "जीव": "व्यक्ति, सम्बन्ध, विवाह, संतान, स्वास्थ्य सम्बन्धी" }[ch.type]}</span></div></div>`;
    return `<section class="card pram-card"><h2>📜 प्रमाण-श्लोक <span class="src">${SRC}</span></h2>
      <p class="note">इस प्रश्न-कुंडली में जो योग बनते हैं, केवल उन्हीं के मूल श्लोक — निष्कर्ष कुछ शब्दों में; अर्थ-विस्तार आचार्य करें।</p>${card}
      ${items.map((it) => `<article class="pv ${CL[it.g]}"><div class="pv-h"><span class="pv-tag">${GN[it.g]}</span><span class="pv-n">${DN(esc(it.n))}</span></div>
        <blockquote class="pv-sh">${it.t.map(esc).join("<br>").replace(/\s*॥$/, "")}<span class="pv-no">॥&nbsp;${DN(it.v)}&nbsp;॥</span></blockquote>
        <div class="pv-ref">— ${esc(it.src)}, ${DN(it.ref)}</div>${it.note ? `<p class="pv-note">${esc(it.note)}</p>` : ""}</article>`).join("")}
      <p class="note pv-ed">पाठ: षट्पञ्चाशिका — भट्टोत्पल-विवृति सहित (सं. 1959) एवं V. Subrahmanya Sastri संस्करण (1941) से मिलान।</p></section>`;
  }
  root.PrashnaPramana = { evaluate, html, chinta, V };
})(typeof window !== "undefined" ? window : globalThis);
