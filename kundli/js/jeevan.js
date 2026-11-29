/*
 * jeevan.js — (1) दशा-फल: महादशा, अन्तर्दशा, प्रत्यन्तर, साढ़ेसाती का "क्या होता है"
 *             आधार: बृहत् पाराशर होरा शास्त्र (दशाफलाध्याय, अन्तर्दशाफलाध्याय), फलदीपिका (अ. 19–20)
 *             (2) रूप, रंग एवं स्वभाव — बृहज्जातक (अ. 2: ग्रहों के वर्ण, सत्त्वादि गुण, धातु/प्रकृति),
 *             सारावली व जातक पारिजात (लग्न-राशि अनुसार देह-लक्षण)
 *             (3) जीवन के अमूल्य क्षण — दशा-क्रम से बीते व आने वाले प्रमुख प्रसंग
 *             (BPHS: "दशानाथ जिस भाव का स्वामी हो या जहाँ बैठा हो, उसी भाव का फल अपनी दशा में देता है")
 * पाठ ग्रंथों के सिद्धान्तों का स्वयं लिखा संक्षिप्त भावार्थ है।
 */
(function (root) {
  "use strict";
  const J = root.Jyotish;
  const L = (hi, en) => (root.I18N && root.I18N.lang === "en" ? en : hi);
  const G = (p) => J.GRAHA[p];
  const ORD = (h) => J.ORD(h);

  // ---------- (1) दशा-फल ----------
  // [शुभ फल, अशुभ फल] — हिन्दी व English
  const DF = {
    Sun: [["राज्य/सरकार से लाभ व पद", "पिता का सहयोग", "यश व आत्मविश्वास", "उत्तम स्वास्थ्य", "तीर्थ-यात्रा"], ["पिता को कष्ट या पिता से मतभेद", "सिर, नेत्र, हृदय व पित्त-रोग", "अधिकारियों से विवाद", "मान-हानि", "स्थान-परिवर्तन"],
      ["gains and position from government", "support of the father", "fame and self-confidence", "good health", "pilgrimage"], ["trouble to or differences with the father", "head, eye, heart and bile ailments", "disputes with authorities", "loss of reputation", "change of place"]],
    Moon: [["मन की प्रसन्नता", "माता का सुख", "धन, वस्त्र व आभूषण", "जनप्रियता", "यात्राएँ व जल-दुग्ध से लाभ"], ["मानसिक चिन्ता व अस्थिरता", "माता को कष्ट", "कफ व जल-जनित रोग", "धन-हानि", "निद्रा में कमी"],
      ["a happy mind", "comfort from the mother", "wealth, clothes and ornaments", "popularity", "travel and gains from liquids/dairy"], ["mental worry and instability", "trouble to the mother", "phlegm and water-borne ailments", "loss of money", "poor sleep"]],
    Mars: [["भूमि-भवन व वाहन", "भाइयों का सहयोग", "साहस व विजय", "पुलिस/सेना/तकनीक में सफलता", "शत्रुओं पर जीत"], ["झगड़े व क्रोध से हानि", "चोट, दुर्घटना या शल्य-क्रिया", "रक्त व पित्त विकार", "भाई से विवाद", "अग्नि-भय"],
      ["land, house and vehicles", "support of brothers", "courage and victory", "success in police/army/technical work", "victory over enemies"], ["quarrels and loss through anger", "injury, accident or surgery", "blood and bile disorders", "disputes with a brother", "danger from fire"]],
    Mercury: [["विद्या व बुद्धि का विकास", "व्यापार में लाभ", "लेखन, वाणी व गणना में कुशलता", "मित्रों का सहयोग", "मामा-पक्ष से सुख"], ["नस व त्वचा के रोग", "व्यापार में हानि", "वाद-विवाद", "मानसिक तनाव", "मित्रों से धोखा"],
      ["growth of learning and intellect", "gains in business", "skill in writing, speech and accounts", "support of friends", "happiness from the maternal uncle's side"], ["nerve and skin ailments", "business losses", "arguments", "mental tension", "betrayal by friends"]],
    Jupiter: [["ज्ञान व गुरु-कृपा", "धर्म-कर्म व पुण्य", "संतान-सुख", "विवाह के योग", "धन-वृद्धि, सम्मान व उच्च पद"], ["संतान की चिन्ता", "गुरुजनों से अनबन", "यकृत, मोटापा या मधुमेह", "धन का अपव्यय", "अवसर हाथ से निकलना"],
      ["knowledge and the guru's grace", "religious and virtuous deeds", "joy from children", "chances of marriage", "growth of wealth, honour and high position"], ["worry about children", "friction with elders/teachers", "liver trouble, weight gain or diabetes", "wasteful spending", "missed opportunities"]],
    Venus: [["विवाह व दाम्पत्य-सुख", "वाहन, वस्त्र व आभूषण", "कला, संगीत व सौन्दर्य", "सुख-सुविधाएँ", "स्त्री-पक्ष से लाभ"], ["भोग-विलास में धन-हानि", "सम्बन्धों में कलह", "मूत्र व प्रजनन-तंत्र के रोग", "नेत्र-विकार", "आलस्य"],
      ["marriage and marital happiness", "vehicles, clothes and ornaments", "art, music and beauty", "comforts", "gains through women"], ["loss of money in pleasures", "discord in relationships", "urinary and reproductive ailments", "eye trouble", "laziness"]],
    Saturn: [["स्थायी कर्म-क्षेत्र", "परिश्रम से धीमी पर पक्की उन्नति", "सेवकों/श्रमिकों से लाभ", "भूमि, लोहा, तेल आदि से लाभ", "न्याय व प्रशासन में पद"], ["विलम्ब व बाधाएँ", "वात, जोड़ों व हड्डियों के रोग", "अकेलापन व निराशा", "आर्थिक तंगी", "वृद्धजनों की चिन्ता"],
      ["a stable field of work", "slow but sure progress through hard work", "gains through servants/workers", "gains from land, iron, oil etc.", "position in law or administration"], ["delays and obstacles", "wind, joint and bone ailments", "loneliness and despair", "financial strain", "worry about elders"]],
    Rahu: [["अचानक लाभ", "विदेश-यात्रा या विदेश से सम्बन्ध", "तकनीक, राजनीति या बड़े संगठन में उन्नति", "महत्वाकांक्षा की पूर्ति", "प्रभावशाली लोगों से सम्पर्क"], ["भ्रम व गलत निर्णय", "धोखा व बदनामी", "विष, संक्रमण या अज्ञात रोग", "अचानक हानि", "गलत संगति"],
      ["sudden gains", "foreign travel or foreign links", "rise in technology, politics or a big organisation", "fulfilment of ambitions", "contacts with influential people"], ["confusion and wrong decisions", "deceit and disrepute", "poison, infection or unknown illness", "sudden losses", "bad company"]],
    Ketu: [["आध्यात्मिक उन्नति", "गूढ़ विद्या, चिकित्सा या शोध", "तीर्थ-यात्रा", "पुरानी समस्याओं से अचानक मुक्ति", "मोक्ष-मार्ग में रुचि"], ["अचानक बाधाएँ", "चोट या अज्ञात रोग", "परिजनों से अलगाव", "मन में असन्तोष व वैराग्य", "निर्णय में भ्रम"],
      ["spiritual progress", "occult knowledge, medicine or research", "pilgrimage", "sudden release from old problems", "interest in liberation"], ["sudden obstacles", "injury or unknown illness", "separation from family", "dissatisfaction and detachment", "confusion in decisions"]],
  };
  const pick = (p, good, n) => { const d = DF[p], en = root.I18N && root.I18N.lang === "en"; return (good ? d[en ? 2 : 0] : d[en ? 3 : 1]).slice(0, n); };
  const list = (a) => a.join(L(", ", ", "));

  let H = null; // app.js से सहायक: { lordQuality, ownedHouses, bhava(h) }
  function init(helpers) { H = helpers; }
  const ownH = (r, p) => (H ? H.ownedHouses(r, p) : r.houses.filter((x) => x.lord === p).map((x) => x.h));
  const qual = (r, p) => (H ? H.lordQuality(r, p) : (r.strength[p] - 50) / 10);
  const bh = (h) => (H && H.bhava ? H.bhava(h) : ORD(h));
  const conn = (r, p) => {
    const s = new Set([r.planets[p].house, ...ownH(r, p)]);
    if (p === "Rahu" || p === "Ketu") s.add(r.planets[J.RASHI_LORD[r.planets[p].sign]].house);
    return s;
  };

  // महादशा / किसी भी दशानाथ का फल — past: बीते काल की भाषा
  function dashaText(r, p, opt = {}) {
    const x = r.planets[p], q = qual(r, p), own = ownH(r, p), past = opt.past;
    const where = L(`इस कुंडली में ${G(p)} ${ORD(x.house)} भाव में ${x.dignity.label} है${own.length ? ` और ${own.map(ORD).join(", ")} भाव का स्वामी है` : ""}`, `In this chart ${G(p)} is in the ${ORD(x.house)} house (${x.dignity.label})${own.length ? ` and lords the ${own.map(ORD).join(", ")} house(s)` : ""}`);
    const themes = [...conn(r, p)].sort((a, b) => a - b).map(bh).join(L("; ", "; "));
    let verdict;
    if (q >= 1) verdict = past ? L(`अतः यह काल मुख्यतः शुभ रहा होगा — ${list(pick(p, true, 4))} मिले होंगे।`, `So this period was probably mainly good — ${list(pick(p, true, 4))}.`)
      : L(`अतः यह दशा मुख्यतः शुभ फल देगी — ${list(pick(p, true, 4))}।`, `So this dasha gives mainly good results — ${list(pick(p, true, 4))}.`);
    else if (q <= -1) verdict = past ? L(`अतः यह काल संघर्षपूर्ण रहा होगा — ${list(pick(p, false, 4))} जैसे प्रसंग हुए होंगे।`, `So this period was probably a struggle — ${list(pick(p, false, 4))}.`)
      : L(`अतः इस दशा में सावधानी आवश्यक — ${list(pick(p, false, 4))} सम्भव; ${G(p)} के उपाय (मन्त्र, दान, व्रत) लाभ देंगे।`, `So care is needed in this dasha — ${list(pick(p, false, 4))} are possible; remedies for ${G(p)} (mantra, charity, fasting) will help.`);
    else verdict = past ? L(`अतः यह काल मिश्रित रहा होगा — ${list(pick(p, true, 2))} के साथ ${list(pick(p, false, 2))} भी।`, `So this period was probably mixed — ${list(pick(p, true, 2))}, along with ${list(pick(p, false, 2))}.`)
      : L(`अतः यह दशा मिश्रित फल देगी — ${list(pick(p, true, 3))}; पर ${list(pick(p, false, 2))} से सावधान रहें।`, `So this dasha gives mixed results — ${list(pick(p, true, 3))}; but beware of ${list(pick(p, false, 2))}.`);
    return `${where}${L("।", ".")} ${L("इसकी दशा में", "During its dasha")} <b>${themes}</b> ${L("से जुड़ी घटनाएँ प्रमुख", "are the main themes")}${past ? L(" रही होंगी", "") : L(" रहेंगी", "")}${L("।", ".")} ${verdict}`;
  }

  // अन्तर्दशा: अन्तर्दशानाथ का महादशानाथ से भाव-सम्बन्ध (BPHS: 6/8/12 कष्टकारी, केन्द्र/त्रिकोण शुभ)
  function antarText(r, md, ad, opt = {}) {
    if (md === ad) return L(`${G(md)} की अपनी अन्तर्दशा — महादशा का फल यहीं से आरम्भ होकर स्पष्ट दिखता है।`, `${G(md)}'s own antardasha — the Mahadasha's results begin and show clearly here.`);
    const rel = J.houseFrom(r.planets[md].sign, r.planets[ad].sign), q = qual(r, ad);
    const RN = rel === 1 ? L("के साथ एक ही राशि में", "in the same sign as") : L(`से ${ORD(rel)} भाव में`, `in the ${ORD(rel)} house from`);
    const relTxt = [6, 8, 12].includes(rel) ? L(`${G(ad)} महादशानाथ ${G(md)} ${RN} है — यह षडाष्टक/द्वादश सम्बन्ध रुकावट, खर्च या स्वास्थ्य-चिन्ता देता है`, `${G(ad)} is ${RN} the Mahadasha lord ${G(md)} — this 6/8/12 relation brings obstacles, expense or health worries`)
      : [1, 4, 5, 7, 9, 10].includes(rel) ? L(`${G(ad)} महादशानाथ ${G(md)} ${RN} है (केन्द्र/त्रिकोण सम्बन्ध) — दोनों मिलकर शुभ फल देते हैं`, `${G(ad)} is ${RN} the Mahadasha lord ${G(md)} (kendra/trikona relation) — they work together for good`)
      : L(`${G(ad)} महादशानाथ ${G(md)} ${RN} है — सामान्य सम्बन्ध`, `${G(ad)} is ${RN} the Mahadasha lord ${G(md)} — a neutral relation`);
    const good = q >= 0.5 && ![6, 8, 12].includes(rel);
    const fr = good ? list(pick(ad, true, 3)) : q <= -1 || [6, 8, 12].includes(rel) ? list(pick(ad, false, 3)) : `${list(pick(ad, true, 2))} ${L("व", "and")} ${list(pick(ad, false, 1))}`;
    const themes = [...conn(r, ad)].sort((a, b) => a - b).map(bh).join("; ");
    return `${relTxt}${L("।", ".")} ${L("विषय:", "Themes:")} ${themes}${L("।", ".")} ${opt.past ? L("इस अवधि में सम्भवतः हुआ होगा:", "Likely happened in this period:") : L("सम्भावित फल:", "Likely results:")} ${fr}${L("।", ".")}`;
  }

  // साढ़ेसाती के चरण
  function sadeText(r, phase) {
    const sq = qual(r, "Saturn");
    const T = [
      L("प्रथम चरण (चन्द्र से 12वाँ शनि): खर्च बढ़ना, स्थान-परिवर्तन, नींद व नेत्र/पैरों की परेशानी, मन में बेचैनी।", "1st phase (Saturn 12th from the Moon): rising expenses, change of place, trouble with sleep, eyes or feet, restlessness."),
      L("द्वितीय चरण (चन्द्र पर शनि — शिखर): मानसिक दबाव, स्वास्थ्य व परिवार की परीक्षा, कार्य में अधिक परिश्रम; धैर्य से स्थायी फल।", "2nd phase (Saturn over the Moon — peak): mental pressure, tests in health and family, extra effort at work; patience brings lasting results."),
      L("तृतीय चरण (चन्द्र से दूसरा शनि): धन, वाणी व कुटुम्ब की परीक्षा, फिर धीरे-धीरे स्थिरता और परिश्रम का फल।", "3rd phase (Saturn 2nd from the Moon): tests in money, speech and family, then gradually stability and the fruit of hard work."),
    ];
    return `${T[phase]} ${sq >= 1 ? L("इस कुंडली में शनि शुभ/योगकारक है, अतः साढ़ेसाती का कष्ट कम और परिश्रम का लाभ अधिक।", "Saturn is benefic/yogakaraka in this chart, so the hardship is less and the reward of effort greater.") : L("उपाय: शनिवार को हनुमान चालीसा, शनि-मन्त्र, तेल-दान व सेवा-कार्य।", "Remedies: Hanuman Chalisa on Saturdays, Shani mantra, donating oil and service.")}`;
  }

  // ---------- (2) रूप, रंग एवं स्वभाव ----------
  const RUP = [
    ["मध्यम कद, सुडौल व फुर्तीला शरीर, गोल आँखें, चेहरे पर तेज; सिर व मुख पर चोट का चिह्न सम्भव; चाल तेज।", "Medium height, well-built and agile body, round eyes, a bright face; a mark of injury on the head or face is possible; brisk walk."],
    ["सुन्दर व भरा-पूरा शरीर, चौड़ा चेहरा व कन्धे, बड़ी आकर्षक आँखें, घने बाल; स्वर मधुर; चाल धीमी व स्थिर।", "A handsome, well-filled body, broad face and shoulders, large attractive eyes, thick hair; sweet voice; slow, steady gait."],
    ["लम्बा व छरहरा शरीर, लम्बी भुजाएँ, तीखी नाक, चंचल व बोलती आँखें; उम्र से कम दिखने वाला युवा रूप।", "Tall and slender body, long arms, a sharp nose, lively expressive eyes; looks younger than the age."],
    ["मध्यम या छोटा कद, भरा व गोल शरीर, गोल चेहरा, कोमल त्वचा; आँखों में भावुकता; वजन घटता-बढ़ता रहता है।", "Medium or short height, a full round body, round face, soft skin; emotional eyes; weight tends to fluctuate."],
    ["चौड़ी छाती व मजबूत हड्डियाँ, बड़ा सिर व चेहरा, रौबदार व्यक्तित्व, आँखों में तेज; चाल राजसी।", "Broad chest and strong bones, a large head and face, an imposing personality, bright eyes; a royal gait."],
    ["छरहरा, कोमल व सुगठित शरीर, लज्जाशील आँखें, साफ़-सुथरा रूप; उम्र से कम दिखते हैं; बोलचाल में नम्रता।", "Slim, delicate and well-formed body, modest eyes, neat appearance; look younger than the age; gentle speech."],
    ["लम्बा, संतुलित व आकर्षक शरीर, सुन्दर नाक-नक्श, मुस्कुराता चेहरा; सजने-सँवरने का शौक।", "Tall, balanced and attractive body, fine features, a smiling face; fond of dressing well."],
    ["मध्यम कद, गठीला व शक्तिशाली शरीर, चौड़ी छाती, तीखी व गहरी दृष्टि; चेहरे पर दृढ़ता।", "Medium height, compact and strong body, broad chest, a sharp, deep gaze; determination on the face."],
    ["लम्बा व सुगठित शरीर, ऊँचा माथा, लम्बा चेहरा, उभरी नाक व कान; खुला, हँसमुख व्यक्तित्व।", "Tall, well-built body, high forehead, long face, prominent nose and ears; an open, cheerful personality."],
    ["लम्बा पर पतला शरीर, उभरी हड्डियाँ व नसें, गम्भीर चेहरा; आयु बढ़ने के साथ शरीर अधिक सुदृढ़ होता है।", "Tall but lean body, prominent bones and veins, a serious face; the body grows sturdier with age."],
    ["लम्बा, सुदृढ़ शरीर, बड़ा सिर, गम्भीर व विचारशील चेहरा; अलग-सा व्यक्तित्व।", "Tall, sturdy body, a large head, a serious, thoughtful face; a distinctive personality."],
    ["मध्यम या छोटा कद, कोमल व भरा शरीर, बड़ी सुन्दर व स्वप्निल आँखें, मुलायम हाथ-पैर; सौम्य रूप।", "Medium or short height, a soft full body, large beautiful dreamy eyes, soft hands and feet; a gentle look."],
  ];
  // बृहज्जातक 2: रक्तश्यामो भास्करो, गौर इन्दुः, रक्तगौरो वक्रः, दूर्वाश्यामो ज्ञः, गौरो गुरुः, श्यामः शुक्रः, कृष्णः शनिः
  const VARNA = { Sun: ["लालिमा-युक्त गेहुँआ (रक्त-श्याम)", "reddish-wheatish (rakta-shyama)"], Moon: ["गोरा (गौर)", "fair (gaura)"], Mars: ["लालिमा-युक्त गोरा (रक्त-गौर)", "reddish-fair (rakta-gaura)"], Mercury: ["दूर्वा जैसा साँवला (दूर्वा-श्याम)", "dusky like durva grass (durva-shyama)"], Jupiter: ["गोरा, सुनहरी आभा (गौर)", "fair with a golden glow (gaura)"], Venus: ["साँवला-सलोना (श्याम), आकर्षक", "attractive dusky (shyama)"], Saturn: ["साँवला/गहरा (कृष्ण)", "dark (krishna)"], Rahu: ["धुएँ जैसा साँवला", "smoky-dark"], Ketu: ["धुएँ जैसा, मिश्रित", "smoky, mixed"] };
  // बृहज्जातक 2: सत्त्व — सूर्य, चन्द्र, गुरु; रज — बुध, शुक्र; तम — मंगल, शनि
  const GUNA = { Sun: 0, Moon: 0, Jupiter: 0, Mercury: 1, Venus: 1, Mars: 2, Saturn: 2, Rahu: 2, Ketu: 2 };
  const GUNA_T = [["सात्त्विक — सत्य, दया, धर्म व ज्ञान की ओर झुकाव", "Sattvic — inclined to truth, kindness, dharma and knowledge"], ["राजसिक — महत्वाकांक्षा, कर्मठता, कला व भोग की ओर झुकाव", "Rajasic — inclined to ambition, activity, art and enjoyment"], ["तामसिक — दृढ़ता, परिश्रम व संघर्ष-शक्ति; क्रोध/आलस्य पर संयम आवश्यक", "Tamasic — firmness, hard work and fighting spirit; anger/laziness need control"]];
  // बृहज्जातक 2: पित्त — सूर्य, मंगल; वात-कफ — चन्द्र, शुक्र; त्रिदोष — बुध; कफ — गुरु; वात — शनि
  const DOSHA = { Sun: ["पित्त", "Pitta"], Mars: ["पित्त", "Pitta"], Moon: ["वात-कफ", "Vata-Kapha"], Venus: ["वात-कफ", "Vata-Kapha"], Mercury: ["त्रिदोष (मिश्रित)", "Tridosha (mixed)"], Jupiter: ["कफ", "Kapha"], Saturn: ["वात", "Vata"], Rahu: ["वात", "Vata"], Ketu: ["पित्त", "Pitta"] };
  const DOSHA_TIP = { "पित्त": ["गर्मी, अम्लता व क्रोध से बचें; शीतल आहार लाभकारी।", "avoid heat, acidity and anger; cooling food helps."], "वात-कफ": ["सर्दी-जुकाम व जोड़ों का ध्यान रखें; गुनगुना व हल्का आहार।", "watch for colds and joints; warm, light food."], "त्रिदोष (मिश्रित)": ["नियमित दिनचर्या व संतुलित आहार सबसे उत्तम।", "a regular routine and balanced diet are best."], "कफ": ["वजन व मधुमेह पर ध्यान; व्यायाम व हल्का भोजन।", "watch weight and blood sugar; exercise and light food."], "वात": ["जोड़ों, नसों व गैस से बचाव; तेल-मालिश व गर्म भोजन।", "protect joints, nerves and digestion; oil massage and warm food."] };

  function rupHtml(r) {
    const P = r.planets, ll = J.RASHI_LORD[r.lagnaSign];
    const inLagna = Object.keys(P).filter((p) => P[p].house === 1);
    // वर्ण: लग्न में स्थित सबसे बली ग्रह, अन्यथा लग्नेश
    const strong = (a) => a.slice().sort((x, y) => r.strength[y] - r.strength[x])[0];
    const vp = inLagna.filter((p) => p !== "Rahu" && p !== "Ketu").length ? strong(inLagna.filter((p) => p !== "Rahu" && p !== "Ketu")) : ll;
    const gp = strong([ll, "Moon"]);
    const dp = inLagna.length ? strong(inLagna) : ll;
    const dosha = DOSHA[dp];
    const en = root.I18N && root.I18N.lang === "en";
    const mod = inLagna.map((p) => `${G(p)} — ${L({ Sun: "तेजस्वी चेहरा, नेतृत्व-भाव", Moon: "सौम्य, आकर्षक, गोल चेहरा", Mars: "फुर्ती, साहस, चोट-चिह्न सम्भव", Mercury: "युवा रूप, हँसमुख, बुद्धिमान चेहरा", Jupiter: "भारी/सुदृढ़ शरीर, प्रभावशाली व आदरणीय रूप", Venus: "सुन्दर, आकर्षक व कलात्मक रूप", Saturn: "दुबला या लम्बा शरीर, गम्भीर मुद्रा", Rahu: "अलग-सा, रहस्यमय व्यक्तित्व", Ketu: "दुबलापन, आध्यात्मिक झलक" }[p], { Sun: "radiant face, a leader's air", Moon: "gentle, attractive, round face", Mars: "agility, courage, a scar possible", Mercury: "youthful, cheerful, clever face", Jupiter: "heavy/sturdy body, dignified look", Venus: "beautiful, attractive, artistic look", Saturn: "lean or tall body, serious bearing", Rahu: "unusual, mysterious personality", Ketu: "leanness, a spiritual touch" }[p])}`);
    const llq = r.strength[ll];
    return `<section class="card phala jeevan-rup"><h2>🧍 ${L("रूप, रंग एवं स्वभाव", "Appearance, complexion & temperament")} <span class="src">${L("बृहज्जातक · सारावली · जातक पारिजात", "Brihat Jataka · Saravali · Jataka Parijata")}</span></h2>
      <div class="kv2">
        <div><b>🧍 ${L("शरीर व रूप", "Body & looks")}</b><p>${L(`${J.RASHI[r.lagnaSign]} लग्न:`, `${J.RASHI[r.lagnaSign]} Lagna:`)} ${RUP[r.lagnaSign][en ? 1 : 0]}${mod.length ? ` ${L("लग्न में", "In the Lagna:")} ${mod.join("; ")}${L("।", ".")}` : ""}</p></div>
        <div><b>🎨 ${L("वर्ण (रंग)", "Complexion")}</b><p>${L(`प्रायः ${VARNA[vp][0]}`, `Usually ${VARNA[vp][1]}`)} — ${inLagna.includes(vp) ? L(`लग्न में स्थित ${G(vp)} के अनुसार`, `from ${G(vp)} in the Lagna`) : L(`लग्नेश ${G(vp)} के अनुसार`, `from the Lagna lord ${G(vp)}`)}${L("। (वंश व स्थान का प्रभाव भी रहता है।)", ". (Family and region also play a part.)")}</p></div>
        <div><b>🧠 ${L("स्वभाव (गुण)", "Temperament (guna)")}</b><p>${GUNA_T[GUNA[gp]][en ? 1 : 0]} — ${L(`${G(gp)} (लग्नेश/चन्द्र में बली) के अनुसार।`, `from ${G(gp)} (stronger of the Lagna lord and Moon).`)}</p></div>
        <div><b>🌿 ${L("शरीर-प्रकृति", "Body constitution")}</b><p>${dosha[en ? 1 : 0]} ${L("प्रकृति", "constitution")} — ${DOSHA_TIP[dosha[0]][en ? 1 : 0]}</p></div>
        <div><b>💪 ${L("स्वास्थ्य-बल", "Vitality")}</b><p>${llq >= 60 ? L(`लग्नेश ${G(ll)} बली — शरीर सुदृढ़, रोग-प्रतिरोधक क्षमता अच्छी, दीर्घायु के योग।`, `Lagna lord ${G(ll)} is strong — a sturdy body, good immunity, signs of long life.`) : llq >= 45 ? L(`लग्नेश ${G(ll)} मध्यम बली — सामान्य स्वास्थ्य; नियमित दिनचर्या से उत्तम।`, `Lagna lord ${G(ll)} is of medium strength — average health; excellent with a regular routine.`) : L(`लग्नेश ${G(ll)} निर्बल — स्वास्थ्य का विशेष ध्यान, ${G(ll)} के उपाय लाभकारी।`, `Lagna lord ${G(ll)} is weak — take special care of health; remedies for ${G(ll)} help.`)}</p></div>
      </div>
      <p class="note">${L("आधार: लग्न-राशि के देह-लक्षण (सारावली, जातक पारिजात); ग्रहों के वर्ण, सत्त्व-रज-तम गुण व वात-पित्त-कफ प्रकृति (बृहज्जातक, अध्याय 2)।", "Basis: body features of the Lagna sign (Saravali, Jataka Parijata); planetary colours, sattva-rajas-tamas and vata-pitta-kapha (Brihat Jataka, ch. 2).")}</p></section>`;
  }

  // ---------- (3) जीवन के अमूल्य क्षण ----------
  const EV = [
    { k: "shiksha", ic: "📚", h: [4, 5], kar: ["Mercury", "Jupiter"], a: [5, 24], g: ["शिक्षा में प्रगति, परीक्षा/प्रवेश में सफलता", "progress in studies, success in exams/admission"], b: ["पढ़ाई में बाधा या विषय/विद्यालय में परिवर्तन", "obstacles in studies or a change of subject/school"] },
    { k: "vivah", cap: 1, ic: "💍", h: [7], karF: "Jupiter", karM: "Venus", a: [20, 36], g: ["विवाह या सगाई का प्रबल योग", "strong chance of marriage or engagement"], b: ["विवाह में विलम्ब या सम्बन्धों में तनाव", "delay in marriage or strain in relationships"], minR: 2 },
    { k: "santan", ic: "👶", h: [5], kar: ["Jupiter"], a: [23, 42], g: ["संतान-सुख का योग", "joy of children"], b: ["संतान से जुड़ी चिन्ता", "worry about children"], minR: 2 },
    { k: "karya", ic: "💼", h: [10], kar: ["Sun", "Saturn"], a: [18, 62], g: ["करियर में उन्नति, नई नौकरी या पद-वृद्धि", "career progress, a new job or promotion"], b: ["कार्य-क्षेत्र में संघर्ष या परिवर्तन", "struggle or change at work"] },
    { k: "dhan", ic: "💰", h: [2, 11], kar: ["Jupiter"], a: [20, 75], g: ["धन-लाभ व आय में वृद्धि", "monetary gains and rising income"], b: ["आर्थिक दबाव, खर्च अधिक", "financial pressure, high expenses"] },
    { k: "griha", ic: "🏠", h: [4], kar: ["Mars", "Venus"], a: [24, 70], g: ["भूमि, भवन या वाहन का सुख", "joy of land, a house or a vehicle"], b: ["घर/सम्पत्ति से जुड़ी परेशानी", "trouble regarding home or property"] },
    { k: "videsh", ic: "✈️", h: [12, 9], kar: ["Rahu"], a: [16, 70], g: ["विदेश-यात्रा या दूर स्थान से लाभ", "foreign travel or gains from far away"], b: ["स्थान-परिवर्तन व खर्च", "change of place and expenses"] },
    { k: "swasthya", cap: 3, ic: "🩺", h: [6, 8], a: [0, 85], g: null, b: ["स्वास्थ्य व दुर्घटना से सावधानी", "be careful about health and accidents"], bp: ["स्वास्थ्य-कष्ट या चोट का समय", "a time of illness or injury"], badOnly: true },
  ];
  function momentRows(r, nowJd, rating) {
    const b = r.chart.jd, Y = J.YEAR_DAYS, fem = r.input.gender === "F";
    const rows = [];
    const used = {};
    for (const md of r.dasha.list) for (const ad of md.antar) {
      if (ad.end < b) continue;
      const age0 = (Math.max(ad.start, b) - b) / Y, age1 = (ad.end - b) / Y;
      if (age0 > 85) break;
      const pr = rating(r, md.lord, ad.lord).r;
      const cA = conn(r, ad.lord), cM = conn(r, md.lord);
      let best = null;
      for (const e of EV) {
        const mid = (age0 + age1) / 2;
        if (mid < e.a[0] || mid > e.a[1] || (used[e.k] || 0) >= (e.cap || 2)) continue;
        const kar = e.k === "vivah" ? [fem ? e.karF : e.karM] : e.kar || [];
        const adHit = e.h.some((h) => cA.has(h)) || kar.includes(ad.lord);
        const mdHit = e.h.some((h) => cM.has(h)) || kar.includes(md.lord);
        if (!adHit) continue;
        const good = pr >= 3, bad = pr <= 1;
        if (e.badOnly && !bad) continue;
        if (!e.badOnly && !(good || (e.minR && pr >= e.minR && mdHit))) { if (!(bad && mdHit)) continue; }
        const score = (mdHit ? 2 : 1) + (good ? 1 : 0) + (e.k === "vivah" || e.k === "santan" ? 1 : 0) - (used[e.k] || 0) * 0.8;
        if (!best || score > best.score) best = { e, score, good: !bad && (good || pr >= (e.minR || 3)), mdHit };
      }
      if (!best || best.score < 2) continue;
      used[best.e.k] = (used[best.e.k] || 0) + 1;
      rows.push({ md, ad, age0, age1, ...best, past: ad.end < nowJd, now: ad.start <= nowJd && nowJd < ad.end });
    }
    return rows;
  }
  function moments(r, nowJd, rating, fmtDate) {
    const b = r.chart.jd, tz = r.input.tzOffsetMin;
    const rows = momentRows(r, nowJd, rating);
    const en = root.I18N && root.I18N.lang === "en";
    const line = (x) => {
      const t = x.good && x.e.g ? x.e.g : x.past && x.e.bp ? x.e.bp : x.e.b;
      const txt = t[en ? 1 : 0];
      const verb = x.past ? L(" — हुआ होगा", " — likely happened") : x.now ? L(" — अभी चल रहा", " — running now") : L(" — सम्भावना", " — likely");
      return `<tr class="${x.now ? "now" : x.past ? "past" : ""}"><td>${Math.floor(x.age0)}–${Math.ceil(x.age1)}</td><td>${fmtDate(Math.max(x.ad.start, b), tz)} – ${fmtDate(x.ad.end, tz)}</td><td class="hide-sm">${G(x.md.lord)}–${G(x.ad.lord)}</td><td>${x.e.ic} ${txt}<span class="note">${verb}</span></td></tr>`;
    };
    const past = rows.filter((x) => x.past), fut = rows.filter((x) => !x.past);
    const head = `<thead><tr><th>${L("आयु", "Age")}</th><th>${L("अवधि", "Period")}</th><th class="hide-sm">${L("दशा", "Dasha")}</th><th>${L("प्रसंग", "Event")}</th></tr></thead>`;
    return `<section class="card jeevan-mom"><h2>✨ ${L("जीवन के अमूल्य क्षण", "Precious moments of life")} <span class="src">${L("दशा-क्रम अनुसार · BPHS", "by the dasha sequence · BPHS")}</span></h2>
      <p class="note">${L("सिद्धान्त: दशा-अन्तर्दशा के स्वामी जिस भाव के स्वामी हों या जहाँ बैठे हों, उसी भाव के प्रसंग उस काल में घटते हैं (शिक्षा — 4/5, विवाह — 7 व शुक्र/गुरु, संतान — 5, कर्म — 10, धन — 2/11, भवन — 4, विदेश — 12/9, स्वास्थ्य — 6/8)।", "Principle: events of the houses that the dasha and antardasha lords rule or occupy happen in that period (education — 4/5, marriage — 7 and Venus/Jupiter, children — 5, career — 10, wealth — 2/11, home — 4, abroad — 12/9, health — 6/8).")}</p>
      ${past.length ? `<h3>🕰️ ${L("बीते वर्ष — क्या हुआ होगा", "Past years — what likely happened")}</h3><div class="scroll"><table class="mom">${head}<tbody>${past.map(line).join("")}</tbody></table></div>` : ""}
      ${fut.length ? `<h3>🌅 ${L("वर्तमान व आने वाले वर्ष", "Present and coming years")}</h3><div class="scroll"><table class="mom">${head}<tbody>${fut.map(line).join("")}</tbody></table></div>` : ""}
      <p class="note">${L("ये सम्भावनाएँ हैं — घटना का ठीक समय गोचर (विशेषकर गुरु-शनि) व व्यक्तिगत परिस्थितियों से तय होता है। बीते प्रसंग मिलाकर जन्म-समय की शुद्धता भी जाँची जा सकती है।", "These are possibilities — the exact timing depends on transits (especially Jupiter and Saturn) and personal circumstances. Matching past events also helps verify the birth time.")}</p></section>`;
  }

  // ---------- (4) भूतकाल विचार — क्या-क्या हो चुका है (संक्षिप्त, प्रमाण सहित) ----------
  // बाल्यकाल (आयु < 16) में विवाह/करियर जैसे फल नहीं — ग्रह के कारकत्व से बचपन के प्रसंग
  const CHILD = {
    Sun: [["पिता का सहयोग व स्नेह, अच्छा स्वास्थ्य, आत्मविश्वास", "father's support and affection, good health, confidence"], ["पिता को कष्ट/पिता से दूरी, सिर-नेत्र या ज्वर", "trouble to/distance from the father, head-eye trouble or fever"]],
    Moon: [["माता का भरपूर स्नेह, प्रसन्न मन, सुखद बचपन", "abundant love of the mother, a happy mind, a pleasant childhood"], ["माता को कष्ट, सर्दी-जुकाम/जल-रोग, मन में डर", "trouble to the mother, colds/water ailments, fears"]],
    Mars: [["भाई-बहिनों का साथ, खेल-कूद में साहस", "company of siblings, courage in sports"], ["चोट, गिरना, रक्त/ज्वर-विकार, भाई-बहिन से झगड़े", "injuries, falls, blood/fever ailments, quarrels with siblings"]],
    Mercury: [["पढ़ाई का अच्छा आरम्भ, तेज़ बुद्धि, मित्र", "a good start in studies, sharp intellect, friends"], ["पढ़ाई में मन न लगना, त्वचा/वाणी की समस्या", "lack of interest in studies, skin/speech issues"]],
    Jupiter: [["गुरुजनों का आशीर्वाद, विद्या में प्रगति, परिवार में समृद्धि", "blessings of elders, progress in learning, family prosperity"], ["पढ़ाई में रुकावट, यकृत/पाचन की समस्या", "obstacles in studies, liver/digestive trouble"]],
    Venus: [["सुख-सुविधाएँ, लाड़-प्यार, कला-संगीत में रुचि", "comforts, pampering, interest in art and music"], ["सुख-साधनों में कमी, आँख/गले की समस्या", "fewer comforts, eye/throat trouble"]],
    Saturn: [["अनुशासन, परिश्रम की आदत, स्थिरता", "discipline, a habit of hard work, stability"], ["बार-बार बीमारी, परिवार में आर्थिक तंगी, अकेलापन", "repeated illness, family financial strain, loneliness"]],
    Rahu: [["अचानक परिवर्तन, नए स्थान/विद्यालय", "sudden changes, new places/schools"], ["भय, संक्रमण या अज्ञात रोग, घर में उथल-पुथल", "fears, infections or unknown illness, upheaval at home"]],
    Ketu: [["शान्त व आध्यात्मिक झुकाव", "a calm, spiritual inclination"], ["चोट/घाव, परिजनों से दूरी, अचानक बीमारी", "injury/wounds, distance from family, sudden illness"]],
  };
  function mdShort(r, p, past, child) {
    const q = qual(r, p);
    if (child) {
      const en = root.I18N && root.I18N.lang === "en", c = CHILD[p];
      const txt = q >= 1 ? c[0][en ? 1 : 0] : q <= -1 ? c[1][en ? 1 : 0] : `${c[0][en ? 1 : 0]}${L("; कुछ समय ", "; at times ")}${c[1][en ? 1 : 0]}`;
      return L(`बाल्यकाल — ${q >= 1 ? "सुखद" : q <= -1 ? "कुछ कठिन" : "मिश्रित"} रहा होगा: ${txt}।`, `Childhood — probably ${q >= 1 ? "pleasant" : q <= -1 ? "somewhat difficult" : "mixed"}: ${txt}.`);
    }
    const th = [...conn(r, p)].sort((a, b) => a - b).slice(0, 3).map(bh).join("; ");
    const res = q >= 1 ? list(pick(p, true, 3)) : q <= -1 ? list(pick(p, false, 3)) : `${list(pick(p, true, 2))}${L("; साथ ही ", "; also ")}${list(pick(p, false, 1))}`;
    const tone = q >= 1 ? L("शुभ", "good") : q <= -1 ? L("संघर्षपूर्ण", "difficult") : L("मिश्रित", "mixed");
    return past ? L(`${tone} काल रहा होगा — ${res}। मुख्य विषय: ${th}।`, `A ${tone} period — ${res}. Main themes: ${th}.`) : L(`(अभी चल रही) ${tone} — ${res}। विषय: ${th}।`, `(running now) ${tone} — ${res}. Themes: ${th}.`);
  }
  function childText(r, p) {
    const q = qual(r, p), en = root.I18N && root.I18N.lang === "en", c = CHILD[p];
    return q >= 1 ? c[0][en ? 1 : 0] : q <= -1 ? c[1][en ? 1 : 0] : `${c[0][en ? 1 : 0]}${L("; कुछ समय ", "; at times ")}${c[1][en ? 1 : 0]}`;
  }
  // कारण: अन्तर्दशानाथ कहाँ बैठा है, किन भावों का स्वामी है
  function reason(r, p) {
    const x = r.planets[p], own = ownH(r, p);
    return L(`${G(p)} — ${ORD(x.house)} भाव में (${x.dignity.label})${own.length ? `, ${own.map(ORD).join(" व ")} भाव का स्वामी` : ""}`, `${G(p)} — in the ${ORD(x.house)} house (${x.dignity.label})${own.length ? `, lord of the ${own.map(ORD).join(" & ")} house` : ""}`);
  }
  function pastHtml(r, nowJd) {
    const b = r.chart.jd, Y = J.YEAR_DAYS, tz = r.input.tzOffsetMin, en = root.I18N && root.I18N.lang === "en";
    const fd = (jd) => (H && H.fmtDate ? H.fmtDate(jd, tz) : new Date((jd - 2440587.5) * 864e5).toISOString().slice(0, 10));
    const yr = (jd) => new Date((jd - 2440587.5) * 864e5 + tz * 60000).getUTCFullYear();
    const yrs = (a, c) => (yr(a) === yr(c) ? `${yr(a)}` : `${yr(a)}–${yr(c)}`);
    const age = (jd) => Math.max(0, Math.floor((jd - b) / Y));
    const ages = (a, c) => (age(a) === age(c) ? `${age(a)}` : `${age(a)}–${age(c)}`);
    const items = [];
    const SRC_MD = L("BPHS — दशाफलाध्याय; फलदीपिका अ. 19", "BPHS — dasha-phala; Phaladeepika ch. 19");
    const SRC_AD = L("BPHS — अन्तर्दशा-फलाध्याय (महादशानाथ से अन्तर्नाथ का भाव-सम्बन्ध); फलदीपिका अ. 20", "BPHS — antardasha results (relation of the sub-lord to the dasha lord); Phaladeepika ch. 20");
    const SRC_EV = L("BPHS — भावेश-दशा फल (भाव-स्वामी की दशा में उस भाव का फल)", "BPHS — results of house-lord dashas");
    // प्रमुख प्रसंग (अन्तर्दशा अनुसार)
    const ev = {};
    if (H && H.periodRating) for (const x of momentRows(r, nowJd, H.periodRating)) if (x.ad.start < nowJd) ev[x.ad.start] = x;
    for (const md of r.dasha.list) {
      if (md.end < b || md.start > nowJd) continue;
      const st = Math.max(md.start, b), en0 = Math.min(md.end, nowJd);
      const child = (en0 - b) / Y < 16;
      items.push({ k: 0, st, en: en0, ic: "❖", t: `<b>${L(`वर्ष ${yrs(st, en0)}`, `Years ${yrs(st, en0)}`)} · ${G(md.lord)} ${L("महादशा", "Mahadasha")}</b> — ${mdShort(r, md.lord, md.end < nowJd, child)}`, why: reason(r, md.lord), src: child ? L("BPHS — दशाफल व ग्रह-कारकत्व (बाल्यावस्था में कारक-सम्बन्धी फल)", "BPHS — dasha results and planetary significations (childhood)") : SRC_MD, now: md.end >= nowJd });
      // अन्तर्दशा-क्रम: हर अवधि के वर्ष में क्या हुआ होगा
      for (const ad of md.antar) {
        if (ad.end < b || ad.start > nowJd) continue;
        const a0 = Math.max(ad.start, b), a1 = Math.min(ad.end, nowJd), run = ad.end >= nowJd;
        const kid = (a1 - b) / Y < 16;
        const x = ev[ad.start];
        const evTxt = x ? (() => { const t = x.good && x.e.g ? x.e.g : x.e.bp || x.e.b; return `<div class="bh-ev"><span class="ts">${x.e.ic}</span> <b>${L("प्रमुख प्रसंग", "Key event")}:</b> ${t[en ? 1 : 0]} ${L("— हुआ होगा", "— likely happened")}</div>`; })() : "";
        const body = kid ? `${childText(r, ad.lord)}${L("।", ".")}` : antarText(r, md.lord, ad.lord, { past: true });
        items.push({ k: 1, st: a0, en: a1, ic: "", t: `<b>${L(`वर्ष ${yrs(a0, a1)} में`, `In ${yrs(a0, a1)}`)}</b> <span class="note">(${G(md.lord)}–${G(ad.lord)} ${L("अन्तर्दशा", "antardasha")}${run ? L(", अभी चल रही", ", running now") : ""})</span> — ${body}${evTxt}`, why: reason(r, ad.lord), src: x ? `${SRC_AD}; ${SRC_EV}` : SRC_AD, now: run });
      }
    }
    const GC = root.Gochar;
    if (GC) {
      const ss = GC.sadeSati(r, b, nowJd + 1);
      for (const c of ss.cycles) if (c.start < nowJd) { const e1 = Math.min(c.end, nowJd); items.push({ k: 2, st: c.start, en: e1, ic: "♄", t: `<b>${L(`वर्ष ${yrs(c.start, e1)}`, `Years ${yrs(c.start, e1)}`)}</b> — ` + L(`शनि की साढ़ेसाती${c.end > nowJd ? " (अभी चल रही)" : ""} — मानसिक दबाव, खर्च, स्वास्थ्य/परिवार की परीक्षा और अधिक परिश्रम रहा होगा; अन्त में स्थिरता।`, `Saturn's Sade Sati${c.end > nowJd ? " (running)" : ""} — mental pressure, expenses, tests in health/family and extra effort; stability at the end.`), why: L("गोचर शनि — जन्म-चन्द्र से 12, 1, 2 भाव में", "transit Saturn — 12th, 1st, 2nd from the natal Moon"), src: L("फलदीपिका — गोचराध्याय (चन्द्र से 12/1/2 शनि)", "Phaladeepika — transits (Saturn 12/1/2 from the Moon)") }); }
      for (const d of ss.dhaiya) if (d.start < nowJd) { const e1 = Math.min(d.end, nowJd); items.push({ k: 2, st: d.start, en: e1, ic: "♄", t: `<b>${L(`वर्ष ${yrs(d.start, e1)}`, `Years ${yrs(d.start, e1)}`)}</b> — ` + L(`शनि ढैय्या (${d.kind}) — ${/अष्टम|8/.test(d.kind) ? "स्वास्थ्य, अचानक बाधा या चिन्ता" : "घर, माता, सम्पत्ति या मन की अशान्ति"} का समय रहा होगा।`, `Saturn Dhaiya (${d.kind}) — a time of ${/अष्टम|8/.test(d.kind) ? "health issues, sudden obstacles or worry" : "trouble with home, mother, property or peace of mind"}.`), why: L("गोचर शनि — जन्म-चन्द्र से 4 या 8 भाव में", "transit Saturn — 4th or 8th from the natal Moon"), src: L("फलदीपिका — गोचराध्याय (चन्द्र से 4/8 शनि)", "Phaladeepika — transits (Saturn 4/8 from the Moon)") }); }
    }
    if (root.Granth2) for (const x of root.Granth2.bnnEvents(r, b + 14 * Y, nowJd)) items.push({ k: 3, st: x.s, en: Math.min(x.e, nowJd), ic: "♃", t: `<b>${L(`वर्ष ${yrs(x.s, Math.min(x.e, nowJd))}`, `Years ${yrs(x.s, Math.min(x.e, nowJd))}`)}</b> — ${L(`गुरु-गोचर ${J.RASHI[x.sign]} में (जन्म के ${x.hits.map(G).join(", ")} पर)`, `Jupiter transiting ${J.RASHI[x.sign]} (over natal ${x.hits.map(G).join(", ")})`)}: ${x.text} ${L("— जाग्रत हुए होंगे।", "— likely activated.")}`, why: L("गोचर गुरु जन्म-ग्रह की राशि पर — उस ग्रह के कारकत्व जाग्रत", "transit Jupiter over a natal planet's sign activates its significations"), src: L("भृगु नन्दि नाडी (प्रकाशित सिद्धान्त)", "Bhrigu Nandi Nadi (published principles)") });
    items.sort((a, c) => a.st - c.st || a.k - c.k);
    const rows = items.map((x) => `<tr class="k${x.k}${x.now ? " now" : ""}"><td class="bh-y">${yrs(x.st, x.en)}<small>${L("आयु", "age")} ${ages(x.st, x.en)}</small></td><td class="hide-sm">${fd(x.st)} – ${fd(x.en)}</td><td>${x.ic ? `<span class="ts">${x.ic}</span> ` : ""}${x.t}<div class="pram"><span class="pram-l">${L("कारण", "Reason")}:</span> ${x.why}</div><div class="pram"><span class="pram-l">${L("प्रमाण", "Source")}:</span> ${x.src}</div></td></tr>`).join("");
    return `<section class="card bhut-card"><h2>◷ ${L("भूतकाल — वर्ष-वार क्या-क्या हुआ होगा", "The past — year by year, what has probably happened")}</h2>
      <p class="note">${L("जन्म से आज तक का वर्ष-वार क्रम — हर महादशा, उसकी प्रत्येक अन्तर्दशा के वर्ष, उनमें घटे प्रमुख प्रसंग और शनि की साढ़ेसाती/ढैय्या; हर पंक्ति के साथ ज्योतिषीय कारण व ग्रन्थ-प्रमाण। बीती बातें मिलें तो जन्म-समय व आगे का फलादेश दोनों पर विश्वास पक्का होता है।", "A year-by-year sequence from birth to today — each mahadasha, the years of each antardasha, the main events in them and Saturn's Sade Sati/Dhaiya; each row has its astrological reason and textual source. When the past matches, both the birth time and the forecast can be trusted.")}</p>
      <div class="scroll"><table class="bhut-t"><thead><tr><th>${L("वर्ष / आयु", "Year / age")}</th><th class="hide-sm">${L("अवधि", "Period")}</th><th>${L("इस वर्ष में क्या हुआ होगा", "What probably happened in these years")}</th></tr></thead><tbody>${rows}</tbody></table></div></section>`;
  }

  root.Jeevan = { init, dashaText, antarText, sadeText, rupHtml, moments, pastHtml };
})(typeof window !== "undefined" ? window : globalThis);
