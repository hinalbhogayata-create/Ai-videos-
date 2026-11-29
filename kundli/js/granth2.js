/*
 * granth2.js — और ग्रंथों के अनुसार फलादेश (गणना-आधारित, हिन्दी / English)
 *  • लघु पाराशरी: कार्येश शुभ/पाप, योगकारक, राजयोग-सम्बन्ध, मारक
 *  • जैमिनि सूत्र: चर कारक, कारकांश (राशि व ग्रह फल), इष्ट देवता, आरूढ़ लग्न, उपपद
 *  • उत्तर कालामृत: भाव-कारक, "कारको भावनाशाय"
 *  • बृहत् संहिता (अ. 100, नक्षत्र-जातक) व मानसागरी: जन्म-नक्षत्र, वार, तिथि फल
 *  • ताजिक नीलकण्ठी: वर्षफल — वर्ष-प्रवेश, वर्ष-लग्न, मुन्था, मुद्दा दशा
 *  • भृगु नन्दि नाडी: गुरु-गोचर से जन्म-ग्रहों का जागरण (बीते व आने वाले वर्ष)
 *  • लाल किताब: पक्का घर, उच्च/नीच घर व उपाय
 * सभी पाठ मूल ग्रंथों के सिद्धान्तों का स्वयं लिखा सरल भावार्थ है — शब्दशः अनुवाद या प्रति नहीं।
 */
(function (root) {
  "use strict";
  const J = root.Jyotish, A = root.Astro;
  const L = (hi, en) => (root.I18N && root.I18N.lang === "en" ? en : hi);
  const G = (p) => J.GRAHA[p];
  const ORD = (h) => J.ORD(h);
  const RS = (s) => J.RASHI[((s % 12) + 12) % 12];
  const SEVEN = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"];
  const ALL = SEVEN.concat(["Rahu", "Ketu"]);
  const hf = (from, to) => ((to - from + 12) % 12) + 1; // from राशि से to राशि कौन-सा भाव
  const ownH = (r, p) => r.houses.filter((x) => x.lord === p).map((x) => x.h);
  const fdate = (jd, tz) => { const d = new Date((jd - 2440587.5) * 864e5 + (tz || 0) * 60000); return `${String(d.getUTCDate()).padStart(2, "0")}-${String(d.getUTCMonth() + 1).padStart(2, "0")}-${d.getUTCFullYear()}`; };
  const yearOf = (jd, tz) => new Date((jd - 2440587.5) * 864e5 + (tz || 0) * 60000).getUTCFullYear();

  // =============== 1. लघु पाराशरी ===============
  const KENDRA = [1, 4, 7, 10], TRIK = [1, 5, 9], DUH = [3, 6, 11];
  const NAT_BEN = ["Jupiter", "Venus", "Mercury", "Moon"];
  function funcNature(r, p) {
    const own = ownH(r, p);
    const k = own.filter((h) => KENDRA.includes(h) && h !== 1), t = own.filter((h) => TRIK.includes(h) && h !== 1), d = own.filter((h) => DUH.includes(h));
    if (k.length && t.length) return { c: "yk", own };
    if (own.includes(1)) return { c: "shubh", own, why: L("लग्नेश — सदा शुभ", "lagna lord — always benefic") };
    if (t.length && !d.length) return { c: "shubh", own, why: L("त्रिकोणेश", "trikona lord") };
    if (t.length && d.length) return { c: "mishra", own, why: L("त्रिकोणेश भी, त्रिषडाय-स्वामी भी", "rules a trikona and a 3/6/11 house") };
    if (d.length) return { c: "papa", own, why: L("त्रिषडायेश (3/6/11)", "lord of 3/6/11") };
    if (own.includes(8) && !["Sun", "Moon"].includes(p)) return { c: "papa", own, why: L("अष्टमेश", "8th lord") };
    if (k.length) return NAT_BEN.includes(p) ? { c: "sama", own, why: L("केन्द्राधिपति दोष — नैसर्गिक शुभ ग्रह केन्द्रेश होकर शुभता खोता है", "kendradhipati dosha — a natural benefic owning a kendra loses its beneficence") } : { c: "sama-g", own, why: L("नैसर्गिक पाप ग्रह केन्द्रेश होकर पाप-फल छोड़ देता है", "a natural malefic owning a kendra gives up its malefic nature") };
    return { c: "sama", own, why: L("द्वितीय/द्वादश भावेश — संगति के अनुसार फल", "2nd/12th lord — results follow its associations") };
  }
  const FN_LBL = () => ({ yk: L("योगकारक (परम शुभ)", "Yogakaraka (most auspicious)"), shubh: L("शुभ (कार्येश)", "Functional benefic"), mishra: L("मिश्र", "Mixed"), papa: L("पाप (कार्येश)", "Functional malefic"), sama: L("सम", "Neutral"), "sama-g": L("सम (शुभोन्मुख)", "Neutral (leaning good)") });
  const assoc = (r, a, b) => {
    const x = r.planets[a], y = r.planets[b];
    if (x.sign === y.sign) return L("युति", "conjunction");
    if (J.RASHI_LORD[x.sign] === b && J.RASHI_LORD[y.sign] === a) return L("परिवर्तन", "exchange");
    if (hf(x.sign, y.sign) === 7) return L("परस्पर दृष्टि", "mutual aspect");
    return null;
  };
  function laghu(r) {
    const lbl = FN_LBL();
    const rows = SEVEN.map((p) => { const f = funcNature(r, p); return { p, ...f }; });
    const items = [];
    items.push({ title: L("कार्येश ग्रह — इस लग्न के लिए शुभ/पाप", "Functional nature of the planets for this lagna"), good: true,
      text: `<div class="scroll"><table class="g2t"><thead><tr><th>${L("ग्रह", "Planet")}</th><th>${L("भाव-स्वामित्व", "Owns houses")}</th><th>${L("स्वभाव", "Nature")}</th><th>${L("कारण", "Reason")}</th></tr></thead><tbody>${rows.map((x) => `<tr><td><b>${G(x.p)}</b></td><td>${x.own.map(ORD).join(", ")}</td><td><b>${lbl[x.c]}</b></td><td class="note">${x.c === "yk" ? L("एक साथ केन्द्र व त्रिकोण का स्वामी", "owns a kendra and a trikona together") : x.why || ""}</td></tr>`).join("")}</tbody></table></div>
      <p class="note">${L("सिद्धान्त: त्रिकोणेश सदा शुभ; त्रिषडायेश (3, 6, 11) पाप; नैसर्गिक शुभ ग्रह केन्द्रेश हो तो शुभता खोता है, पाप ग्रह केन्द्रेश हो तो पापत्व छोड़ता है; अष्टमेश अशुभ (सूर्य-चन्द्र को यह दोष नहीं); द्वितीय-द्वादशेश संगति अनुसार; केन्द्र व त्रिकोण दोनों का स्वामी योगकारक।", "Principles: trikona lords are always benefic; lords of 3, 6, 11 are malefic; a natural benefic owning a kendra loses beneficence, a malefic owning a kendra loses malice; the 8th lord is inauspicious (not for Sun and Moon); 2nd/12th lords act by association; a lord of both a kendra and a trikona is a yogakaraka.")}</p>` });
    // राजयोग सम्बन्ध
    const kl = [4, 7, 10].map((h) => r.houses[h - 1].lord), tl = [5, 9].map((h) => r.houses[h - 1].lord);
    const ry = [];
    for (const a of new Set(kl)) for (const b of new Set(tl)) { if (a === b) continue; const s = assoc(r, a, b); if (s) ry.push(`${G(a)} (${L("केन्द्रेश", "kendra lord")}) + ${G(b)} (${L("त्रिकोणेश", "trikona lord")}) — ${s}`); }
    const yk = rows.filter((x) => x.c === "yk").map((x) => G(x.p));
    for (const n of ["Rahu", "Ketu"]) { const x = r.planets[n]; if ([1, 4, 7, 10, 5, 9].includes(x.house)) { const w = SEVEN.filter((p) => r.planets[p].sign === x.sign && (tl.includes(p) || kl.includes(p))); if (w.length) ry.push(L(`${G(n)} ${ORD(x.house)} भाव में ${w.map(G).join(", ")} के साथ — राहु/केतु भी योगकारक फल देगा`, `${G(n)} in the ${ORD(x.house)} house with ${w.map(G).join(", ")} — the node also gives yogakaraka results`)); } }
    items.push({ title: L("राजयोग (केन्द्र-त्रिकोण सम्बन्ध)", "Raja yoga (kendra–trikona links)"), good: !!(ry.length || yk.length),
      text: `${yk.length ? `<p>${L(`<b>योगकारक:</b> ${yk.join(", ")} — इसकी दशा-अन्तर्दशा में पद, प्रतिष्ठा व उन्नति।`, `<b>Yogakaraka:</b> ${yk.join(", ")} — its dasha/antardasha brings position, honour and progress.`)}</p>` : ""}${ry.length ? `<ul>${ry.map((x) => `<li>${x}</li>`).join("")}</ul><p>${L("इन ग्रहों की दशा-अन्तर्दशा में राजयोग फलित होता है।", "Raja yoga fructifies in the dashas/antardashas of these planets.")}</p>` : `<p>${L("केन्द्रेश-त्रिकोणेश का प्रत्यक्ष सम्बन्ध नहीं — उन्नति स्व-परिश्रम व दशा-बल से।", "No direct kendra–trikona lord link — progress comes from effort and dasha strength.")}</p>`}` });
    // मारक
    const mk = [...new Set([r.houses[1].lord, r.houses[6].lord, ...r.houses[1].occupants, ...r.houses[6].occupants].filter((p) => SEVEN.includes(p)))];
    items.push({ title: L("मारक ग्रह (स्वास्थ्य-सावधानी के काल)", "Maraka planets (periods for health care)"), good: false,
      text: L(`द्वितीयेश व सप्तमेश तथा इन भावों में बैठे ग्रह मारक: <b>${mk.map(G).join(", ")}</b>। इनकी दशा-अन्तर्दशा (विशेषकर आयु के उत्तरार्ध में) स्वास्थ्य पर ध्यान व उपाय करें — यह मृत्यु का निश्चय नहीं, केवल सावधानी का संकेत है।`, `Lords of the 2nd and 7th and planets in them are marakas: <b>${mk.map(G).join(", ")}</b>. In their dashas (especially later in life) look after health and do remedies — this is a caution, not a prediction of death.`) });
    return { granth: L("लघु पाराशरी (उडुदाय प्रदीप)", "Laghu Parashari (Ududaya Pradeepa)"), author: L("महर्षि पराशर के सिद्धान्तों का सार", "a digest of Parashara's principles"), items };
  }

  // =============== 2. जैमिनि सूत्र ===============
  const CK_NAME = () => [L("आत्मकारक", "Atmakaraka"), L("अमात्यकारक", "Amatyakaraka"), L("भ्रातृकारक", "Bhratrikaraka"), L("मातृकारक", "Matrikaraka"), L("पुत्रकारक", "Putrakaraka"), L("ज्ञातिकारक", "Gnatikaraka"), L("दाराकारक", "Darakaraka")];
  const CK_MEAN = () => [L("आत्मा, जीवन का मुख्य उद्देश्य", "the soul, life's main purpose"), L("कर्म, मन्त्री/सलाहकार, आजीविका", "career, advisers, livelihood"), L("भाई-बहिन, साहस, गुरु", "siblings, courage, teacher"), L("माता, सुख, शिक्षा", "mother, comforts, education"), L("संतान, बुद्धि, शिष्य", "children, intellect, disciples"), L("शत्रु, रोग, प्रतिस्पर्धा", "rivals, disease, competition"), L("जीवनसाथी, साझेदारी", "spouse, partnership")];
  const KKR = () => [L("मेष — छोटे जीवों (चूहे-बिल्ली) से भय; व्यवहार में — छोटी-छोटी बाधाएँ, शीघ्र निर्णय", "Aries — fear from small creatures (rats, cats); in practice small obstacles, quick decisions"), L("वृष — चौपायों से सुख; भूमि, पशु व सुख-साधन", "Taurus — happiness from quadrupeds; land, cattle and comforts"), L("मिथुन — त्वचा/खुजली रोग की सम्भावना; बुद्धि व वाणी", "Gemini — skin ailments possible; intellect and speech"), L("कर्क — जल से भय; भावुकता", "Cancer — danger from water; emotional nature"), L("सिंह — पशुओं (कुत्ते आदि) से भय; स्वाभिमान, नेतृत्व", "Leo — danger from animals (dogs etc.); pride, leadership"), L("कन्या — अग्नि व त्वचा-रोग से सावधानी; विश्लेषण-बुद्धि", "Virgo — care against fire and skin trouble; analytical mind"), L("तुला — व्यापार व लेन-देन में कुशल", "Libra — skilled in trade and dealings"), L("वृश्चिक — सर्प/जल-जन्तु से भय; गूढ़ विद्या", "Scorpio — danger from snakes and water creatures; occult learning"), L("धनु — ऊँचाई/वाहन से गिरने से सावधानी; धर्म व गुरु-भक्ति", "Sagittarius — care against falls from heights/vehicles; dharma, devotion to the guru"), L("मकर — जल-जन्तु, पक्षियों से सम्बन्ध; परिश्रम", "Capricorn — links with aquatic creatures and birds; hard work"), L("कुम्भ — जलाशय, धर्मार्थ कार्य (कुआँ, तालाब बनवाना)", "Aquarius — tanks and charitable works (wells, ponds)"), L("मीन — मोक्ष की ओर रुझान, आध्यात्मिक जीवन", "Pisces — inclination toward liberation, spiritual life")];
  const KKG = () => ({ Sun: L("सूर्य — राज-कार्य/सरकारी सेवा, प्रशासन", "Sun — royal/government service, administration"), Moon: L("चन्द्र — भोग, विद्या, जन-सम्पर्क (शुक्र साथ हो तो विशेष)", "Moon — enjoyment, learning, dealing with people (more so with Venus)"), Mars: L("मंगल — अग्नि, शस्त्र, रसायन या तकनीक से जीविका", "Mars — livelihood from fire, weapons, chemistry or engineering"), Mercury: L("बुध — व्यापार, कला, शिल्प, लेखन व विद्या", "Mercury — trade, arts, crafts, writing and learning"), Jupiter: L("गुरु — धर्म-कर्म, वेद-शास्त्र, अध्यापन", "Jupiter — religious work, scriptures, teaching"), Venus: L("शुक्र — राजकीय पद, भोग-विलास, दीर्घायु", "Venus — official position, luxuries, long life"), Saturn: L("शनि — कुल-परम्परा के व्यवसाय से प्रसिद्धि", "Saturn — fame through the family occupation"), Rahu: L("राहु — धातु, यन्त्र, औषधि/विष, अपरम्परागत कार्य", "Rahu — metals, machines, medicine/poisons, unconventional work"), Ketu: L("केतु — सूक्ष्म बुद्धि, गूढ़ विद्या, व्यापार में चतुराई", "Ketu — subtle intellect, occult learning, shrewdness in trade") });
  const DEVATA = () => ({ Sun: L("शिव", "Shiva"), Moon: L("गौरी (पार्वती)", "Gauri (Parvati)"), Mars: L("स्कन्द (कार्तिकेय) / हनुमान", "Skanda (Kartikeya) / Hanuman"), Mercury: L("विष्णु", "Vishnu"), Jupiter: L("साम्ब सदाशिव", "Samba Sadashiva"), Venus: L("लक्ष्मी", "Lakshmi"), Saturn: L("शनि देव / हनुमान", "Shani Dev / Hanuman"), Rahu: L("दुर्गा", "Durga"), Ketu: L("गणेश", "Ganesha") });
  function arudha(r, h) {
    const s = (r.lagnaSign + h - 1) % 12, lord = J.RASHI_LORD[s], ls = r.planets[lord].sign;
    const n = hf(s, ls); let a = (ls + n - 1) % 12;
    const fromS = hf(s, a);
    if (fromS === 1 || fromS === 7) a = (a + 9) % 12;
    return a;
  }
  function jaimini(r) {
    const ck = SEVEN.slice().sort((a, b) => r.planets[b].deg - r.planets[a].deg);
    const nm = CK_NAME(), mn = CK_MEAN();
    const items = [];
    items.push({ title: L("चर कारक (अंश के क्रम से)", "Chara karakas (by degrees)"), good: true,
      text: `<div class="scroll"><table class="g2t"><thead><tr><th>${L("कारक", "Karaka")}</th><th>${L("ग्रह", "Planet")}</th><th>${L("अंश", "Degree")}</th><th>${L("किसका सूचक", "Signifies")}</th></tr></thead><tbody>${ck.map((p, i) => `<tr><td><b>${nm[i]}</b></td><td>${G(p)}</td><td>${J.RASHI[r.planets[p].sign]} ${r.planets[p].deg.toFixed(1)}°</td><td class="note">${mn[i]}</td></tr>`).join("")}</tbody></table></div>` });
    const AK = ck[0], kk = r.planets[AK].navamsa;
    const inKK = ALL.filter((p) => r.planets[p].navamsa === kk);
    const g = KKG();
    items.push({ title: L(`कारकांश — ${RS(kk)} (आत्मकारक ${G(AK)} का नवांश)`, `Karakamsha — ${RS(kk)} (navamsa of Atmakaraka ${G(AK)})`), good: true,
      text: `<p><b>${L("राशि-फल", "By sign")}:</b> ${KKR()[kk]}.</p>${inKK.length ? `<p><b>${L("कारकांश में ग्रह", "Planets in the karakamsha")}:</b></p><ul>${inKK.map((p) => `<li>${g[p]}</li>`).join("")}</ul>` : `<p class="note">${L("कारकांश में कोई ग्रह नहीं — राशि-फल व कारकांश-स्वामी प्रधान।", "No planet in the karakamsha — the sign and its lord dominate.")}</p>`}` });
    const k12 = (kk + 11) % 12, in12 = ALL.filter((p) => r.planets[p].navamsa === k12);
    const dv = DEVATA(), dp = in12.length ? in12 : [J.RASHI_LORD[k12]];
    items.push({ title: L("इष्ट देवता (कारकांश से द्वादश)", "Ishta devata (12th from the karakamsha)"), good: true,
      text: L(`कारकांश से द्वादश (${RS(k12)}) में ${in12.length ? in12.map(G).join(", ") : `कोई ग्रह नहीं, अतः स्वामी ${G(dp[0])}`} — उपासना हेतु: <b>${dp.map((p) => dv[p]).join(" / ")}</b>।`, `12th from the karakamsha (${RS(k12)}) has ${in12.length ? in12.map(G).join(", ") : `no planet, so its lord ${G(dp[0])}`} — deity for worship: <b>${dp.map((p) => dv[p]).join(" / ")}</b>.`) });
    // आरूढ़ लग्न
    const AL = arudha(r, 1), alH = hf(r.lagnaSign, AL);
    const in11 = ALL.filter((p) => r.planets[p].sign === (AL + 10) % 12), in12a = ALL.filter((p) => r.planets[p].sign === (AL + 11) % 12), inAL = ALL.filter((p) => r.planets[p].sign === AL);
    items.push({ title: L(`आरूढ़ लग्न (पद) — ${RS(AL)}, लग्न से ${ORD(alH)}`, `Arudha lagna — ${RS(AL)}, ${ORD(alH)} from lagna`), good: [1, 4, 5, 7, 9, 10, 11].includes(alH),
      text: [L(`आरूढ़ लग्न संसार में आपकी छवि बताता है। ${[1, 4, 5, 7, 9, 10].includes(alH) ? "केन्द्र/त्रिकोण में होने से प्रतिष्ठा व पहचान अच्छी।" : [6, 8, 12].includes(alH) ? "त्रिक भाव में — छवि बनाने में संघर्ष, परिश्रम से सम्मान।" : "सामान्य प्रतिष्ठा।"}`, `The Arudha lagna shows your image in the world. ${[1, 4, 5, 7, 9, 10].includes(alH) ? "In a kendra/trikona — good reputation." : [6, 8, 12].includes(alH) ? "In a dusthana — effort is needed to build reputation." : "Average reputation."}`),
        inAL.length ? L(` आरूढ़ में ${inAL.map(G).join(", ")} — ${inAL.some((p) => ["Jupiter", "Venus", "Moon", "Mercury"].includes(p)) ? "शुभ ग्रह से धन व यश।" : "पाप ग्रह से कठोर/दबंग छवि।"}`, ` ${inAL.map(G).join(", ")} in the arudha — ${inAL.some((p) => ["Jupiter", "Venus", "Moon", "Mercury"].includes(p)) ? "benefics bring wealth and fame." : "malefics give a tough, forceful image."}`) : "",
        in11.length ? L(` आरूढ़ से 11वें ${in11.map(G).join(", ")} — निरन्तर आय के स्रोत।`, ` ${in11.map(G).join(", ")} in the 11th from it — steady sources of income.`) : "",
        in12a.length ? L(` आरूढ़ से 12वें ${in12a.map(G).join(", ")} — खर्च अधिक।`, ` ${in12a.map(G).join(", ")} in the 12th from it — high expenses.`) : ""].join("") });
    // उपपद
    const UL = arudha(r, 12), ul2 = (UL + 1) % 12, p2 = ALL.filter((p) => r.planets[p].sign === ul2), pu = ALL.filter((p) => r.planets[p].sign === UL);
    const mal2 = p2.filter((p) => ["Saturn", "Mars", "Rahu", "Ketu"].includes(p)), ben2 = p2.filter((p) => ["Jupiter", "Venus", "Mercury", "Moon"].includes(p));
    items.push({ title: L(`उपपद (विवाह-पद) — ${RS(UL)}`, `Upapada (marriage pada) — ${RS(UL)}`), good: !mal2.length || ben2.length > 0,
      text: L(`उपपद जीवनसाथी व दाम्पत्य बताता है। ${pu.length ? `उपपद में ${pu.map(G).join(", ")}। ` : ""}उपपद से द्वितीय (${RS(ul2)}) में ${p2.length ? p2.map(G).join(", ") : "कोई ग्रह नहीं"} — ${mal2.length && !ben2.length ? "पाप ग्रह से दाम्पत्य में तनाव/विलम्ब; धैर्य व उपाय आवश्यक।" : ben2.length ? "शुभ ग्रह से दाम्पत्य स्थिर व सुखी।" : "दाम्पत्य सामान्य।"} दाराकारक ${G(ck[6])} जीवनसाथी के स्वभाव का संकेत देता है।`, `The Upapada shows the spouse and marriage. ${pu.length ? `${pu.map(G).join(", ")} in the Upapada. ` : ""}2nd from it (${RS(ul2)}) has ${p2.length ? p2.map(G).join(", ") : "no planet"} — ${mal2.length && !ben2.length ? "malefics bring strain or delay; patience and remedies help." : ben2.length ? "benefics give a stable, happy marriage." : "an ordinary marriage."} The Darakaraka ${G(ck[6])} indicates the spouse's nature.`) });
    return { granth: L("जैमिनि सूत्र (उपदेश सूत्र)", "Jaimini Sutras (Upadesha Sutras)"), author: L("महर्षि जैमिनि", "Maharshi Jaimini"), items };
  }

  // =============== 3. उत्तर कालामृत ===============
  const BK = { 1: ["Sun"], 2: ["Jupiter"], 3: ["Mars"], 4: ["Moon", "Mercury"], 5: ["Jupiter"], 6: ["Saturn", "Mars"], 7: ["Venus"], 8: ["Saturn"], 9: ["Jupiter", "Sun"], 10: ["Sun", "Mercury", "Jupiter", "Saturn"], 11: ["Jupiter"], 12: ["Saturn"] };
  function uttara(r) {
    const items = [];
    const BN = (h) => L(["तनु", "धन", "सहज", "सुख", "सुत", "रिपु", "जाया", "आयु", "भाग्य", "कर्म", "लाभ", "व्यय"][h - 1], ["self", "wealth", "siblings", "home", "children", "enemies", "spouse", "longevity", "fortune", "career", "gains", "loss"][h - 1]);
    const rows = [];
    for (let h = 1; h <= 12; h++) for (const k of BK[h]) { const x = r.planets[k]; const fromK = hf(x.sign, (r.lagnaSign + h - 1) % 12); rows.push(`<tr><td>${ORD(h)} (${BN(h)})</td><td>${G(k)}</td><td>${ORD(x.house)}</td><td>${x.dignity.label}</td><td class="note">${L(`भाव कारक से ${ORD(fromK)}`, `${ORD(fromK)} from the karaka`)}</td></tr>`); }
    items.push({ title: L("भाव-कारक और उनकी स्थिति", "House significators (bhava karakas) and their placement"), good: true,
      text: `<div class="scroll"><table class="g2t"><thead><tr><th>${L("भाव", "House")}</th><th>${L("कारक", "Karaka")}</th><th>${L("स्थित भाव", "In house")}</th><th>${L("बल", "Dignity")}</th><th>${L("भावात् भावम्", "Bhavat bhavam")}</th></tr></thead><tbody>${rows.join("")}</tbody></table></div><p class="note">${L("कारक बलवान (उच्च/स्वराशि/मित्र) हो तो उस भाव का फल पुष्ट होता है; नीच/शत्रु/अस्त हो तो फल में कमी।", "A strong karaka (exalted/own/friendly) strengthens that house; a weak one (debilitated/enemy/combust) reduces it.")}</p>` });
    const KBN = [["Jupiter", 5, L("गुरु पंचम में — संतान-सुख में विलम्ब/कमी सम्भव (कारको भावनाशाय)", "Jupiter in the 5th — delay or shortfall in children's happiness (karako bhava nashaya)")], ["Venus", 7, L("शुक्र सप्तम में — दाम्पत्य में असन्तोष/अधिक भोग-रुचि सम्भव", "Venus in the 7th — dissatisfaction or excess indulgence in marriage")], ["Mars", 3, L("मंगल तृतीय में — भाई-बहिन से सुख में कमी", "Mars in the 3rd — less comfort from siblings")], ["Moon", 4, L("चन्द्र चतुर्थ में — माता/गृह-सुख में उतार-चढ़ाव", "Moon in the 4th — ups and downs in mother/home happiness")], ["Sun", 9, L("सूर्य नवम में — पिता से मतभेद/दूरी सम्भव", "Sun in the 9th — differences or distance from the father")], ["Jupiter", 2, L("गुरु द्वितीय में — कुटुम्ब-सुख में कमी", "Jupiter in the 2nd — less family happiness")]];
    const hit = KBN.filter(([p, h]) => r.planets[p].house === h);
    const sat8 = r.planets.Saturn.house === 8;
    items.push({ title: L("कारको भावनाशाय (कारक अपने ही भाव में)", "Karako bhava nashaya (karaka in its own house)"), good: !hit.length,
      text: hit.length ? `<ul>${hit.map((x) => `<li>${x[2]}</li>`).join("")}</ul><p class="note">${L("यदि कारक स्वराशि/उच्च हो या शुभ दृष्टि हो तो दोष बहुत कम हो जाता है।", "The fault is much reduced if the karaka is in its own/exalted sign or aspected by benefics.")}</p>` : L("कोई कारक अपने भाव में नहीं — यह दोष नहीं है।", "No karaka sits in its own house — this fault is absent.") + (sat8 ? L(" शनि अष्टम में — अपवाद: दीर्घायु देता है।", " Saturn in the 8th — an exception: it grants long life.") : "") });
    return { granth: L("उत्तर कालामृत", "Uttara Kalamrita"), author: L("कवि कालिदास", "Kalidasa"), items };
  }

  // =============== 4. बृहत् संहिता (नक्षत्र-जातक) व मानसागरी ===============
  const NAKP = [
    ["आभूषण-प्रिय, सुन्दर, लोकप्रिय, कुशल व बुद्धिमान", "fond of ornaments, handsome, popular, skilful and intelligent"],
    ["दृढ़-निश्चयी, सत्यवादी, नीरोग, कुशल व सुखी", "determined, truthful, healthy, skilful and happy"],
    ["तेजस्वी, प्रसिद्ध, भोजन-प्रिय; स्वभाव में तीक्ष्णता", "brilliant, famous, fond of food; sharp in temperament"],
    ["सत्यवादी, पवित्र, मधुरभाषी, स्थिर-बुद्धि व सुन्दर", "truthful, pure, sweet-spoken, steady-minded and handsome"],
    ["चंचल, चतुर, वाक्पटु, उत्साही, धनी व भोगी; कभी-कभी भीरु", "restless, clever, eloquent, enthusiastic, wealthy and pleasure-loving; at times timid"],
    ["गर्वीला, तीव्र स्वभाव; परिश्रम से उन्नति — क्रोध व कृतघ्नता से बचें", "proud, intense; rises by effort — should avoid anger and ingratitude"],
    ["संयमी, सुखी, सुशील, थोड़े में सन्तुष्ट; प्यास अधिक", "self-controlled, happy, good-natured, content with little; often thirsty"],
    ["शान्त, विद्वान, धर्मात्मा, धनी, दानी व सुखी", "calm, learned, virtuous, wealthy, charitable and happy"],
    ["चतुर, गूढ़, कूटनीति में कुशल — संगति व वचन में सावधानी", "shrewd, secretive, skilled in diplomacy — needs care in company and speech"],
    ["धनी, अनेक सेवकों वाला, भोगी, देव-पितृ भक्त, उद्यमी", "wealthy, many servants, enjoys life, devoted to gods and ancestors, enterprising"],
    ["मधुरभाषी, दानी, सुन्दर, भ्रमण-प्रिय, राज-सेवी", "sweet-spoken, generous, handsome, fond of travel, serves authority"],
    ["लोकप्रिय, विद्या से धन कमाने वाला, सुखी व भोगी", "popular, earns by learning, happy and enjoys life"],
    ["उद्यमी, चतुर, साहसी; हाथ के कौशल में निपुण", "enterprising, clever, bold; skilled with the hands"],
    ["रंगीन वस्त्र-माला प्रिय, सुन्दर नेत्र व शरीर", "fond of colourful clothes and garlands, beautiful eyes and body"],
    ["विनम्र, व्यापारी, दयालु, मधुरभाषी व धर्मात्मा", "humble, a trader, compassionate, sweet-spoken and virtuous"],
    ["तेजस्वी, वाणी-चतुर, महत्वाकांक्षी; ईर्ष्या व लोभ से बचें", "bright, clever in speech, ambitious; should avoid jealousy and greed"],
    ["धनी, परदेश-वासी/भ्रमणशील, भूख सहन न करने वाला", "wealthy, lives or travels abroad, cannot bear hunger"],
    ["कम मित्र, सन्तोषी, धर्मात्मा, किन्तु अधिक क्रोधी", "few friends, contented, virtuous, but very angry"],
    ["स्वाभिमानी, धनी, सुखी, अहिंसक, स्थिर व भोगी", "proud, wealthy, happy, harmless, steady and luxurious"],
    ["स्वाभिमानी, सच्चा मित्र, सुयोग्य जीवनसाथी", "proud, a faithful friend, with a worthy spouse"],
    ["विनम्र, धर्मात्मा, अनेक मित्र, कृतज्ञ व लोकप्रिय", "humble, virtuous, many friends, grateful and popular"],
    ["समृद्ध, विद्वान, उदार जीवनसाथी, प्रसिद्ध", "prosperous, learned, a generous spouse, famous"],
    ["उदार, शूर, धनी, संगीत-प्रिय", "generous, brave, wealthy, fond of music"],
    ["सत्यवादी, स्पष्टवक्ता, शत्रुजयी, साहसी", "truthful, outspoken, conquers enemies, adventurous"],
    ["चतुर, मितव्ययी; चिन्ता अधिक — धन-व्यय में सावधानी", "clever, frugal; prone to worry — careful with spending"],
    ["वक्ता, सुखी, संतानवान, शत्रुजयी, धर्मात्मा", "a good speaker, happy, with children, conquers enemies, virtuous"],
    ["सुडौल शरीर, लोकप्रिय, शूर, पवित्र व धनी", "well-formed body, popular, brave, pure and wealthy"],
  ];
  const VAARP = [["तेजस्वी, उत्साही, पित्त-प्रकृति, स्वाभिमानी", "radiant, enthusiastic, bilious constitution, self-respecting"], ["सौम्य, मधुरभाषी, सुन्दर, भावुक", "gentle, sweet-spoken, handsome, emotional"], ["साहसी, पराक्रमी, शीघ्र क्रोधी", "bold, valiant, quick to anger"], ["बुद्धिमान, वाणी-कुशल, व्यापार-निपुण", "intelligent, skilled in speech and trade"], ["विद्वान, धर्मपरायण, सम्मानित", "learned, religious, respected"], ["सुन्दर, कला-प्रेमी, भोग-प्रिय", "handsome, art-loving, fond of comforts"], ["परिश्रमी, धैर्यवान, कष्ट-सहिष्णु", "hard-working, patient, enduring"]];
  const TITHIG = [["नन्दा (1, 6, 11) — आनन्दी, कलाप्रिय, सम्मानित", "Nanda (1, 6, 11) — joyful, art-loving, respected"], ["भद्रा (2, 7, 12) — सज्जन, बन्धु-प्रिय, धनी", "Bhadra (2, 7, 12) — gentle, loved by relatives, wealthy"], ["जया (3, 8, 13) — विजयी, साहसी, शत्रुजयी", "Jaya (3, 8, 13) — victorious, bold, conquers rivals"], ["रिक्ता (4, 9, 14) — तर्कशील, परिश्रमी; धन-संचय में प्रयास आवश्यक", "Rikta (4, 9, 14) — logical, hard-working; saving money needs effort"], ["पूर्णा (5, 10, 15) — पूर्ण-मनोरथ, धनी, विद्वान", "Purna (5, 10, 15) — fulfilled, wealthy, learned"]];
  function janmaPhal(r) {
    const en = root.I18N && root.I18N.lang === "en", i = en ? 1 : 0;
    const nk = r.moonNk, wd = new Date(Date.UTC(r.input.year, r.input.month - 1, r.input.day)).getUTCDay();
    const tn = r.panchang.tithiNum, t15 = ((tn - 1) % 15) + 1;
    const items = [
      { title: L(`जन्म-नक्षत्र ${nk.name} — फल`, `Birth nakshatra ${nk.name} — result`), good: true, text: `${NAKP[nk.idx][i]}${L("।", ".")} <span class="note">${L("(चन्द्रमा का नक्षत्र — स्वभाव का मूल)", "(the Moon's nakshatra — the root of temperament)")}</span>` },
      { title: L(`जन्म-वार ${r.panchang.vaar} — फल`, `Weekday of birth ${r.panchang.vaar} — result`), good: true, text: `${VAARP[wd][i]}${L("।", ".")}` },
      { title: L(`जन्म-तिथि ${r.panchang.tithi} — फल`, `Tithi of birth ${r.panchang.tithi} — result`), good: (t15 - 1) % 5 !== 3, text: `${TITHIG[(t15 - 1) % 5][i]}${L("।", ".")} ${r.panchang.paksha === L("शुक्ल", "Shukla") || /शुक्ल|Shukla/.test(r.panchang.paksha) ? L("शुक्ल पक्ष — बढ़ता चन्द्र, उत्तरोत्तर उन्नति।", "Shukla paksha — waxing Moon, steady growth.") : L("कृष्ण पक्ष — गम्भीर, अन्तर्मुखी स्वभाव।", "Krishna paksha — serious, introspective nature.")}` },
    ];
    return { granth: L("बृहत् संहिता (अ. 100 नक्षत्र-जातक) एवं मानसागरी — जन्म-पंचांग फल", "Brihat Samhita (ch. 100, Nakshatra-jataka) & Mansagari — results of the birth panchang"), author: L("आचार्य वराहमिहिर; मानसागरी", "Varahamihira; Mansagari"), items };
  }

  // =============== 5. ताजिक नीलकण्ठी — वर्षफल ===============
  const sunAt = (jd) => A.siderealPositionsAt(jd).Sun;
  function varshaPravesh(r, n) {
    const s0 = r.chart.planets.Sun.lon;
    let jd = r.chart.jd + n * 365.25636;
    for (let k = 0; k < 6; k++) { const d = A.norm(s0 - sunAt(jd) + 180) - 180; jd += d / 0.9856; }
    return jd;
  }
  const MUNTHA = () => [L("सम्मान, स्वास्थ्य, नए कार्य का आरम्भ", "honour, health, new beginnings"), L("धन-लाभ, कुटुम्ब-सुख", "monetary gain, family happiness"), L("पराक्रम, भाई-बहिन से लाभ, यात्रा", "courage, gains from siblings, travel"), L("घर/सम्पत्ति की चिन्ता, मन अशान्त", "worry about home/property, unrest of mind"), L("संतान-सुख, बुद्धि, प्रसन्नता", "joy from children, intellect, happiness"), L("रोग, शत्रु, ऋण से सावधानी", "care against illness, enemies, debt"), L("यात्रा, दाम्पत्य में मतभेद", "travel, differences in marriage"), L("भय, रोग, अचानक हानि — विशेष सावधानी", "fear, illness, sudden loss — special care"), L("भाग्योदय, धर्म-कर्म, तीर्थ", "rise of fortune, religious deeds, pilgrimage"), L("पद-प्रतिष्ठा, राज-कृपा, उन्नति", "position, favour of authority, progress"), L("लाभ, इच्छापूर्ति, सफलता", "gains, fulfilment of wishes, success"), L("खर्च, हानि, दूर-यात्रा", "expenses, losses, distant travel")];
  const MUDDA = [["Sun", 18], ["Moon", 30], ["Mars", 21], ["Rahu", 54], ["Jupiter", 48], ["Saturn", 57], ["Mercury", 51], ["Ketu", 21], ["Venus", 60]];
  function varshaOne(r, n) {
    const jd = varshaPravesh(r, n), tz = r.input.tzOffsetMin;
    const ay = A.ayanamsaLahiri(jd), asc = A.norm(A.ascendantTropical(jd, r.input.lat, r.input.lon).asc - ay), vl = Math.floor(asc / 30);
    const pos = A.siderealPositionsAt(jd);
    const vh = (p) => hf(vl, Math.floor(pos[p] / 30));
    const mun = (r.lagnaSign + n) % 12, mh = hf(vl, mun), ml = J.RASHI_LORD[mun];
    const good = [1, 2, 3, 5, 9, 10, 11].includes(mh);
    // मुद्दा दशा
    const rem = (r.moonNk.idx + 1 + n - 2) % 9, st = rem === 0 ? 8 : rem - 1;
    let t = jd; const md = [];
    for (let k = 0; k < 9; k++) { const [p, d] = MUDDA[(st + k) % 9]; md.push({ p, s: t, e: t + d * 365.25636 / 360 }); t += d * 365.25636 / 360; }
    return { n, jd, vl, mun, mh, ml, good, pos, vh, md, tz };
  }
  function varsha(r, nowJd) {
    const Y = 365.25636;
    let n = Math.floor((nowJd - r.chart.jd) / Y); if (n < 0) n = 0;
    let v = varshaOne(r, n);
    if (v.jd > nowJd && n > 0) v = varshaOne(r, n - 1);
    const nx = varshaOne(r, v.n + 1);
    const mp = MUNTHA();
    const block = (v, cur) => {
      const plist = ALL.map((p) => `${G(p)} ${ORD(v.vh(p))}`).join(", ");
      const mdRows = v.md.map((x) => `<tr class="${cur && x.s <= nowJd && nowJd < x.e ? "now" : ""}"><td>${G(x.p)}</td><td>${fdate(x.s, v.tz)} – ${fdate(x.e, v.tz)}</td></tr>`).join("");
      return `<p>${L(`<b>वर्ष-प्रवेश:</b> ${fdate(v.jd, v.tz)} (आयु का ${v.n + 1}वाँ वर्ष आरम्भ) · <b>वर्ष-लग्न:</b> ${RS(v.vl)} (स्वामी ${G(J.RASHI_LORD[v.vl])})`, `<b>Varsha pravesh:</b> ${fdate(v.jd, v.tz)} (start of year ${v.n + 1} of life) · <b>Varsha lagna:</b> ${RS(v.vl)} (lord ${G(J.RASHI_LORD[v.vl])})`)}</p>
        <p>${L(`<b>मुन्था:</b> ${RS(v.mun)} — वर्ष-लग्न से ${ORD(v.mh)} भाव, स्वामी ${G(v.ml)} (${ORD(v.vh(v.ml))} भाव में)। फल: <b>${mp[v.mh - 1]}</b>।`, `<b>Muntha:</b> ${RS(v.mun)} — ${ORD(v.mh)} house from the varsha lagna, lord ${G(v.ml)} (in the ${ORD(v.vh(v.ml))}). Result: <b>${mp[v.mh - 1]}</b>.`)}</p>
        <p class="note">${L("वर्ष-कुंडली में ग्रह (भाव)", "Planets in the annual chart (house)")}: ${plist}</p>
        <div class="scroll"><table class="g2t"><thead><tr><th>${L("मुद्दा दशा", "Mudda dasha")}</th><th>${L("अवधि", "Period")}</th></tr></thead><tbody>${mdRows}</tbody></table></div>`;
    };
    return { granth: L("ताजिक नीलकण्ठी — वर्षफल", "Tajika Neelakanthi — Varshaphal (annual chart)"), author: L("आचार्य नीलकण्ठ", "Neelakantha"),
      note: L("सूर्य जब जन्म के राशि-अंश पर लौटता है, उसी क्षण की कुंडली उस वर्ष का फल बताती है। मुन्था हर वर्ष एक राशि आगे बढ़ती है; मुद्दा दशा (विंशोत्तरी का 360 दिनों में संक्षिप्त रूप) वर्ष के भीतर के समय बताती है। गणना जन्म-स्थान के लिए।", "The chart cast when the Sun returns to its birth longitude describes that year. The Muntha moves one sign each year; the Mudda dasha (Vimshottari compressed into 360 days) times events within the year. Calculated for the birthplace."),
      items: [
        { title: L(`चालू वर्ष (${yearOf(v.jd, v.tz)}–${yearOf(nx.jd, v.tz)})`, `Current year (${yearOf(v.jd, v.tz)}–${yearOf(nx.jd, v.tz)})`), good: v.good, text: block(v, true) },
        { title: L(`अगला वर्ष (${yearOf(nx.jd, v.tz)}–${yearOf(nx.jd, v.tz) + 1})`, `Next year (${yearOf(nx.jd, v.tz)}–${yearOf(nx.jd, v.tz) + 1})`), good: nx.good, text: block(nx, false) },
      ] };
  }

  // =============== 6. भृगु नन्दि नाडी — गुरु गोचर से ग्रह-जागरण ===============
  const BNN = (fem) => ({
    Sun: L("पिता, सरकार, पद व मान-सम्मान से जुड़े प्रसंग; करियर में नई दिशा", "events of father, government, position and honour; a new direction in career"),
    Moon: L("माता, मन, घर व जन-सम्पर्क से जुड़े प्रसंग; यात्रा", "events of mother, mind, home and public; travel"),
    Mars: fem ? L("पति/विवाह-प्रसंग, भूमि-भवन, भाई-बहिन", "husband/marriage events, land and house, siblings") : L("भूमि-भवन, भाई-बहिन, साहसिक कार्य", "land and house, siblings, bold ventures"),
    Mercury: L("शिक्षा, मित्र, व्यापार, लेखन व संवाद", "education, friends, trade, writing and communication"),
    Jupiter: L("स्वयं के जीवन में नया अध्याय (गुरु-प्रत्यावर्तन): ज्ञान, संतान, धर्म", "a new chapter in one's own life (Jupiter return): knowledge, children, dharma"),
    Venus: fem ? L("सुख-सुविधा, वाहन, कला, स्त्री-वर्ग से लाभ", "comforts, vehicles, arts, gains through women") : L("विवाह/पत्नी से जुड़े प्रसंग, वाहन, सुख-सुविधा", "marriage/wife events, vehicles, comforts"),
    Saturn: L("नौकरी/कर्म में परिवर्तन, स्थायित्व, सेवक व परिश्रम का फल", "change or stability in job/work, the fruit of hard work"),
    Rahu: L("विदेश, अपरम्परागत अवसर, अचानक परिवर्तन", "foreign links, unconventional chances, sudden changes"),
    Ketu: L("वैराग्य, आध्यात्मिकता, पुराने बन्धनों से मुक्ति; छोटे नुकसान", "detachment, spirituality, release from old ties; minor losses"),
  });
  function jupSegments(fromJd, toJd) {
    const seg = []; let cur = null;
    for (let jd = fromJd; jd <= toJd; jd += 4) {
      const s = Math.floor(A.siderealPositionsAt(jd).Jupiter / 30);
      if (!cur || cur.s !== s) { if (cur) { cur.e = jd; seg.push(cur); } cur = { s, b: jd }; }
    }
    if (cur) { cur.e = toJd; seg.push(cur); }
    // वक्री होकर लौटने से बने टुकड़े जोड़ें (एक ही राशि, 240 दिन के भीतर)
    const out = [];
    for (const x of seg.filter((x) => x.e - x.b > 25)) {
      const l = out[out.length - 1];
      if (l && l.s === x.s && x.b - l.e < 240) l.e = x.e;
      else out.push({ ...x });
    }
    return out;
  }
  function bnnEvents(r, fromJd, toJd) {
    const fem = r.input.gender === "F", T = BNN(fem), out = [];
    for (const sg of jupSegments(fromJd, toJd)) {
      const hits = ALL.filter((p) => r.planets[p].sign === sg.s);
      if (hits.length) out.push({ s: sg.b, e: sg.e, sign: sg.s, hits, text: hits.map((p) => `<b>${G(p)}</b>: ${T[p]}`).join("; ") });
    }
    return out;
  }
  function bnn(r, nowJd) {
    const tz = r.input.tzOffsetMin, b = r.chart.jd, fem = r.input.gender === "F";
    const ev = bnnEvents(r, Math.max(b, nowJd - 365.25 * 24), nowJd + 365.25 * 12);
    const rows = ev.map((x) => `<tr class="${x.s <= nowJd && nowJd < x.e ? "now" : x.e < nowJd ? "past" : ""}"><td>${yearOf(x.s, tz)}–${yearOf(x.e, tz)}</td><td class="hide-sm">${fdate(x.s, tz)} – ${fdate(x.e, tz)}</td><td>${L(`गुरु ${RS(x.sign)} में`, `Jupiter in ${RS(x.sign)}`)}: ${x.text}${x.e < nowJd ? L(" — <i>हुआ होगा</i>", " — <i>likely happened</i>") : x.s <= nowJd ? L(" — <i>अभी</i>", " — <i>now</i>") : ""}</td></tr>`).join("");
    return { granth: L("भृगु नन्दि नाडी — गुरु-गोचर से जीवन-प्रसंग", "Bhrigu Nandi Nadi — life events from Jupiter's transit"), author: L("नाडी परम्परा (प्रकाशित सिद्धान्त)", "Nadi tradition (published principles)"),
      note: L(`नाडी सिद्धान्त: गोचर का गुरु (${fem ? "स्त्री-जातक में शुक्र स्वयं का, मंगल पति का सूचक" : "पुरुष-जातक में गुरु स्वयं का, शुक्र पत्नी का सूचक"}) जिस जन्म-ग्रह की राशि से गुजरता है, उस ग्रह के कारकत्व वाले प्रसंग जाग्रत होते हैं। मूल ताड़पत्र-ग्रंथ अप्रकाशित हैं — यहाँ केवल प्रकाशित नाडी-सिद्धान्त प्रयुक्त।`, `Nadi principle: when transiting Jupiter (${fem ? "for women Venus signifies the native and Mars the husband" : "for men Jupiter signifies the native and Venus the wife"}) passes over the sign of a natal planet, that planet's significations come alive. The original palm-leaf texts are unpublished — only the published Nadi principles are used here.`),
      items: [{ title: L("बीते 24 व आने वाले 12 वर्ष", "The last 24 and the next 12 years"), good: true, text: `<div class="scroll"><table class="g2t"><thead><tr><th>${L("वर्ष", "Years")}</th><th class="hide-sm">${L("अवधि", "Period")}</th><th>${L("जाग्रत प्रसंग", "Events activated")}</th></tr></thead><tbody>${rows}</tbody></table></div>` }] };
  }

  // =============== 7. लाल किताब ===============
  const LK = {
    Sun: { pakka: [1], ucha: 1, neech: 7, up: L("सूर्य को ताँबे के लोटे से जल चढ़ाएँ, पिता/बड़ों का आदर करें; बहते जल में ताँबे का सिक्का प्रवाहित करें।", "Offer water to the Sun from a copper pot, respect father/elders; float a copper coin in flowing water.") },
    Moon: { pakka: [4], ucha: 2, neech: 8, up: L("माता का आशीर्वाद लें, चाँदी धारण करें, चाँदी के पात्र में जल/दूध पिएँ।", "Take your mother's blessings, wear silver, drink water/milk from a silver vessel.") },
    Mars: { pakka: [3, 8], ucha: 10, neech: 4, up: L("मंगलवार को बहते जल में बताशे/रेवड़ी प्रवाहित करें, भाइयों की सहायता करें, हनुमान जी की उपासना।", "On Tuesdays float sugar sweets in flowing water, help your brothers, worship Hanuman.") },
    Mercury: { pakka: [7], ucha: 6, neech: 12, up: L("गाय को हरा चारा दें, बहन/बेटी/बुआ का सम्मान करें, हरे रंग का दान।", "Feed green fodder to a cow, respect sisters/daughters/aunts, donate green items.") },
    Jupiter: { pakka: [2, 5, 9, 12], ucha: 4, neech: 10, up: L("माथे पर केसर/हल्दी का तिलक, गुरु व बुजुर्गों की सेवा, पीपल को जल।", "Apply a saffron/turmeric tilak, serve teachers and elders, water a peepal tree.") },
    Venus: { pakka: [7], ucha: 12, neech: 6, up: L("जीवनसाथी का सम्मान, गाय को भोजन, स्वच्छता व सुगन्ध का प्रयोग।", "Respect your spouse, feed a cow, keep clean and use fragrance.") },
    Saturn: { pakka: [8, 10], ucha: 7, neech: 1, up: L("शनिवार को सरसों का तेल दान, कौवों/मजदूरों को भोजन, मद्य-मांस से दूरी।", "Donate mustard oil on Saturdays, feed crows/labourers, stay away from alcohol and meat.") },
    Rahu: { pakka: [12], up: L("बहते जल में जौ/कोयला प्रवाहित करें, सिर पर चोटी/ढका रखें, ससुराल से सम्बन्ध मधुर रखें।", "Float barley/coal in flowing water, keep the head covered, keep good relations with in-laws.") },
    Ketu: { pakka: [6], up: L("कुत्ते को रोटी खिलाएँ, दो-रंगी कम्बल का दान, गणेश जी की उपासना।", "Feed a dog, donate a two-coloured blanket, worship Ganesha.") },
  };
  function lalKitab(r) {
    const rows = ALL.map((p) => {
      const h = r.planets[p].house, x = LK[p];
      const st = x.ucha === h ? L("उच्च घर — शुभ", "exalted house — good") : x.neech === h ? L("नीच घर — उपाय करें", "debilitated house — do remedies") : x.pakka.includes(h) ? L("पक्का घर — बलवान", "permanent house — strong") : L("सामान्य", "ordinary");
      const need = x.neech === h || ((p === "Rahu" || p === "Ketu") && [1, 5, 7, 8, 9].includes(h)) || (r.strength && r.strength[p] < 40);
      return `<tr><td><b>${G(p)}</b></td><td>${ORD(h)}</td><td>${x.pakka.map(ORD).join(", ")}</td><td>${st}</td><td class="note">${need ? x.up : "—"}</td></tr>`;
    }).join("");
    return { granth: L("लाल किताब", "Lal Kitab"), author: L("पं. रूपचन्द जोशी (1939–1952)", "Pt. Roop Chand Joshi (1939–1952)"),
      note: L("लाल किताब में भाव स्थिर माने जाते हैं (पहला घर मेष); ग्रह जिस घर में बैठा, उसी से फल व उपाय। उपाय सरल, सस्ते व व्यवहारिक हैं — 40–43 दिन लगातार करें। उपाय केवल उन ग्रहों के लिए दिए हैं जो नीच घर में या निर्बल हैं।", "Lal Kitab treats the houses as fixed (1st house = Aries); results and remedies follow the house a planet occupies. Remedies are simple and practical — do them for 40–43 days. Remedies are given only for planets in their debilitated house or weak."),
      items: [{ title: L("ग्रह — घर, पक्का घर व उपाय", "Planets — house, permanent house and remedies"), good: true, text: `<div class="scroll"><table class="g2t"><thead><tr><th>${L("ग्रह", "Planet")}</th><th>${L("घर", "House")}</th><th>${L("पक्का घर", "Pakka ghar")}</th><th>${L("स्थिति", "Status")}</th><th>${L("उपाय", "Remedy")}</th></tr></thead><tbody>${rows}</tbody></table></div>` }] };
  }

  // =============== ग्रंथ-सूची: कौन-सा ग्रंथ कहाँ प्रयुक्त ===============
  function catalog() {
    const U = L("प्रयुक्त", "used"), B = L("आधार", "basis"), N = L("लागू नहीं", "not applicable");
    const rows = [
      [L("जातक (फलादेश)", "Jataka (predictive)"), [
        [L("बृहत् पाराशर होरा शास्त्र", "Brihat Parashara Hora Shastra"), U, L("भावेश फल, अष्टकवर्ग, दशा-फल, योग", "house-lord results, ashtakavarga, dasha results, yogas")],
        [L("लघु पाराशरी", "Laghu Parashari"), U, L("कार्येश, योगकारक, राजयोग, मारक", "functional nature, yogakaraka, raja yoga, maraka")],
        [L("बृहज्जातक / लघुजातक", "Brihat Jataka / Laghu Jataka"), U, L("कर्माजीव, नाभस योग, सूर्य-राशि फल", "livelihood, nabhasa yogas, Sun-sign results")],
        [L("सारावली", "Saravali"), U, L("ग्रह-युति फल", "planetary conjunctions")],
        [L("फलदीपिका", "Phaladeepika"), U, L("भाव-फल, योग, दशा (अ. 19–20)", "house results, yogas, dashas (ch. 19–20)")],
        [L("जातक पारिजात", "Jataka Parijata"), U, L("लग्नाधि, कर्तरी, कहल योग", "lagnadhi, kartari, kahala yogas")],
        [L("उत्तर कालामृत", "Uttara Kalamrita"), U, L("भाव-कारक, कारको भावनाशाय", "bhava karakas, karako bhava nashaya")],
        [L("भृगु सूत्र", "Bhrigu Sutras"), U, L("ग्रह-भाव फल (9×12)", "planets in houses (9×12)")],
        [L("जैमिनि सूत्र", "Jaimini Sutras"), U, L("चर कारक, कारकांश, इष्ट देवता, आरूढ़, उपपद", "chara karakas, karakamsha, ishta devata, arudha, upapada")],
        [L("मानसागरी", "Mansagari"), U, L("जन्म-नक्षत्र, वार, तिथि फल; लग्न-फल", "birth nakshatra, weekday, tithi; lagna results")],
        [L("सर्वार्थ चिन्तामणि, चमत्कार चिन्तामणि, भावार्थ रत्नाकर, होरा सार, जातक तत्त्व/भरणम्/अलंकार, यवन जातक, कृष्णीयम्, संकेत निधि", "Sarvartha Chintamani, Chamatkara Chintamani, Bhavartha Ratnakara, Hora Sara, Jataka Tattva/Bharanam/Alankara, Yavana Jataka, Krishneeyam, Sanketa Nidhi"), B, L("इनके भाव/योग सिद्धान्त ऊपर के ग्रंथों से मेल खाते हैं — वही नियम प्रयुक्त", "their house and yoga principles match the texts above — the same rules are applied")],
      ]],
      [L("प्रश्न", "Prashna"), [[L("प्रश्न मार्ग, षट्पञ्चाशिका, ताजिक नीलकण्ठी (प्रश्न तन्त्र)", "Prashna Marga, Shatpanchashika, Tajika Neelakanthi (Prashna Tantra)"), U, L("प्रश्न कुंडली उपकरण में", "in the Prashna Kundli tool")], [L("प्रश्न भूषण, प्रश्न ज्ञान, दैवज्ञ वल्लभ", "Prashna Bhushan, Prashna Jnana, Daivajna Vallabha"), B, L("वही लग्न-चन्द्र-इत्थशाल सिद्धान्त", "the same lagna/Moon/ithasala principles")], [L("स्वरोदय शास्त्र", "Swarodaya Shastra"), N, L("प्रश्नकर्ता के श्वास पर आधारित — प्रत्यक्ष ही सम्भव", "depends on the querent's breath — only in person")]]],
      [L("ताजिक / वर्षफल", "Tajika / Varshaphal"), [[L("ताजिक नीलकण्ठी, ताजिक सार, वर्षफल पद्धति", "Tajika Neelakanthi, Tajika Sara, Varshaphala Paddhati"), U, L("वर्ष-प्रवेश, वर्ष-लग्न, मुन्था, मुद्दा दशा", "varsha pravesh, varsha lagna, muntha, mudda dasha")]]],
      [L("मुहूर्त", "Muhurta"), [[L("मुहूर्त चिन्तामणि", "Muhurta Chintamani"), U, L("मुहूर्त उपकरण का मुख्य आधार", "main basis of the Muhurta tool")], [L("मुहूर्त मार्तण्ड, मुहूर्त पारिजात, मुहूर्त माला, कालप्रकाशिका, राज मार्तण्ड", "Muhurta Martanda, Muhurta Parijata, Muhurta Mala, Kalaprakashika, Raja Martanda"), B, L("तिथि-नक्षत्र-लग्न शुद्धि के समान नियम; पंचांगों से मिलान", "same tithi/nakshatra/lagna rules; checked against panchangs")]]],
      [L("नाडी", "Nadi"), [[L("भृगु नन्दि नाडी", "Bhrigu Nandi Nadi"), U, L("गुरु-गोचर से प्रसंग", "events from Jupiter's transit")], [L("भृगु संहिता, चन्द्रकला नाडी, सप्तर्षि, ध्रुव, गुरु-शुक्र-अगस्त्य नाडी", "Bhrigu Samhita, Chandra Kala Nadi, Saptarishi, Dhruva, Guru/Shukra/Agastya Nadi"), N, L("मूल ताड़पत्र अप्रकाशित/व्यक्तिगत — गणना से नहीं बन सकते", "original palm leaves are unpublished/personal — cannot be computed")]]],
      [L("लाल किताब", "Lal Kitab"), [[L("लाल किताब (5 खण्ड, 1939–1952)", "Lal Kitab (5 volumes, 1939–1952)"), U, L("पक्का घर, उच्च/नीच घर, उपाय", "pakka ghar, exalted/debilitated house, remedies")]]],
      [L("संहिता", "Samhita"), [[L("बृहत् संहिता", "Brihat Samhita"), U, L("अ. 100 नक्षत्र-जातक", "ch. 100 nakshatra-jataka")], [L("गर्ग, पराशर, नारद संहिता; अथर्ववेद परिशिष्ट", "Garga, Parashara, Narada Samhita; Atharvaveda Parishishta"), N, L("देश-काल (मेदिनी) ज्योतिष — व्यक्तिगत कुंडली हेतु नहीं", "mundane astrology — not for a personal chart")]]],
      [L("सामुद्रिक", "Samudrika"), [[L("सामुद्रिक शास्त्र/तिलक, हस्त सामुद्रिक, रमल", "Samudrika Shastra/Tilaka, Hasta Samudrika, Ramal"), N, L("हस्त-रेखा/शरीर-लक्षण/पासे चाहिए — जन्म-विवरण से नहीं", "need palm lines/body marks/dice — not birth data")], [L("रावण संहिता", "Ravana Samhita"), B, L("उपाय-परम्परा (दोष-निवारण में)", "remedial tradition (in dosha remedies)")]]],
      [L("सिद्धान्त (गणित)", "Siddhanta (astronomy)"), [[L("सूर्य सिद्धान्त, आर्यभटीय, ब्राह्मस्फुट, पञ्चसिद्धान्तिका, सिद्धान्त शिरोमणि", "Surya Siddhanta, Aryabhatiya, Brahmasphuta, Panchasiddhantika, Siddhanta Shiromani"), B, L("ग्रह-स्पष्ट दृक्-सिद्ध आधुनिक गणित (लाहिरी अयनांश) से — आज के सभी पंचांगों की तरह", "positions from modern drik calculation (Lahiri ayanamsa) — like all present-day panchangs")]]],
      [L("आधुनिक ग्रंथ", "Modern works"), [[L("बी.वी. रमन, के.एस. कृष्णमूर्ति (KP), संजय रथ, के.एन. राव", "B.V. Raman, K.S. Krishnamurti (KP), Sanjay Rath, K.N. Rao"), B, L("कॉपीराइट पुस्तकें — पाठ नहीं लिया; इनके बताए शास्त्रीय योग/दशा-नियम ऊपर के मूल ग्रंथों से ही प्रयुक्त", "copyrighted books — text not copied; the classical yoga/dasha rules they explain are applied from the original texts")]]],
      [L("पाश्चात्य", "Western"), [[L("टेट्राबिब्लोस, वेटियस वेलेंस, फर्मिकस, डोरोथियस, विलियम लिली", "Tetrabiblos, Vettius Valens, Firmicus, Dorotheus, William Lilly"), N, L("सायन (ट्रॉपिकल) पद्धति — यह कुंडली वैदिक निरयण पद्धति पर है", "tropical system — this kundli follows the Vedic sidereal system")]]],
    ];
    return `<section class="card g2-cat"><h2>${L("ग्रंथ-सूची — कौन-सा ग्रंथ कैसे प्रयुक्त", "List of texts — how each is used")}</h2>
      <p class="note">${L("सभी फल मूल ग्रंथों के सिद्धान्तों का सरल भावार्थ है, शब्दशः अनुवाद नहीं। जिन ग्रंथों के लिए जन्म-विवरण पर्याप्त नहीं (जैसे हस्त-रेखा) या जो उपलब्ध नहीं (नाडी ताड़पत्र), वे स्पष्ट लिखे हैं।", "All results are plain summaries of the principles of the original texts, not literal translations. Texts that cannot work from birth data (e.g. palmistry) or are unavailable (Nadi palm leaves) are marked clearly.")}</p>
      <div class="scroll"><table class="g2t"><thead><tr><th>${L("वर्ग", "Group")}</th><th>${L("ग्रंथ", "Text")}</th><th>${L("स्थिति", "Status")}</th><th>${L("किस रूप में", "How")}</th></tr></thead><tbody>${rows.map(([g, list]) => list.map((x, i) => `<tr class="st-${x[1] === U ? "u" : x[1] === B ? "b" : "n"}">${i === 0 ? `<td rowspan="${list.length}"><b>${g}</b></td>` : ""}<td>${x[0]}</td><td><b>${x[1]}</b></td><td class="note">${x[2]}</td></tr>`).join("")).join("")}</tbody></table></div></section>`;
  }

  function analyze(r, nowJd) {
    const out = [];
    for (const f of [() => laghu(r), () => jaimini(r), () => uttara(r), () => janmaPhal(r), () => varsha(r, nowJd), () => bnn(r, nowJd), () => lalKitab(r)]) { try { out.push(f()); } catch (e) { if (root.console) console.error(e); } }
    return out;
  }
  root.Granth2 = { analyze, catalog, bnnEvents, varshaOne, funcNature, arudha };
})(typeof window !== "undefined" ? window : globalThis);
