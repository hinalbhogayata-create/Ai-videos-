/* Copied from the Niyati Kundli app (kundli/js/muhurta.js, gh-pages c8827b1) for the separate Namkaran page. */
/*
 * muhurta.js — मुहूर्त-गणना (षोडश संस्कार, विवाह, गृहप्रवेश, भूमिपूजन, व्यापार, वाहन)
 * आधार: मुहूर्त चिन्तामणि (रामदैवज्ञ) — नक्षत्र, संस्कार, विवाह, वास्तु व गृहप्रवेश प्रकरण;
 *       साथ में मुहूर्त मार्तण्ड, नारद संहिता, वसिष्ठ संहिता, ज्योतिर्निबन्ध की प्रचलित पद्धति;
 *       संस्कारों की आयु/काल हेतु गृह्यसूत्र (पारस्कर) परम्परा।
 * गणना: हर दिन सूर्योदय से (विवाह हेतु अगले सूर्योदय तक, अन्य हेतु सूर्यास्त तक) 10-10 मिनट पर
 *       तिथि, नक्षत्र, योग, करण (भद्रा), राहुकाल व लग्न की जाँच; दिन-स्तर पर मास, सूर्य-राशि (खरमास),
 *       अधिक मास, चातुर्मास, होलाष्टक, गुरु-शुक्र अस्त।
 * नक्षत्र क्रमांक: 0 अश्विनी … 26 रेवती।  तिथि: पक्ष की 1–15 (15 = पूर्णिमा)।  वार: 0 रवि … 6 शनि।
 */
(function (root) {
  "use strict";
  const A = root.Astro;
  const norm = (x) => ((x % 360) + 360) % 360;
  const NK = 360 / 27;

  // वर्ज्य योग: विष्कुम्भ, अतिगण्ड, शूल, गण्ड, व्याघात, वज्र, व्यतीपात, परिघ, वैधृति — सम्पूर्ण अवधि वर्ज्य (प्रचलित पंचांग-पद्धति;
  // ग्रंथ केवल आदि घटियाँ त्यागने की छूट भी देते हैं, पर पंचांग पूरा योग त्यागते हैं)
  const BAD_YOGA = [0, 5, 8, 9, 12, 14, 16, 18, 26];
  const YOGA_GHATI = { 0: 60, 5: 60, 8: 60, 9: 60, 12: 60, 14: 60, 16: 60, 18: 60, 26: 60 };
  const yogaBad = (y, frac) => y in YOGA_GHATI && frac < YOGA_GHATI[y] / 60;
  const STD_T = [2, 3, 5, 7, 10, 11, 12, 13];

  // ---------- मुहूर्त-प्रकार ----------
  // nak: शुभ नक्षत्र · ts/tk: शुक्ल/कृष्ण पक्ष की ग्राह्य तिथियाँ · vg/vm: उत्तम/मध्यम वार
  // sun: ग्राह्य सूर्य-राशियाँ (सौर मास) · mu/mm: उत्तम/मध्यम चान्द्र मास (अमान्त, 0 चैत्र)
  // ast: गुरु-शुक्र अस्त वर्ज्य · kh: खरमास वर्ज्य · ch: चातुर्मास वर्ज्य · ho: होलाष्टक वर्ज्य · adh: अधिक मास वर्ज्य
  // night: रात्रि में भी (अगले सूर्योदय तक) · lg/lm: उत्तम/मध्यम लग्न · ut: उत्तरायण श्रेष्ठ
  const TYPES = [
    { id: "garbhadhan", grp: "s", n: 1, calc: false, hi: "गर्भाधान", en: "Garbhadhana", ic: "🌱" },
    { id: "pumsavan", grp: "s", n: 2, calc: true, hi: "पुंसवन", en: "Pumsavana", ic: "🤰",
      nak: [3, 4, 6, 7, 11, 12, 18, 20, 21, 25], ts: [1, 2, 3, 5, 7, 10, 11, 13], tk: [1, 2, 3, 5, 7, 10, 11, 13], vg: [0, 2, 4], vm: [], lg: [0, 2, 4, 6, 8, 10], lm: [],
      when: ["गर्भ का तीसरा मास (गर्भ-चिह्न स्पष्ट होने पर)", "3rd month of pregnancy"] },
    { id: "simant", grp: "s", n: 3, calc: true, hi: "सीमन्तोन्नयन", en: "Simantonnayana", ic: "🌸",
      nak: [3, 4, 6, 7, 11, 12, 18, 20, 21, 25, 26], ts: [1, 2, 3, 5, 7, 10, 11, 13], tk: [1, 2, 3, 5, 7, 10, 11, 13], vg: [0, 2, 4], vm: [1, 3, 5],
      when: ["गर्भ का छठा या आठवाँ मास", "6th or 8th month of pregnancy"] },
    { id: "jatakarma", grp: "s", n: 4, calc: false, hi: "जातकर्म", en: "Jatakarma", ic: "👶" },
    { id: "namkaran", grp: "s", n: 5, calc: true, hi: "नामकरण", en: "Namakarana", ic: "📝",
      nak: [0, 3, 4, 6, 7, 11, 12, 13, 14, 16, 20, 21, 22, 23, 25, 26], ts: [1, 2, 3, 5, 7, 10, 11, 12, 13], tk: [1, 2, 3, 5, 7, 10, 11, 12, 13], vg: [1, 3, 4, 5], vm: [], lg: [1, 2, 4, 5, 7, 8, 10, 11], lm: [],
      when: ["जन्म से 11वाँ या 12वाँ दिन (सूतक-निवृत्ति के बाद); न हो सके तो आगे किसी शुभ दिन", "11th or 12th day after birth (after sutak); else a later auspicious day"] },
    { id: "nishkraman", grp: "s", n: 6, calc: true, hi: "निष्क्रमण (प्रथम बार घर से बाहर)", en: "Nishkramana (first outing)", ic: "☀️",
      nak: [0, 3, 4, 6, 7, 11, 12, 16, 20, 21, 22, 25, 26], ts: [1, 2, 3, 5, 6, 7, 8, 10, 11, 13, 15], tk: [1, 2, 3, 5, 6, 7, 8, 10, 11], vg: [3, 4, 5], vm: [], lg: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], lm: [],
      when: ["जन्म से तीसरा या चौथा मास (सूर्य व तारा-दर्शन) — श्रीनैमित्तिककर्मप्रकाश", "3rd or 4th month after birth (first sight of the Sun and stars)"] },
    { id: "annaprashan", grp: "s", n: 7, calc: true, hi: "अन्नप्राशन", en: "Annaprashana", ic: "🍚",
      nak: [0, 3, 4, 6, 11, 12, 13, 14, 16, 20, 21, 22, 23, 25, 26], ts: [1, 2, 3, 5, 6, 7, 10, 11, 13, 15], tk: [1, 2, 3, 5, 6, 7, 10, 11, 13], vg: [1, 3, 4, 5], vm: [], ky: 1,
      lg: [1, 2, 3, 4, 5, 6, 8, 9, 10], lm: [],
      when: ["जन्म से छठा, सातवाँ या आठवाँ मास (श्रीनैमित्तिककर्मप्रकाश)", "6th, 7th or 8th month after birth"] },
    { id: "mundan", grp: "s", n: 8, calc: true, hi: "चूडाकर्म (मुण्डन)", en: "Chudakarma (Mundan)", ic: "✂️",
      nak: [0, 4, 6, 7, 12, 13, 14, 17, 21, 22, 23, 26], ts: [2, 3, 5, 7, 10, 11, 13], tk: [2, 3, 5, 7, 10, 11, 13], vg: [1, 3, 4, 5], vm: [],
      ast: 1, kh: 1, ch: 1, adh: 1, ut: 1, lg: [1, 2, 3, 5, 6, 8, 11], lm: [],
      when: ["पहला, तीसरा या पाँचवाँ वर्ष (विषम वर्ष; कुल-परम्परा अनुसार)", "1st, 3rd or 5th year (odd year; per family custom)"] },
    { id: "karnavedh", grp: "s", n: 9, calc: true, hi: "कर्णवेध", en: "Karnavedha (ear piercing)", ic: "💫",
      nak: [0, 11, 12, 13, 20, 22, 25, 26], ts: [2, 3, 5, 6, 7, 10, 12, 13], tk: [2, 3, 5, 6, 7, 10, 12, 13], vg: [1, 3, 4, 5], vm: [],
      mu: [0, 7, 9, 11], mm: [], lg: [1, 6, 8, 11], lm: [2, 5],
      when: ["सातवाँ, आठवाँ, दसवाँ या बारहवाँ मास, अथवा तीसरा या पाँचवाँ वर्ष — श्रीनैमित्तिककर्मप्रकाश", "7th, 8th, 10th or 12th month, or the 3rd or 5th year"] },
    { id: "vidyarambh", grp: "s", n: 10, calc: true, hi: "विद्यारम्भ (अक्षरारम्भ)", en: "Vidyarambha (first letters)", ic: "📚",
      nak: [0, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 16, 18, 19, 20, 21, 22, 23, 24, 25, 26], ts: [2, 3, 5, 6, 10, 11, 12], tk: [2, 3, 5, 6, 10, 11, 12], vg: [3, 4, 5], vm: [0],
      ast: 1, ut: 1, lg: [2, 5, 8, 11], lm: [0, 3, 6, 9],
      when: ["पाँचवाँ वर्ष (उत्तरायण में श्रेष्ठ)", "5th year (best in Uttarayana)"] },
    { id: "upanayan", grp: "s", n: 11, calc: true, hi: "उपनयन (यज्ञोपवीत) · वेदारम्भ", en: "Upanayana (sacred thread) · Vedarambha", ic: "🧵",
      nak: [0, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 16, 18, 19, 20, 21, 22, 23, 24, 25, 26], ts: [2, 3, 5, 10, 11, 12], tk: [2, 3, 5], vg: [0, 3, 4, 5], vm: [1],
      sun: [9, 10, 0, 1, 2], ast: 1, kh: 1, ch: 1, ho: 1, adh: 1, lg: [1, 2, 5, 8, 11], lm: [3, 6],
      when: ["ब्राह्मण 8वाँ, क्षत्रिय 11वाँ, वैश्य 12वाँ वर्ष (गर्भ से); माघ से आषाढ़ — उत्तरायण", "Brahmin 8th, Kshatriya 11th, Vaishya 12th year (from conception); Magha to Ashadha — Uttarayana"] },
    { id: "keshant", grp: "s", n: 12, calc: false, hi: "वेदारम्भ / केशान्त", en: "Vedarambha / Keshanta", ic: "🪒" },
    { id: "samavartan", grp: "s", n: 13, calc: false, hi: "समावर्तन", en: "Samavartana", ic: "🎓" },
    { id: "vivah", grp: "s", n: 15, calc: true, hi: "विवाह", en: "Vivaha (marriage)", ic: "💍",
      nak: [3, 4, 9, 11, 12, 14, 16, 18, 20, 25, 26], ts: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], tk: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14], vg: [1, 3, 4, 5], vm: [0, 2, 6],
      tm: [4, 9, 14], sun: [0, 1, 2, 6, 7, 9, 10], ast: 1, kh: 1, ch: 1, ho: 1, adh: 1, night: 1, lg: [2, 5, 6], lm: [1, 3, 4, 8, 11],
      when: ["सूर्य मेष, वृष, मिथुन, वृश्चिक, मकर, कुम्भ में; देवशयनी से देवउठनी एकादशी तक वर्ज्य", "Sun in Aries, Taurus, Gemini, Scorpio, Capricorn, Aquarius; not during Chaturmas"] },
    { id: "antyeshti", grp: "s", n: 16, calc: false, hi: "अन्त्येष्टि", en: "Antyeshti", ic: "🪔" },
    { id: "grihapravesh", grp: "o", calc: true, hi: "गृहप्रवेश (नूतन गृह)", en: "Griha Pravesh (new home)", ic: "🏠",
      nak: [3, 4, 11, 13, 16, 20, 25, 26], ts: [2, 3, 5, 7, 10, 11, 12, 13], tk: [1, 2, 3, 5, 7, 10, 11], vg: [1, 3, 4, 5, 6], vm: [],
      mu: [1, 2, 10, 11], mm: [7, 8], ast: 1, kh: 1, adh: 1, night: 1, noYK: 1, noRahu: 1, lg: [1, 4, 7, 10], lm: [2, 5, 8, 11],
      when: ["माघ, फाल्गुन, वैशाख, ज्येष्ठ श्रेष्ठ; कार्तिक, मार्गशीर्ष मध्यम", "Magha, Phalguna, Vaishakha, Jyeshtha best; Kartika, Margashirsha medium"] },
    { id: "bhoomipujan", grp: "o", calc: true, hi: "भूमिपूजन / गृहारम्भ (शिलान्यास)", en: "Bhoomi Pujan / foundation", ic: "🧱",
      nak: [0, 3, 4, 7, 11, 12, 13, 14, 16, 20, 21, 22, 23, 25, 26], ts: [2, 3, 5, 7, 10, 11, 12, 13, 15], tk: [2, 3, 5, 7], vg: [1, 3, 4, 5], vm: [6],
      sun: [0, 1, 3, 4, 6, 7, 9, 10], ast: 1, ch: 1, ho: 1, adh: 1, lg: [1, 4, 7, 10], lm: [2, 5, 8, 11],
      when: ["सूर्य मेष, वृष, कर्क, सिंह, तुला, वृश्चिक, मकर, कुम्भ में", "Sun in Aries, Taurus, Cancer, Leo, Libra, Scorpio, Capricorn, Aquarius"] },
    { id: "vyapar", grp: "o", calc: true, hi: "व्यापार / दुकान आरम्भ", en: "Starting a business / shop", ic: "🏪",
      nak: [0, 3, 4, 6, 7, 11, 12, 13, 16, 20, 21, 22, 25, 26], ts: [2, 3, 5, 7, 10, 11, 13, 15], tk: [2, 3, 5, 7], vg: [1, 3, 4, 5], vm: [],
      lg: [1, 4, 7, 10], lm: [2, 5, 8, 11], when: ["कोई भी मास; स्थिर लग्न श्रेष्ठ", "Any month; a fixed Lagna is best"] },
    { id: "vahan", grp: "o", calc: true, hi: "वाहन क्रय", en: "Buying a vehicle", ic: "🚗",
      nak: [3, 4, 6, 7, 12, 13, 14, 16, 21, 22, 23, 26], ts: [3, 5, 6, 8, 10, 11, 13, 15], tk: [1, 3, 5, 6, 8, 10, 11, 13], vg: [1, 3, 4, 5], vm: [0], pp: 1, until: 21, noYK: 1, noRahu: 1,
      lg: [1, 2, 5, 6, 8, 11], lm: [], when: ["कोई भी मास", "Any month"] },
  ];
  const byId = Object.fromEntries(TYPES.map((t) => [t.id, t]));
  const CALC = TYPES.filter((t) => t.calc);

  // ---------- खगोलीय सहायक ----------
  const elong = (s) => norm(s.Moon - s.Sun);
  function stateAt(jd, lat, lon) {
    const s = A.siderealPositionsAt(jd), e = elong(s), k = Math.floor(e / 6);
    const asc = norm(A.ascendantTropical(jd, lat, lon).asc - A.ayanamsaLahiri(jd));
    const ml = s.Moon % 120;
    return {
      gandanta: ml < 10 / 3 || ml > 120 - 10 / 3, sunSign: Math.floor(s.Sun / 30),
      t: Math.floor(e / 12) + 1, nk: Math.floor(s.Moon / NK), yoga: Math.floor(norm(s.Sun + s.Moon) / NK), yogaFrac: (norm(s.Sun + s.Moon) % NK) / NK,
      // भद्रा (विष्टि) व स्थिर करण (शकुनि, चतुष्पद, नाग, किंस्तुघ्न)
      vishti: (k > 0 && k < 57 && (k - 1) % 7 === 6) || k === 0 || k >= 57,
      lagna: Math.floor(asc / 30), moonSign: Math.floor(s.Moon / 30), s,
    };
  }
  // निकटतम अमावस्या (न्यूटन-विधि; चन्द्र-सूर्य अन्तर की गति ≈ 12.19°/दिन)
  function newMoonFrom(jd) {
    for (let i = 0; i < 10; i++) { let e = elong(A.siderealPositionsAt(jd)); if (e > 180) e -= 360; jd -= e / 12.19; if (Math.abs(e) < 1e-4) break; }
    return jd;
  }
  const sunSignAt = (jd) => Math.floor(A.siderealPositionsAt(jd).Sun / 30);
  // अमान्त चान्द्र मास (0 = चैत्र) व अधिक मास
  function lunarMonth(jd) {
    const e = elong(A.siderealPositionsAt(jd));
    const prev = newMoonFrom(jd - e / 12.19), next = newMoonFrom(prev + 29.6);
    const s1 = sunSignAt(prev + 0.01), s2 = sunSignAt(next + 0.01);
    return { idx: (s1 + 1) % 12, adhika: s1 === s2 };
  }
  const sep = (a, b) => { const d = norm(a - b); return d > 180 ? 360 - d : d; };

  // ---------- एक दिन की गणना (सभी प्रकारों के लिए एक साथ) ----------
  // loc: {lat, lon, zone}; y,m,d: स्थानीय तिथि
  function dayInfo(y, m, d, loc, step = 10) {
    const tz = A.tzOffsetMinutes(Date.UTC(y, m - 1, d, 12), loc.zone);
    const ss = A.sunriseSunset(y, m, d, loc.lat, loc.lon, tz);
    const nd = new Date(Date.UTC(y, m - 1, d + 1));
    const tz2 = A.tzOffsetMinutes(nd.getTime() + 12 * 3600000, loc.zone);
    const ss2 = A.sunriseSunset(nd.getUTCFullYear(), nd.getUTCMonth() + 1, nd.getUTCDate(), loc.lat, loc.lon, tz2);
    if (!ss || !ss2) return null; // ध्रुवीय क्षेत्र
    const rise = ss.riseJd, set = rise + ((ss.set.h * 60 + ss.set.m) - (ss.rise.h * 60 + ss.rise.m)) / 1440, rise2 = ss2.riseJd;
    const wd = new Date(Date.UTC(y, m - 1, d)).getUTCDay();
    // राहुकाल
    const part = (set - rise) / 8, rk = [8, 2, 7, 5, 6, 4, 3][wd] - 1;
    const rahu = [rise + rk * part, rise + (rk + 1) * part];
    const s0 = A.siderealPositionsAt(rise);
    const lm = lunarMonth(rise);
    const t0 = Math.floor(elong(s0) / 12) + 1;
    const flags = {
      sunSign: Math.floor(s0.Sun / 30), month: lm.idx, adhika: lm.adhika, t0,
      guruAst: sep(s0.Jupiter, s0.Sun) < 11, shukraAst: sep(s0.Venus, s0.Sun) < 8,
      kharmas: [8, 11].includes(Math.floor(s0.Sun / 30)),
      chaturmas: (lm.idx === 3 && t0 >= 11) || [4, 5, 6].includes(lm.idx) || (lm.idx === 7 && t0 <= 10),
      holashtak: lm.idx === 11 && t0 >= 8 && t0 <= 15,
      pitru: lm.idx === 5 && t0 >= 16, // पितृपक्ष (भाद्रपद कृष्ण, अमान्त)
      jupSign: Math.floor(s0.Jupiter / 30), sunSignNow: Math.floor(s0.Sun / 30),
    };
    const samples = [];
    const dt = step / 1440;
    for (let jd = rise; jd < rise2 - 1e-6; jd += dt) samples.push({ jd, ...stateAt(jd, loc.lat, loc.lon) });
    // क्षय तिथि: जो तिथि न आज के सूर्योदय को है, न कल के सूर्योदय को
    const tR2 = stateAt(rise2, loc.lat, loc.lon).t;
    flags.kshaya = samples.length ? [...new Set(samples.map((s) => s.t))].filter((t) => t !== samples[0].t && t !== tR2) : [];
    const riseMin = ss.rise.h * 60 + ss.rise.m;
    return { y, m, d, wd, rise, set, rise2, rahu, flags, samples, tz, riseMin, loc };
  }

  const tithiOk = (T, t) => { if (t === 30) return false; return t <= 15 ? T.ts.includes(t) : T.tk.includes(t - 15); };

  // दिन-स्तरीय वर्ज्य कारण (रिक्त = दिन ग्राह्य)
  // परम्परा (विवाह): "north" — उत्तर भारत व गुजरात (हिन्दी/गुजराती पंचांग, सौर मास);
  // "south" — महाराष्ट्र व दक्षिण भारत (मराठी/तेलुगु/कन्नड़ पंचांग): साथ में पौष शुक्ल पक्ष भी वर्ज्य
  let TRAD = "north";
  const sunOk = (T, sign) => !T.sun || T.sun.includes(sign);
  function dayBlocks(T, di) {
    const f = di.flags, why = [];
    if (!sunOk(T, f.sunSign)) why.push("sun");
    if (T.id === "vivah" && TRAD !== "north" && f.month === 9 && f.t0 <= 15) why.push("pausha");
    if (T.mu && !T.mu.includes(f.month) && !(T.mm || []).includes(f.month)) why.push("month");
    if (T.kh && f.kharmas) why.push("kharmas");
    if (T.adh && f.adhika) why.push("adhika");
    if (T.ch && f.chaturmas) why.push("chaturmas");
    if (T.ho && f.holashtak) why.push("holashtak");
    if (T.pp && f.pitru) why.push("pitru");
    if (T.ast && f.guruAst) why.push("guruAst");
    if (T.ast && f.shukraAst) why.push("shukraAst");
    if (![...T.vg, ...T.vm].includes(di.wd)) why.push("vaar");
    return why;
  }

  // एक प्रकार के लिए एक दिन के शुभ समय-खण्ड (न्यूनतम 48 मिनट = एक मुहूर्त)
  function evalDay(T, di) {
    if (!di || dayBlocks(T, di).length) return null;
    const loc = di.loc;
    const end = T.night ? di.rise2 : T.until ? di.rise + (T.until * 60 - di.riseMin) / 1440 : di.set;
    const okS = (s) => {
      const inRahu = !T.noRahu && s.jd >= di.rahu[0] && s.jd < di.rahu[1];
      return T.nak.includes(s.nk) && tithiOk(T, s.t) && !(T.ky && di.flags.kshaya.includes(s.t)) && (T.noYK || (!yogaBad(s.yoga, s.yogaFrac) && !s.vishti)) && !inRahu && (T.noYK || !s.gandanta) && sunOk(T, s.sunSign);
    };
    // सीमा का सटीक क्षण: दो नमूनों के बीच द्विभाजन (≈10 सेकण्ड तक)
    const edge = (a, b, okA) => { for (let i = 0; i < 6; i++) { const m = (a + b) / 2; if (okS({ jd: m, ...stateAt(m, loc.lat, loc.lon) }) === okA) a = m; else b = m; } return okA ? a : b; };
    const wins = [];
    let cur = null, prev = null;
    const smp = di.samples, stp = smp[1].jd - smp[0].jd;
    for (const s of smp) {
      if (s.jd >= end) break;
      const ok = okS(s);
      if (ok) {
        if (!cur) cur = { start: prev ? edge(prev.jd, s.jd, false) : s.jd, end: s.jd, nk: s.nk, t: s.t, yoga: s.yoga, lag: [], s0: s };
        cur.end = s.jd + stp; cur.last = s;
        const lg = cur.lag[cur.lag.length - 1];
        if (!lg || lg.sign !== s.lagna) cur.lag.push({ sign: s.lagna, start: s.jd, end: cur.end }); else lg.end = cur.end;
      } else if (cur) { cur.end = edge(cur.last.jd, s.jd, true); wins.push(cur); cur = null; }
      prev = s;
    }
    if (cur) wins.push(cur);
    for (const w of wins) { w.end = Math.min(w.end, end); const l = w.lag[w.lag.length - 1]; if (l) l.end = w.end; delete w.last; delete w.s0; }
    const good = wins.filter((w) => (w.end - w.start) * 1440 >= 47);
    if (!good.length) return null;
    // श्रेणी: उत्तम वार + (उत्तम मास/उत्तरायण) + उत्तम लग्न
    const f = di.flags;
    let score = 0;
    if (T.vg.includes(di.wd)) score++;
    if (!T.mm || !T.mm.includes(f.month)) score++;
    if (T.ut && !(f.sunSign >= 9 || f.sunSign <= 2)) score--;
    const hasGoodLagna = !T.lg || good.some((w) => w.lag.some((l) => T.lg.includes(l.sign) && (l.end - l.start) * 1440 >= 30));
    if (hasGoodLagna) score++;
    if (T.tm && good.every((w) => T.tm.includes(((w.t - 1) % 15) + 1))) score--;
    return { di, wins: good, grade: score >= 3 ? "uttam" : "madhyam", goodLagna: hasGoodLagna };
  }

  // ---------- व्यक्ति-विशेष बल (चन्द्र, तारा, गुरु, सूर्य) ----------
  function personBala(res, person, role) {
    if (!person || person.rashi == null) return null;
    const w = res.wins[0];
    const mid = res.di.samples.find((s) => s.jd >= w.start) || res.di.samples[0];
    const house = (sign) => ((sign - person.rashi + 12) % 12) + 1;
    /*v48*/ if (role === "var" || role === "kanya") { const c4 = house(mid.moonSign), o = { chandra: [4, 8, 12].includes(c4) ? "bad" : "ok", chH: c4 }; const g = house(role === "kanya" ? res.di.flags.jupSign : res.di.flags.sunSignNow); if (role === "kanya") { o.guru = [4, 8, 12].includes(g) ? "bad" : "ok"; o.guruH = g; } else { o.surya = [4, 8, 12].includes(g) ? "bad" : "ok"; o.suryaH = g; } return o; }
    const ch = house(mid.moonSign), shukla = mid.t <= 15;
    const out = { chandra: [1, 3, 6, 7, 10, 11].includes(ch) || (shukla && [2, 5, 9].includes(ch)) ? "ok" : "bad", chH: ch };
    if (person.nk != null) { const tara = ((mid.nk - person.nk + 27) % 27) % 9 + 1; out.tara = [3, 5, 7].includes(tara) ? "bad" : "ok"; out.taraN = tara; }
    if (role === "kanya") { const g = house(res.di.flags.jupSign); out.guru = [2, 5, 7, 9, 11].includes(g) ? "ok" : [4, 8, 12].includes(g) ? "bad" : "puja"; out.guruH = g; }
    if (role === "var") { const g = house(res.di.flags.sunSignNow); out.surya = [3, 6, 10, 11].includes(g) ? "ok" : [4, 8, 12].includes(g) ? "bad" : "puja"; out.suryaH = g; }
    return out;
  }

  // ---------- नाम से राशि (प्रचलित नामाक्षर) ----------
  const AK_HI = ["चू चे चो ला ली लू ले लो अ आ", "इ ई उ ऊ ए ओ वा वी वू वे वो व", "का की कू घ ङ छ के को हा कि कु", "ही हू हे हो डा डी डू डे डो ह ड हि हु", "मा मी मू मे मो टा टी टू टे म मि मु", "टो पा पी पू ष ण ठ पे पो प पि पु", "रा री रू रे रो ता ती तू ते र रि रु", "तो ना नी नू ने नो या यी यू न नि नु य", "ये यो भा भी भू धा फा ढा भे भ ध फ", "भो जा जी खी खू खे खो गा गी ज जि ख ग", "गू गे गो सा सी सू से सो दा स सि सु श शि", "दी दू थ झ ञ दे दो चा ची द दि दु च चि"];
  const AK_EN = ["chu che cho la li lu le lo a", "i u e o va vi vu ve vo v w", "ka ki ku gha chha ke ko ha k", "hi hu he ho da di du de do h d", "ma mi mu me mo m", "to pa pi pu sha tha pe po p", "ra ri ru re ro ta ti tu te r", "na ni nu ne no ya yi yu n y", "ye yo bha bhi bhu dha pha fa bhe bh f", "bho ja ji khi khu khe kho ga gi j kh g", "gu ge go sa si su se so da s", "di du tha jha de do cha chi ch"];
  function rashiFromName(name) {
    const n = String(name || "").trim();
    if (!n) return null;
    const lat = /^[a-z]/i.test(n), s = lat ? n.toLowerCase() : n;
    let best = null, bl = 0;
    (lat ? AK_EN : AK_HI).forEach((row, i) => { for (const tok of row.split(" ")) if (s.startsWith(tok) && tok.length > bl) { best = i; bl = tok.length; } });
    return best;
  }

  // ---------- वर्ष / मास ----------
  // onProgress(fraction) — UI हेतु; परिणाम: { [typeId]: { [month 1-12]: [res,…] } }
  async function scanYear(year, loc, onProgress, months) {
    const out = {};
    for (const T of CALC) out[T.id] = {};
    const ms = months || [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12];
    let done = 0;
    for (const m of ms) {
      const nd = new Date(Date.UTC(year, m, 0)).getUTCDate();
      for (const T of CALC) out[T.id][m] = [];
      for (let d = 1; d <= nd; d++) {
        const di = dayInfo(year, m, d, loc);
        for (const T of CALC) { const r = evalDay(T, di); if (r) out[T.id][m].push(r); }
        if (d % 4 === 0) await new Promise((res) => setTimeout(res, 0));
      }
      done++;
      if (onProgress) onProgress(done / ms.length);
    }
    return out;
  }

  root.Muhurta = { stateAt, setTradition: (t) => { TRAD = t; }, get tradition() { return TRAD; }, TYPES, CALC, byId, BAD_YOGA, dayInfo, dayBlocks, evalDay, scanYear, personBala, rashiFromName, lunarMonth };
})(typeof window !== "undefined" ? window : globalThis);
