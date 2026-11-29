/*
 * vishesh.js — विशेष विचार: संतान, विवाह, कार्यक्षेत्र एवं संकट; दम्पती संतान (नाड़ी) विचार
 * शास्त्र-आधार:
 *  • BPHS — पुत्रभावफलाध्याय (पंचमेश, कारक गुरु), पूर्वजन्मशापद्योतनाध्याय (सर्प/पितृ/मातृ शाप),
 *           कलत्रभाव एवं कर्मभाव फलाध्याय, विंशोत्तरी दशाफल
 *  • फलदीपिका — पुत्रभाव (बीज-स्फुट / क्षेत्र-स्फुट; “लग्नेन्दुजीवात्” — लग्न, चन्द्र व गुरु से पंचम)
 *  • उत्तर कालामृत / जातक पारिजात — “कारको भावनाशाय” (कारक अपने भाव में अकेला हो तो उस भाव में विलम्ब)
 *  • मुहूर्त-ग्रंथ (मुहूर्त चिन्तामणि आदि) — नाड़ी कूट एवं परिहार
 * पाठ मूल नियमों का सरल भावार्थ है। यह चिकित्सकीय/विधिक परामर्श का विकल्प नहीं।
 */
(function (root) {
  "use strict";
  const J = root.Jyotish;
  const L = (hi, en) => (root.I18N && root.I18N.lang === "en" ? en : hi);
  const BEN = ["Jupiter", "Venus", "Mercury", "Moon"];
  const MAL = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"];
  const DUSTHANA = [6, 8, 12], KENDRA = [1, 4, 7, 10], TRIKONA = [1, 5, 9];
  const ASP = { Mars: [4, 7, 8], Jupiter: [5, 7, 9], Saturn: [3, 7, 10], Rahu: [5, 7, 9], Ketu: [5, 7, 9] };
  const G = (p) => J.GRAHA[p];
  const ORD = (n) => J.ORD(n);

  // किस ग्रह की दृष्टि/युति किसी राशि पर
  function influencers(r, sign) {
    const P = r.planets, withP = [], aspBy = [];
    for (const p of Object.keys(P)) {
      if (P[p].sign === sign) { withP.push(p); continue; }
      const h = ((sign - P[p].sign + 12) % 12) + 1;
      if ((ASP[p] || [7]).includes(h)) aspBy.push(p);
    }
    return { withP, aspBy };
  }
  const houseSign = (r, h) => r.houses[h - 1].sign;
  const lordOf = (r, h) => r.houses[h - 1].lord;
  const lordsOf = (r, p) => r.houses.filter((x) => x.lord === p).map((x) => x.h);
  const strong = (r, p) => ["exalt", "own", "moola"].includes(r.planets[p].dignity.key);
  const weak = (r, p) => r.planets[p].dignity.key === "debil" || r.planets[p].combust;
  const nm = (arr) => arr.map(G).join(", ");
  const fromSign = (from, to) => ((to - from + 12) % 12) + 1;

  function verdictOf(score) {
    if (score >= 70) return { cls: "v-good", label: L("अनुकूल", "Favourable"), color: "#2f7d4a" };
    if (score >= 50) return { cls: "v-mid", label: L("सामान्य / मिश्रित", "Moderate / mixed"), color: "#b8860b" };
    if (score >= 35) return { cls: "v-low", label: L("बाधा / विलम्ब के योग", "Obstacles / delay indicated"), color: "#d0661c" };
    return { cls: "v-bad", label: L("गम्भीर बाधा — उपाय आवश्यक", "Serious obstacles — remedies needed"), color: "#b3261e" };
  }
  function fmtDate(jd, tz) {
    const d = new Date((jd - 2440587.5) * 86400000 + (tz || 0) * 60000);
    return `${String(d.getUTCDate()).padStart(2, "0")}-${String(d.getUTCMonth() + 1).padStart(2, "0")}-${d.getUTCFullYear()}`;
  }
  // आने वाली अन्तर्दशाएँ जिनके स्वामी दिए गए ग्रहों में हों
  function periodsFor(r, lords, nowJd, years, tz) {
    const out = [];
    for (const md of r.dasha.list) for (const ad of md.antar) {
      if (ad.end < nowJd || ad.start > nowJd + years * J.YEAR_DAYS) continue;
      const hit = lords.includes(md.lord) || lords.includes(ad.lord);
      if (!hit) continue;
      const both = lords.includes(md.lord) && lords.includes(ad.lord);
      out.push({ text: `${G(md.lord)}–${G(ad.lord)}: ${fmtDate(Math.max(ad.start, nowJd), tz)} – ${fmtDate(ad.end, tz)}`, strong: both, now: nowJd >= ad.start && nowJd < ad.end });
    }
    return out.slice(0, 6);
  }
  const REM = (p) => { const R = root.Phala && root.Phala.REMEDY && root.Phala.REMEDY[p]; return R ? `${G(p)}: ${R.mantra}; ${L("दान", "charity")}: ${R.daan}; ${R.vrat}` : ""; };

  // ---------------- संतान विचार ----------------
  function santan(r, gOverride) {
    const P = r.planets, good = [], bad = [];
    let s = 55;
    const h5 = 5, L5 = lordOf(r, 5), s5 = houseSign(r, 5);
    const { withP, aspBy } = influencers(r, s5);
    const ben5 = withP.concat(aspBy).filter((p) => BEN.includes(p) && !(p === "Moon" && false));
    const mal5 = withP.filter((p) => MAL.includes(p));
    // पंचमेश
    const l5h = P[L5].house;
    if (KENDRA.includes(l5h) || TRIKONA.includes(l5h) || l5h === 11) { s += 12; good.push(L(`पंचमेश ${G(L5)} ${ORD(l5h)} भाव (केन्द्र/त्रिकोण/लाभ) में — संतान-सुख का योग (BPHS)।`, `5th lord ${G(L5)} in the ${ORD(l5h)} (kendra/trikona/11th) — indicates the joy of children (BPHS).`)); }
    if (DUSTHANA.includes(l5h)) { s -= 14; bad.push(L(`पंचमेश ${G(L5)} ${ORD(l5h)} भाव (दुःस्थान) में — संतान में विलम्ब/कष्ट (BPHS पुत्रभाव)।`, `5th lord ${G(L5)} in the ${ORD(l5h)} (dusthana) — delay/difficulty with children (BPHS).`)); }
    if (strong(r, L5)) { s += 10; good.push(L(`पंचमेश ${G(L5)} ${P[L5].dignity.label} — बलवान।`, `5th lord ${G(L5)} is ${P[L5].dignity.label.toLowerCase()} — strong.`)); }
    if (weak(r, L5)) { s -= 10; bad.push(L(`पंचमेश ${G(L5)} ${P[L5].dignity.key === "debil" ? "नीच" : "अस्त"} — निर्बल।`, `5th lord ${G(L5)} is ${P[L5].dignity.key === "debil" ? "debilitated" : "combust"} — weak.`)); }
    // पंचम भाव
    if (ben5.length) { s += 8; good.push(L(`पंचम भाव पर शुभ ग्रह (${nm(ben5)}) की युति/दृष्टि।`, `Benefic(s) (${nm(ben5)}) join or aspect the 5th house.`)); }
    if (mal5.length && !ben5.length) { s -= 10; bad.push(L(`पंचम भाव में पाप ग्रह (${nm(mal5)}) बिना शुभ दृष्टि के।`, `Malefic(s) (${nm(mal5)}) in the 5th without benefic aspect.`)); }
    // कारक गुरु
    const J5 = P.Jupiter.house;
    if (strong(r, "Jupiter")) { s += 8; good.push(L(`संतान-कारक गुरु ${P.Jupiter.dignity.label} — शुभ।`, `Jupiter, karaka for children, is ${P.Jupiter.dignity.label.toLowerCase()} — favourable.`)); }
    if (weak(r, "Jupiter") || DUSTHANA.includes(J5)) { s -= 9; bad.push(L(`संतान-कारक गुरु ${weak(r, "Jupiter") ? (P.Jupiter.dignity.key === "debil" ? "नीच" : "अस्त") : `${ORD(J5)} भाव में`} — निर्बल कारक।`, `Jupiter, karaka for children, is ${weak(r, "Jupiter") ? (P.Jupiter.dignity.key === "debil" ? "debilitated" : "combust") : `in the ${ORD(J5)}`} — a weak karaka.`)); }
    if (J5 === 5 && withP.length === 1) { s -= 5; bad.push(L("गुरु अकेला पंचम में — “कारको भावनाशाय” नियम से संतान में विलम्ब सम्भव।", "Jupiter alone in the 5th — by the rule “karako bhava-nashaya”, delay in children is possible.")); }
    // चन्द्र व गुरु से पंचम (फलदीपिका)
    for (const [ref, nmRef] of [["Moon", L("चन्द्र", "Moon")], ["Jupiter", L("गुरु", "Jupiter")]]) {
      const sg = (P[ref].sign + 4) % 12, inf = influencers(r, sg);
      const m = inf.withP.filter((p) => MAL.includes(p)), b = inf.withP.concat(inf.aspBy).filter((p) => BEN.includes(p) && p !== ref);
      if (m.length && !b.length) { s -= 4; bad.push(L(`${nmRef} से पंचम (${J.RASHI[sg]}) में पाप ग्रह ${nm(m)}।`, `Malefic ${nm(m)} in the 5th from the ${nmRef} (${J.RASHI[sg]}).`)); }
      else if (b.length) { s += 3; good.push(L(`${nmRef} से पंचम पर शुभ प्रभाव (${nm(b)})।`, `Benefic influence (${nm(b)}) on the 5th from the ${nmRef}.`)); }
    }
    // पूर्वजन्म शाप (BPHS शापद्योतनाध्याय)
    const shaap = [];
    if (P.Rahu.house === 5 && (P.Mars.sign === P.Rahu.sign || influencers(r, P.Rahu.sign).aspBy.includes("Mars"))) shaap.push(L("सर्प शाप — पंचम में राहु पर मंगल का प्रभाव (उपाय: नाग प्रतिष्ठा/सर्प-शान्ति, नाग पंचमी पूजा)", "Sarpa shaap — Rahu in the 5th under Mars' influence (remedy: Naga pratishtha / Sarpa shanti, Naga Panchami puja)"));
    else if (P.Rahu.house === 5) shaap.push(L("पंचम में राहु — सर्प-दोष का संकेत (भृगु सूत्र: नाग प्रतिष्ठा से संतान-सुख)", "Rahu in the 5th — hint of sarpa dosha (Bhrigu Sutra: Naga pratishtha brings children)"));
    if (P.Sun.house === 5 && (influencers(r, P.Sun.sign).withP.some((p) => ["Saturn", "Rahu", "Mars"].includes(p)))) shaap.push(L("पितृ शाप — पंचम में सूर्य पाप-युत (उपाय: श्राद्ध, नारायण बलि, पितृ-तर्पण)", "Pitru shaap — Sun in the 5th with malefics (remedy: shraddha, Narayan bali, pitru tarpan)"));
    if (P.Moon.house === 5 && (weak(r, "Moon") || influencers(r, P.Moon.sign).withP.some((p) => ["Saturn", "Rahu", "Mars"].includes(p)))) shaap.push(L("मातृ शाप — पंचम में पीड़ित चन्द्र (उपाय: माता की सेवा, रामेश्वर/सेतु स्नान, चाँदी का दान)", "Matru shaap — afflicted Moon in the 5th (remedy: serve the mother, holy bath, donate silver)"));
    if (shaap.length) { s -= 8 * shaap.length; bad.push(...shaap.map((x) => "⚠️ " + x)); }
    // बीज / क्षेत्र स्फुट (फलदीपिका)
    const nav = (lon) => Math.floor(lon / (30 / 9)) % 12;
    const odd = (sg) => sg % 2 === 0; // मेष (0) विषम
    const bLon = (P.Sun.lon + P.Venus.lon + P.Jupiter.lon) % 360, kLon = (P.Moon.lon + P.Mars.lon + P.Jupiter.lon) % 360;
    const bS = Math.floor(bLon / 30), bN = nav(bLon), kS = Math.floor(kLon / 30), kN = nav(kLon);
    const bija = odd(bS) && odd(bN) ? 2 : odd(bS) || odd(bN) ? 1 : 0;
    const kshetra = !odd(kS) && !odd(kN) ? 2 : !odd(kS) || !odd(kN) ? 1 : 0;
    const QL = [L("निर्बल", "weak"), L("मध्यम", "medium"), L("बलवान", "strong")];
    const sphuta = { bija: { sign: J.RASHI[bS], nav: J.RASHI[bN], q: bija, label: QL[bija] }, kshetra: { sign: J.RASHI[kS], nav: J.RASHI[kN], q: kshetra, label: QL[kshetra] } };
    const isF = (gOverride || r.input.gender) === "F";
    const sq = isF ? kshetra : bija;
    s += (sq - 1) * 7;
    (sq === 2 ? good : sq === 0 ? bad : good).push(isF
      ? L(`क्षेत्र-स्फुट (चन्द्र+मंगल+गुरु) ${sphuta.kshetra.sign} राशि, ${sphuta.kshetra.nav} नवांश — ${sphuta.kshetra.label} (सम राशि-सम नवांश उत्तम; फलदीपिका)।`, `Kshetra sphuta (Moon+Mars+Jupiter) in ${sphuta.kshetra.sign}, ${sphuta.kshetra.nav} navamsa — ${sphuta.kshetra.label} (even sign & even navamsa best; Phaladeepika).`)
      : L(`बीज-स्फुट (सूर्य+शुक्र+गुरु) ${sphuta.bija.sign} राशि, ${sphuta.bija.nav} नवांश — ${sphuta.bija.label} (विषम राशि-विषम नवांश उत्तम; फलदीपिका)।`, `Bija sphuta (Sun+Venus+Jupiter) in ${sphuta.bija.sign}, ${sphuta.bija.nav} navamsa — ${sphuta.bija.label} (odd sign & odd navamsa best; Phaladeepika).`));
    s = Math.max(5, Math.min(95, s));
    const v = verdictOf(s);
    const lords = [L5, "Jupiter", ...withP.filter((p) => BEN.includes(p))].filter((x, i, a) => a.indexOf(x) === i);
    const rem = [L("संतान गोपाल मंत्र — “ॐ देवकीसुत गोविन्द वासुदेव जगत्पते। देहि मे तनयं कृष्ण त्वामहं शरणं गतः॥” (प्रतिदिन 108)", "Santana Gopala mantra — “Om Devakīsuta Govinda Vāsudeva Jagatpate, dehi me tanayaṁ Kṛṣṇa tvām ahaṁ śaraṇaṁ gataḥ” (108 daily)"),
      L("गुरुवार व्रत, हरिवंश पुराण श्रवण, गाय को गुड़-चना", "Thursday fast, listening to the Harivamsha Purana, feeding a cow jaggery and gram"), REM(L5), weak(r, "Jupiter") ? REM("Jupiter") : ""].filter(Boolean);
    return { id: "santan", icon: "👶", title: L("संतान विचार", "Children (Santana)"), score: s, v, good, bad, sphuta, lords, rem,
      src: L("BPHS पुत्रभावफलाध्याय एवं शापद्योतनाध्याय · फलदीपिका (पुत्रभाव, बीज-क्षेत्र स्फुट) · कारको भावनाशाय", "BPHS chapters on the 5th house and curses · Phaladeepika (5th house, bija/kshetra sphuta) · karako bhava-nashaya"),
      note: L("संतान-विलम्ब में चिकित्सकीय जाँच (दोनों पति-पत्नी की) अवश्य कराएँ; ज्योतिष-उपाय उसके साथ सहायक हैं, विकल्प नहीं।", "For delay in children, both partners should have a medical check-up; astrological remedies support it, they do not replace it.") };
  }

  // ---------------- विवाह विचार ----------------
  function vivah(r) {
    const P = r.planets, good = [], bad = [];
    let s = 58;
    const L7 = lordOf(r, 7), s7 = houseSign(r, 7), { withP, aspBy } = influencers(r, s7);
    const isF = r.input.gender === "F", K = isF ? "Jupiter" : "Venus";
    const l7h = P[L7].house;
    if (KENDRA.includes(l7h) || TRIKONA.includes(l7h) || l7h === 11 || l7h === 2) { s += 10; good.push(L(`सप्तमेश ${G(L7)} ${ORD(l7h)} भाव में — दाम्पत्य-सुख का योग।`, `7th lord ${G(L7)} in the ${ORD(l7h)} — supports marital happiness.`)); }
    if (DUSTHANA.includes(l7h)) { s -= 12; bad.push(L(`सप्तमेश ${G(L7)} ${ORD(l7h)} भाव (दुःस्थान) में — विवाह में विलम्ब/मतभेद।`, `7th lord ${G(L7)} in the ${ORD(l7h)} (dusthana) — delay/disagreements in marriage.`)); }
    if (strong(r, L7)) { s += 8; good.push(L(`सप्तमेश ${P[L7].dignity.label} — बलवान।`, `7th lord is ${P[L7].dignity.label.toLowerCase()} — strong.`)); }
    if (weak(r, L7)) { s -= 8; bad.push(L("सप्तमेश नीच/अस्त — निर्बल।", "7th lord debilitated/combust — weak.")); }
    const b7 = withP.concat(aspBy).filter((p) => ["Jupiter", "Venus", "Mercury"].includes(p));
    if (b7.length) { s += 8; good.push(L(`सप्तम भाव पर शुभ प्रभाव (${nm(b7)})।`, `Benefic influence (${nm(b7)}) on the 7th house.`)); }
    const m7 = withP.filter((p) => ["Saturn", "Rahu", "Ketu", "Mars", "Sun"].includes(p));
    if (m7.length) { s -= 6 * m7.length; bad.push(L(`सप्तम में ${nm(m7)} — ${m7.includes("Saturn") ? "विलम्ब, " : ""}${m7.includes("Rahu") || m7.includes("Ketu") ? "असामान्य परिस्थिति/मतभेद, " : ""}${m7.includes("Mars") ? "उग्रता (मांगलिक), " : ""}${m7.includes("Sun") ? "अहं-टकराव, " : ""}ध्यान आवश्यक।`, `${nm(m7)} in the 7th — ${m7.includes("Saturn") ? "delay, " : ""}${m7.includes("Rahu") || m7.includes("Ketu") ? "unusual circumstances/differences, " : ""}${m7.includes("Mars") ? "harshness (Manglik), " : ""}${m7.includes("Sun") ? "ego clashes, " : ""}needs care.`)); }
    if (aspBy.includes("Saturn") || influencers(r, P[L7].sign).aspBy.includes("Saturn") || P[L7].sign === P.Saturn.sign) { s -= 6; bad.push(L("सप्तम/सप्तमेश पर शनि का प्रभाव — विवाह में विलम्ब (प्रायः 28 वर्ष के बाद स्थिरता)।", "Saturn influences the 7th/7th lord — delay in marriage (often settling after 28).")); }
    if (strong(r, K)) { s += 8; good.push(L(`विवाह-कारक ${G(K)} ${P[K].dignity.label}।`, `Marriage karaka ${G(K)} is ${P[K].dignity.label.toLowerCase()}.`)); }
    if (weak(r, K) || DUSTHANA.includes(P[K].house)) { s -= 7; bad.push(L(`विवाह-कारक ${G(K)} निर्बल / ${ORD(P[K].house)} भाव में।`, `Marriage karaka ${G(K)} weak / in the ${ORD(P[K].house)}.`)); }
    const mang = root.YogDosh ? root.YogDosh.doshaReport(r).find((d) => d.id === "mangal") : null;
    if (mang && mang.result.status === "present") { s -= 8; bad.push(L("मांगलिक दोष प्रभावी — मांगलिक जीवनसाथी से मिलान उत्तम (परिहार “दोष” टैब में)।", "Manglik dosha active — matching with a Manglik partner is best (pariharas in the Doshas tab).")); }
    else if (mang && mang.result.status === "partial") { s -= 3; bad.push(L("आंशिक मांगलिक — मिलान में ध्यान दें।", "Partial Manglik — consider while matching.")); }
    else if (mang && mang.result.status === "cancelled") good.push(L("मांगलिक योग का शास्त्रीय परिहार हो चुका है।", "The Manglik combination is cancelled by a classical parihara."));
    // नवांश में सप्तमेश
    const n7 = P[L7].navamsa;
    if (n7 !== undefined) { const lordN = J.RASHI_LORD[n7]; if (["exalt", "own"].includes(J.dignity(L7, n7, 15).key)) { s += 5; good.push(L(`नवांश (D9) में सप्तमेश ${G(L7)} बलवान (${J.RASHI[n7]}) — विवाह के बाद भाग्योदय।`, `In the navamsa (D9) the 7th lord ${G(L7)} is strong (${J.RASHI[n7]}) — fortune rises after marriage.`)); } else if (J.dignity(L7, n7, 15).key === "debil") { s -= 5; bad.push(L(`नवांश में सप्तमेश नीच (${J.RASHI[n7]})।`, `7th lord debilitated in the navamsa (${J.RASHI[n7]}).`)); } void lordN; }
    s = Math.max(5, Math.min(95, s));
    const lords = [L7, K, ...withP.filter((p) => p !== "Rahu" && p !== "Ketu")].filter((x, i, a) => a.indexOf(x) === i);
    const rem = [isF ? L("गुरुवार व्रत, कात्यायनी मंत्र “ॐ कात्यायनि महामाये महायोगिन्यधीश्वरि। नन्दगोपसुतं देवि पतिं मे कुरु ते नमः॥”", "Thursday fast; Katyayani mantra “Om Kātyāyani Mahāmāye…” for a good husband") : L("शुक्रवार व्रत, “पत्नीं मनोरमां देहि मनोवृत्तानुसारिणीम्…” (दुर्गा सप्तशती अर्गला)", "Friday fast; Argala stotra verse “Patnīṁ manoramāṁ dehi…” for a good wife"),
      L("गौरी-शंकर पूजा, सोलह सोमवार व्रत", "Gauri–Shankar puja, sixteen Mondays fast"), REM(L7), weak(r, K) ? REM(K) : ""].filter(Boolean);
    return { id: "vivah", icon: "💍", title: L("विवाह एवं दाम्पत्य विचार", "Marriage & married life"), score: s, v: verdictOf(s), good, bad, lords, rem,
      src: L("BPHS कलत्रभावफलाध्याय · फलदीपिका (कलत्र) · मांगलिक: मुहूर्त-ग्रंथ परम्परा", "BPHS chapter on the 7th house · Phaladeepika (kalatra) · Manglik: muhurta tradition") };
  }

  // ---------------- कार्यक्षेत्र एवं संकट ----------------
  function karya(r, nowJd, cur) {
    const P = r.planets, good = [], bad = [];
    let s = 58;
    const L10 = lordOf(r, 10), s10 = houseSign(r, 10), { withP, aspBy } = influencers(r, s10);
    const l10h = P[L10].house;
    if (KENDRA.includes(l10h) || TRIKONA.includes(l10h) || [2, 11].includes(l10h)) { s += 10; good.push(L(`दशमेश ${G(L10)} ${ORD(l10h)} भाव में — कर्म-क्षेत्र में उन्नति का योग।`, `10th lord ${G(L10)} in the ${ORD(l10h)} — supports career growth.`)); }
    if (DUSTHANA.includes(l10h)) { s -= 12; bad.push(L(`दशमेश ${G(L10)} ${ORD(l10h)} भाव में — कार्य में बाधा, बार-बार परिवर्तन, परिश्रम अधिक।`, `10th lord ${G(L10)} in the ${ORD(l10h)} — obstacles, frequent changes, more effort needed.`)); }
    if (strong(r, L10)) { s += 9; good.push(L(`दशमेश ${P[L10].dignity.label} — बलवान।`, `10th lord ${P[L10].dignity.label.toLowerCase()} — strong.`)); }
    if (weak(r, L10)) { s -= 9; bad.push(L("दशमेश नीच/अस्त — निर्बल।", "10th lord debilitated/combust — weak.")); }
    const b10 = withP.concat(aspBy).filter((p) => ["Jupiter", "Venus", "Mercury"].includes(p));
    if (b10.length) { s += 7; good.push(L(`दशम भाव पर शुभ प्रभाव (${nm(b10)})।`, `Benefic influence (${nm(b10)}) on the 10th.`)); }
    const dl = withP.filter((p) => lordsOf(r, p).some((h) => DUSTHANA.includes(h)) && !lordsOf(r, p).some((h) => [1, 5, 9, 10].includes(h)));
    if (dl.length) { s -= 6; bad.push(L(`दशम में 6/8/12 भाव के स्वामी (${nm(dl)}) — शत्रु/अचानक बाधा/व्यय।`, `Lords of 6/8/12 (${nm(dl)}) in the 10th — enemies, sudden hurdles, expense.`)); }
    if (weak(r, "Saturn")) { s -= 5; bad.push(L("कर्म-कारक शनि निर्बल — परिश्रम का फल देर से।", "Saturn, karaka of work, is weak — results of effort come late.")); }
    if (strong(r, "Saturn")) { s += 5; good.push(L("कर्म-कारक शनि बलवान — स्थायी उन्नति।", "Saturn, karaka of work, is strong — steady growth.")); }
    if (weak(r, "Sun")) { s -= 4; bad.push(L("सूर्य निर्बल — अधिकारी/सरकार से सहयोग कम।", "Weak Sun — less support from superiors/government.")); }
    // अभी की दशा
    const crisis = [];
    if (cur) {
      for (const [lab, x] of [[L("महादशा", "Mahadasha"), cur.md], [L("अन्तर्दशा", "Antardasha"), cur.ad]]) {
        const own = lordsOf(r, x.lord), h = P[x.lord].house;
        const isGood = own.some((k) => [1, 5, 9, 10, 11].includes(k)) || [1, 4, 5, 7, 9, 10, 11].includes(h);
        const isBad = own.some((k) => DUSTHANA.includes(k)) && !own.some((k) => [1, 5, 9, 10].includes(k)) || DUSTHANA.includes(h);
        if (isBad) { s -= 6; crisis.push(L(`${lab} ${G(x.lord)} — ${own.length ? `${own.map(ORD).join(", ")} भाव का स्वामी, ` : ""}${ORD(h)} भाव में: संघर्ष/संकट का काल।`, `${lab} of ${G(x.lord)} — ${own.length ? `lord of the ${own.map(ORD).join(", ")}, ` : ""}in the ${ORD(h)}: a period of struggle.`)); }
        else if (isGood) { s += 4; good.push(L(`${lab} ${G(x.lord)} अनुकूल (${ORD(h)} भाव में${own.length ? `, ${own.map(ORD).join(", ")} का स्वामी` : ""})।`, `${lab} of ${G(x.lord)} is favourable (in the ${ORD(h)}${own.length ? `, lord of the ${own.map(ORD).join(", ")}` : ""}).`)); }
      }
    }
    if (r.transit && (r.transit.sadeSati || r.transit.dhaiya)) { s -= 6; crisis.push(L(`शनि की ${r.transit.sadeSati ? "साढ़ेसाती" : "ढैय्या"} चल रही है — कार्य में अवरोध, धैर्य आवश्यक।`, `Saturn's ${r.transit.sadeSati ? "Sade Sati" : "Dhaiya"} is running — hurdles at work; patience needed.`)); }
    bad.push(...crisis.map((x) => "⏳ " + x));
    s = Math.max(5, Math.min(95, s));
    const yk = r.houses.filter((h) => KENDRA.includes(h.h) && h.h !== 1).map((h) => h.lord).filter((p) => lordsOf(r, p).some((k) => [5, 9].includes(k)));
    const lords = [L10, ...withP.filter((p) => !dl.includes(p)), ...yk, lordOf(r, 11), lordOf(r, 9)].filter((x, i, a) => x && a.indexOf(x) === i && !lordsOf(r, x).every((k) => DUSTHANA.includes(k)));
    const afflicted = [L10, "Saturn", "Sun"].filter((p) => weak(r, p) || DUSTHANA.includes(P[p].house));
    const rem = [L("प्रतिदिन सूर्य को अर्घ्य व आदित्य हृदय स्तोत्र — उन्नति व अधिकारी-कृपा हेतु", "Daily water offering to the Sun and Aditya Hridaya — for growth and favour of superiors"),
      L("शनिवार: पीपल पर तेल-दीप, श्रमिकों की सेवा; हनुमान चालीसा (संकट निवारण)", "Saturday: oil lamp at a peepal tree, serve labourers; Hanuman Chalisa (to remove obstacles)"),
      ...afflicted.filter((x, i, a) => a.indexOf(x) === i).map(REM)].filter(Boolean);
    return { id: "karya", icon: "💼", title: L("कार्यक्षेत्र, प्रगति एवं संकट विचार", "Career, progress & obstacles"), score: s, v: verdictOf(s), good, bad, lords, rem,
      src: L("BPHS कर्मभावफलाध्याय एवं दशाफलाध्याय · फलदीपिका (कर्म) · गोचर: साढ़ेसाती/ढैय्या", "BPHS chapters on the 10th house and dasha results · Phaladeepika (karma) · transits: Sade Sati/Dhaiya") };
  }

  // ---------------- HTML ----------------
  function card(x, r, nowJd) {
    const tz = r.input.tzOffsetMin;
    const per = periodsFor(r, x.lords, nowJd, 12, tz);
    return `<section class="card vcard ${x.v.cls}"><h2>${x.icon} ${x.title}</h2>
      <div class="vtop"><div class="vmeter" style="--p:${x.score};--c:${x.v.color}"><b>${x.score}</b><small>/100</small></div>
        <div><div class="vlabel" style="color:${x.v.color}">${x.v.label}</div><div class="note">${L("कुंडली के शास्त्रीय योगों का सम्मिलित संकेत (प्रतिशत नहीं, तुलनात्मक बल)", "Combined indication of the chart's classical factors (relative strength, not a probability)")}</div></div></div>
      <div class="vcols"><div class="vgood"><h4>✅ ${L("सहायक योग", "Supporting factors")}</h4>${x.good.length ? `<ul>${x.good.map((g) => `<li>${g}</li>`).join("")}</ul>` : `<p class="note">—</p>`}</div>
      <div class="vbad"><h4>⚠️ ${L("बाधक योग", "Obstructing factors")}</h4>${x.bad.length ? `<ul>${x.bad.map((g) => `<li>${g}</li>`).join("")}</ul>` : `<p class="note">${L("कोई प्रमुख बाधक योग नहीं।", "No major obstructing factor.")}</p>`}</div></div>
      ${per.length ? `<div class="vtime"><h4>📅 ${L("आने वाला अनुकूल समय (दशा-अन्तर्दशा)", "Coming favourable periods (dasha–antardasha)")}</h4><ul>${per.map((p) => `<li class="${p.now ? "now" : ""}">${p.strong ? "⭐ " : ""}${p.text}${p.now ? L(" ◀ अभी", " ◀ now") : ""}</li>`).join("")}</ul></div>` : ""}
      <div class="vrem"><h4>🙏 ${L("उपाय", "Remedies")}</h4><ul>${x.rem.map((m) => `<li>${m}</li>`).join("")}</ul></div>
      ${x.note ? `<p class="need">ℹ️ ${x.note}</p>` : ""}
      <p class="srcline">📜 ${L("आधार", "Basis")}: ${x.src}</p></section>`;
  }
  function tab(r, nowJd, cur) {
    const items = [santan(r), vivah(r), karya(r, nowJd, cur)];
    return `<section class="card"><h2>🎯 ${L("विशेष विचार — मुख्य प्रश्नों का उत्तर", "Special analysis — answers to the main questions")}</h2>
      <p class="note">${L("संतान, विवाह और कार्यक्षेत्र — तीनों विषयों पर कुंडली के सभी सम्बन्धित भाव, भावेश, कारक, दृष्टि, शाप-योग और वर्तमान दशा-गोचर को एक साथ देखकर सरल निष्कर्ष। हर नियम के साथ उसका ग्रंथ लिखा है।", "Children, marriage and career — a simple conclusion from all related houses, lords, karakas, aspects, curse-yogas and current dasha/transit together. Each rule names its text.")}</p>
      <div class="vsum">${items.map((x) => `<a href="#v-${x.id}" class="vs" style="--c:${x.v.color}"><span>${x.icon}</span><b>${x.title}</b><i>${x.v.label}</i></a>`).join("")}</div></section>`
      + items.map((x) => `<div id="v-${x.id}"></div>` + card(x, r, nowJd)).join("");
  }

  // ---------------- दम्पती संतान विचार (गुण मिलान में) ----------------
  function couple(rB, rG, m) {
    const NA = [L("आदि (वात)", "Aadi (Vata)"), L("मध्य (पित्त)", "Madhya (Pitta)"), L("अन्त्य (कफ)", "Antya (Kapha)")];
    const nd = m.doshas.find((d) => d.id === "nadi");
    const same = m.B.nadi === m.G.nadi;
    const sB = santan(rB, "M"), sG = santan(rG, "F");
    const bj = sB.sphuta.bija, ks = sG.sphuta.kshetra;
    let html = `<section class="card vcard"><h2>👶 ${L("दम्पती संतान विचार (नाड़ी, बीज-क्षेत्र, पंचम भाव)", "Couple's progeny analysis (Nadi, bija–kshetra, 5th house)")}</h2>
      <div class="nadi-box ${same ? (nd && nd.cancelled ? "nb-mid" : "nb-bad") : "nb-good"}">
        <h4>${same ? (nd && nd.cancelled ? "⚠️" : "❗") : "✅"} ${L("नाड़ी कूट", "Nadi koota")}: ${L("वर", "Groom")} ${NA[m.B.nadi]} · ${L("कन्या", "Bride")} ${NA[m.G.nadi]}</h4>
        <p><b>${L("नाड़ी दोष क्या है:", "What Nadi dosha is:")}</b> ${L("27 नक्षत्र तीन नाड़ियों में बँटे हैं — आदि (वात), मध्य (पित्त), अन्त्य (कफ)। वर-कन्या की जन्म-नाड़ी एक हो तो दोनों की प्रकृति एक मानी जाती है; परम्परा में इसे संतान (गर्भ) और स्वास्थ्य के लिए सबसे गम्भीर कूट-दोष कहा गया है — इसलिए नाड़ी को 36 में से सर्वाधिक 8 अंक दिए गए हैं।", "The 27 nakshatras are divided into three nadis — Aadi (Vata), Madhya (Pitta), Antya (Kapha). When the bride and groom share a nadi, their constitutions are considered alike; tradition calls this the most serious koota-dosha for progeny and health — hence Nadi carries the highest 8 of 36 points.")}</p>
        <p><b>${L("इस जोड़ी में:", "In this couple:")}</b> ${same ? (nd ? nd.text : "") : L("दोनों की नाड़ी भिन्न है — नाड़ी दोष नहीं। पूरे 8 गुण मिले।", "Their nadis differ — no Nadi dosha. Full 8 points.")}</p>
        <p class="note">${L("शास्त्रीय परिहार (मुहूर्त-ग्रंथ): (1) राशि एक, नक्षत्र भिन्न; (2) नक्षत्र एक, राशि भिन्न; (3) नक्षत्र एक, चरण भिन्न — इनमें नाड़ी दोष नहीं माना जाता।", "Classical pariharas (muhurta texts): (1) same sign, different nakshatras; (2) same nakshatra, different signs; (3) same nakshatra, different padas — Nadi dosha is not counted in these.")}</p>
        ${same && !(nd && nd.cancelled) ? `<p><b>🙏 ${L("नाड़ी दोष निवारण:", "Nadi dosha remedies:")}</b> ${L("महामृत्युंजय मंत्र का सवा लाख जप (योग्य आचार्य द्वारा), नाड़ी दोष शान्ति पूजा, स्वर्ण-नाड़ी दान/अन्न-गौ दान, विवाह के बाद भी प्रतिवर्ष रुद्राभिषेक।", "1.25 lakh Mahamrityunjaya japa (by a qualified acharya), Nadi dosha shanti puja, gift of a golden nadi / grain / cow, and an annual Rudrabhishek after marriage.")}</p>` : ""}
      </div>
      <div class="vcols">
        <div class="vgood"><h4>👨 ${L("वर — बीज-स्फुट", "Groom — bija sphuta")}</h4><p>${bj.sign} ${L("राशि", "sign")}, ${bj.nav} ${L("नवांश", "navamsa")} — <b>${bj.label}</b></p><p class="note">${L("सूर्य+शुक्र+गुरु का योग; विषम राशि व विषम नवांश में बलवान (फलदीपिका)।", "Sum of Sun+Venus+Jupiter; strong in an odd sign and odd navamsa (Phaladeepika).")}</p><p>${L("पंचम भाव", "5th house")}: <b style="color:${sB.v.color}">${sB.v.label}</b> (${sB.score}/100)</p></div>
        <div class="vgood"><h4>👩 ${L("कन्या — क्षेत्र-स्फुट", "Bride — kshetra sphuta")}</h4><p>${ks.sign} ${L("राशि", "sign")}, ${ks.nav} ${L("नवांश", "navamsa")} — <b>${ks.label}</b></p><p class="note">${L("चन्द्र+मंगल+गुरु का योग; सम राशि व सम नवांश में बलवान (फलदीपिका)।", "Sum of Moon+Mars+Jupiter; strong in an even sign and even navamsa (Phaladeepika).")}</p><p>${L("पंचम भाव", "5th house")}: <b style="color:${sG.v.color}">${sG.v.label}</b> (${sG.score}/100)</p></div>
      </div>
      ${[...sB.bad.filter((x) => x.startsWith("⚠️")).map((x) => L("वर: ", "Groom: ") + x), ...sG.bad.filter((x) => x.startsWith("⚠️")).map((x) => L("कन्या: ", "Bride: ") + x)].map((x) => `<p class="need">${x}</p>`).join("")}
      <p class="need">ℹ️ ${sB.note}</p>
      <p class="srcline">📜 ${L("आधार", "Basis")}: ${L("मुहूर्त-ग्रंथ (नाड़ी कूट), फलदीपिका (बीज-क्षेत्र स्फुट), BPHS (पुत्रभाव, शाप)", "Muhurta texts (Nadi koota), Phaladeepika (bija–kshetra sphuta), BPHS (5th house, curses)")}</p></section>`;
    return html;
  }

  root.Vishesh = { santan, vivah, karya, tab, couple };
})(typeof window !== "undefined" ? window : globalThis);
