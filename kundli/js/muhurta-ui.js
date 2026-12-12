/* muhurta-ui.js — मुहूर्त खण्ड: वर्ष-सारणी (मास अनुसार कितने मुहूर्त), तिथि-सूची, समय, लग्न, व्यक्ति-बल, पद्धति */
(function () {
  "use strict";
  const A = window.Astro, J = window.Jyotish, M = window.Muhurta;
  const $ = (id) => document.getElementById(id);
  const tt = (hi, en) => (window.I18N && window.I18N.lang === "en" ? en : hi);
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  if (!$("muhurtaView") || !M) return;

  const GM = [["जनवरी", "January"], ["फ़रवरी", "February"], ["मार्च", "March"], ["अप्रैल", "April"], ["मई", "May"], ["जून", "June"], ["जुलाई", "July"], ["अगस्त", "August"], ["सितम्बर", "September"], ["अक्टूबर", "October"], ["नवम्बर", "November"], ["दिसम्बर", "December"]];
  const GMS = [["जन", "Jan"], ["फ़र", "Feb"], ["मार्च", "Mar"], ["अप्रै", "Apr"], ["मई", "May"], ["जून", "Jun"], ["जुला", "Jul"], ["अग", "Aug"], ["सित", "Sep"], ["अक्टू", "Oct"], ["नव", "Nov"], ["दिस", "Dec"]];
  const MASA = [["चैत्र", "Chaitra"], ["वैशाख", "Vaishakha"], ["ज्येष्ठ", "Jyeshtha"], ["आषाढ़", "Ashadha"], ["श्रावण", "Shravana"], ["भाद्रपद", "Bhadrapada"], ["आश्विन", "Ashvin"], ["कार्तिक", "Kartika"], ["मार्गशीर्ष", "Margashirsha"], ["पौष", "Pausha"], ["माघ", "Magha"], ["फाल्गुन", "Phalguna"]];
  const VAAR = [["रवि", "Sun"], ["सोम", "Mon"], ["मंगल", "Tue"], ["बुध", "Wed"], ["गुरु", "Thu"], ["शुक्र", "Fri"], ["शनि", "Sat"]];
  const TITHI = [["प्रतिपदा", "Pratipada"], ["द्वितीया", "Dwitiya"], ["तृतीया", "Tritiya"], ["चतुर्थी", "Chaturthi"], ["पंचमी", "Panchami"], ["षष्ठी", "Shashthi"], ["सप्तमी", "Saptami"], ["अष्टमी", "Ashtami"], ["नवमी", "Navami"], ["दशमी", "Dashami"], ["एकादशी", "Ekadashi"], ["द्वादशी", "Dwadashi"], ["त्रयोदशी", "Trayodashi"], ["चतुर्दशी", "Chaturdashi"], ["पूर्णिमा", "Purnima"]];
  const L2 = (p) => tt(p[0], p[1]);
  const tName = (t) => (t === 30 ? tt("अमावस्या", "Amavasya") : `${t <= 15 ? tt("शु.", "Sh.") : tt("कृ.", "Kr.")} ${L2(TITHI[(t - 1) % 15])}`);
  const tList = (a) => a.map((n) => L2(TITHI[n - 1])).join(", ");
  const BLOCK = {
    sun: ["सूर्य-राशि (सौर मास) अनुकूल नहीं", "Sun's sign (solar month) not suitable"], month: ["चान्द्र मास अनुकूल नहीं", "Lunar month not suitable"],
    kharmas: ["खरमास (सूर्य धनु/मीन में)", "Kharmas (Sun in Sagittarius/Pisces)"], adhika: ["अधिक (मल) मास", "Adhika (Mala) masa"],
    chaturmas: ["चातुर्मास (देवशयन)", "Chaturmas (Devashayana)"], holashtak: ["होलाष्टक", "Holashtak"],
    guruAst: ["गुरु अस्त", "Jupiter combust"], shukraAst: ["शुक्र अस्त", "Venus combust"], pausha: ["पौष शुक्ल पक्ष (महाराष्ट्र/दक्षिण परम्परा)", "Pausha Shukla (Maharashtra/South tradition)"], pitru: ["पितृपक्ष", "Pitru Paksha"], vaar: ["वार अनुकूल नहीं", "Weekday not suitable"],
  };

  // ---------- पद्धति (ग्रंथ अनुसार) ----------
  const NOTE = {
    garbhadhan: ["ऋतुकाल की चौथी रात्रि के बाद की सम रात्रियाँ (6, 8, 10 …) शुभ मानी गई हैं। अमावस्या, पूर्णिमा, अष्टमी, चतुर्दशी, संक्रान्ति, श्राद्ध-दिवस व ग्रहण वर्ज्य; मूल, मघा, रेवती नक्षत्र वर्ज्य; रोहिणी, मृगशिरा, हस्त, अनुराधा, श्रवण, तीनों उत्तरा, स्वाती, शतभिषा शुभ। व्यक्तिगत विषय होने से इसकी तिथि-सूची नहीं दी गई — आचार्य से निजी परामर्श लें।", "The even nights after the 4th night of the season (6th, 8th, 10th …) are considered auspicious. Avoid Amavasya, Purnima, Ashtami, Chaturdashi, Sankranti, Shraddha days and eclipses; avoid Mula, Magha, Revati; Rohini, Mrigashira, Hasta, Anuradha, Shravana, the three Uttaras, Swati and Shatabhisha are good. Being personal, no date list is generated — consult the Acharya privately."],
    pumsavan: ["पुरुष-वार (रवि, मंगल, गुरु) व पुरुष-नक्षत्र श्रेष्ठ; रिक्ता तिथि व भद्रा वर्ज्य।", "Masculine weekdays (Sun, Tue, Thu) and nakshatras are best; avoid Rikta tithis and Bhadra."],
    simant: ["प्रायः पुंसवन की ही भाँति; गर्भिणी का चन्द्र-बल व तारा-बल देखें।", "Mostly as for Pumsavana; check the mother's Chandra-bala and Tara-bala."],
    jatakarma: ["जन्म के समय ही (नाल-छेदन से पहले) किया जाता है — इसका अलग मुहूर्त नहीं निकाला जाता। मूल, ज्येष्ठा, आश्लेषा, मघा, रेवती, अश्विनी (गण्डमूल) में जन्म हो तो 27वें दिन उसी नक्षत्र में शान्ति कराएँ।", "Done at birth itself (before cutting the cord) — no separate muhurta is fixed. If born in a Gandamula nakshatra (Mula, Jyeshtha, Ashlesha, Magha, Revati, Ashwini), perform the shanti on the 27th day in the same nakshatra."],
    namkaran: ["नाम जन्म-नक्षत्र के चरण-अक्षर से रखें (कुंडली में 'नामाक्षर' देखें)। बालक का नाम सम अक्षरों का, बालिका का विषम अक्षरों का शुभ माना गया है।", "Choose the name from the syllable of the birth-nakshatra pada (see 'Name letter' in the Kundli). Even-syllable names for boys and odd-syllable names for girls are considered auspicious."],
    nishkraman: ["तीसरे या चौथे मास में शिशु को पहली बार बाहर ले जाकर सूर्य व तारों के दर्शन; दिन के पहले भाग में।", "3rd or 4th month: take the baby out for the first sight of the Sun and stars; in the first half of the day."],
    annaprashan: ["जन्म से छठा, सातवाँ या आठवाँ मास। रिक्ता, क्षय तिथि, अष्टमी, द्वादशी वर्ज्य। शुभ लग्न में।", "6th, 7th or 8th month after birth. Avoid Rikta, kshaya tithi, Ashtami, Dwadashi. In an auspicious Lagna."],
    mundan: ["उत्तरायण श्रेष्ठ; माता गर्भवती हो (पाँचवें मास के बाद) तो मुण्डन न करें। ज्येष्ठ संतान का ज्येष्ठ मास में नहीं।", "Uttarayana is best; avoid if the mother is pregnant (past the 5th month). Not in Jyeshtha month for the eldest child."],
    karnavedh: ["पहले दायाँ (बालक) / बायाँ (बालिका) कान। केवल कार्तिक, पौष, फाल्गुन, चैत्र मास (श्रीनैमित्तिककर्मप्रकाश)।", "First the right ear (boy) / left ear (girl). Only in Kartika, Pausha, Phalguna or Chaitra."],
    vidyarambh: ["सरस्वती व गणेश पूजन के साथ; बुध व गुरु बली हों। बसन्त पंचमी व विजयादशमी स्वयंसिद्ध मुहूर्त हैं।", "With Saraswati and Ganesha puja; Mercury and Jupiter should be strong. Vasant Panchami and Vijayadashami are self-auspicious."],
    upanayan: ["बटुक का गुरु-बल (गुरु 2, 5, 7, 9, 11 में) व सूर्य-बल देखें। वेदारम्भ प्रायः उपनयन के साथ ही होता है।", "Check the boy's Guru-bala (Jupiter in 2, 5, 7, 9, 11) and Surya-bala. Vedarambha is usually done along with Upanayana."],
    keshant: ["केशान्त (गोदान) सोलहवें वर्ष में, चूडाकर्म के ही नक्षत्र-तिथि-वार से; वेदारम्भ उपनयन के मुहूर्त में। इसलिए 'चूडाकर्म' व 'उपनयन' की सूची देखें।", "Keshanta (Godana) in the 16th year, with the same nakshatra-tithi-weekday rules as Chudakarma; Vedarambha in the Upanayana muhurta. So see the 'Chudakarma' and 'Upanayana' lists."],
    samavartan: ["विद्या-समाप्ति पर स्नान-संस्कार; उपनयन के ही नक्षत्र व उत्तरायण श्रेष्ठ — 'उपनयन' की सूची देखें।", "The bath-rite at the end of study; the same nakshatras as Upanayana, Uttarayana best — see the 'Upanayana' list."],
    vivah: ["वर का सूर्य-बल, कन्या का गुरु-बल और दोनों का चन्द्र-बल अनिवार्य देखें। प्रकाशित पंचांगों की भाँति वार का बन्धन नहीं; सोम, बुध, गुरु, शुक्र उत्तम। लग्न से सप्तम व अष्टम भाव शुद्ध हों; गोधूलि लग्न आपातकाल में ग्राह्य। गुण मिलान अलग टैब में करें।", "Always check the groom's Surya-bala, the bride's Guru-bala and Chandra-bala of both. As in the published panchangs, no weekday is barred; Mon, Wed, Thu, Fri are best. The 7th and 8th from the Lagna should be clean; Godhuli lagna is acceptable in urgency. Do the Gun Milan in its own tab."],
    antyeshti: ["अन्त्येष्टि का मुहूर्त नहीं देखा जाता। पंचक (धनिष्ठा के उत्तरार्ध से रेवती तक) में मृत्यु हो तो पाँच कुश-पुत्तलों का विधान करें।", "No muhurta is taken for Antyeshti. If death occurs in Panchaka (second half of Dhanishta to Revati), perform the rite with five kusha effigies."],
    grihapravesh: ["पूर्व या उत्तर मुख द्वार श्रेष्ठ; कलश-पूजन, वास्तु-शान्ति के साथ प्रवेश। स्थिर लग्न उत्तम।", "Entry with kalash puja and vastu shanti; an east- or north-facing door is best. A fixed Lagna is excellent."],
    bhoomipujan: ["राहु-मुख (वास्तु-नाग) की दिशा देखकर खनन करें; ईशान कोण से आरम्भ।", "Dig after checking the direction of Rahu-mukha (Vastu Naga); begin from the north-east."],
    vyapar: ["स्थिर लग्न व द्वितीय/एकादश भाव शुद्ध हों; बुध-गुरु बली हों।", "A fixed Lagna, clean 2nd/11th houses; Mercury and Jupiter strong."],
    vahan: ["चर या द्विस्वभाव लग्न शुभ; वाहन-पूजन करके ही प्रयोग आरम्भ करें।", "Movable or dual Lagna is good; begin use only after vahan-puja."],
  };
  const SRC = () => tt("आधार: मुहूर्त चिन्तामणि (रामदैवज्ञ) — नक्षत्र, संस्कार, विवाह, वास्तु व गृहप्रवेश प्रकरण; मुहूर्त मार्तण्ड, नारद संहिता, वसिष्ठ संहिता, ज्योतिर्निबन्ध; संस्कारों का काल — पारस्कर गृह्यसूत्र परम्परा। तिथियाँ प्रकाशित पंचांगों से मिलाई गईं — Drik Panchang, GaneshaSpeaks, मराठी, गुजराती व तेलुगु पंचांग-सूचियाँ; सन्देश, गुजरात समाचार, जन्मभूमि, कालनिर्णय, ठाकुर प्रसाद, महावीर पंचांग आदि मुद्रित पंचांगों से मिलान हेतु तिथि-सूची के नीचे “अपने पंचांग की तिथियाँ जोड़ें”।", "Basis: Muhurta Chintamani (Ramadaivajna) — chapters on nakshatras, samskaras, marriage, vastu and griha pravesh; Muhurta Martanda, Narada Samhita, Vasishtha Samhita, Jyotirnibandha; timing of samskaras — Paraskara Grihyasutra tradition. Dates were cross-checked with published panchangs — Drik Panchang, GaneshaSpeaks, and Marathi, Gujarati and Telugu panchang lists; to compare with printed panchangs such as Sandesh, Gujarat Samachar, Janmabhoomi, Kalnirnay, Thakur Prasad or Mahavir Panchang, use “Add dates from your own panchang” below the date list.");

  function methodHtml(T) {
    const note = NOTE[T.id] ? L2(NOTE[T.id]) : "";
    if (!T.calc) return `<p>${note}</p>`;
    const rows = [
      [tt("कब (आयु / काल)", "When (age / period)"), L2(T.when)],
      [tt("शुभ नक्षत्र", "Nakshatras"), T.nak.map((i) => J.NAKSHATRA[i]).join(", ")],
      [tt("शुक्ल पक्ष तिथि", "Shukla tithis"), tList(T.ts)],
      [tt("कृष्ण पक्ष तिथि", "Krishna tithis"), T.tk.length ? tList(T.tk) : "—"],
      ...(T.tm ? [[tt("मध्यम तिथि", "Medium tithis"), tt("रिक्ता (चतुर्थी, नवमी, चतुर्दशी) — ग्राह्य, पर श्रेणी मध्यम", "Rikta (Chaturthi, Navami, Chaturdashi) — allowed, but graded medium")]] : []),
      [tt("वार", "Weekdays"), `${T.vg.map((v) => L2(VAAR[v])).join(", ")}${T.vm.length ? ` · ${tt("मध्यम", "medium")}: ${T.vm.map((v) => L2(VAAR[v])).join(", ")}` : ""}`],
    ];
    if (T.sun) rows.push([tt("सौर मास (सूर्य राशि)", "Solar month (Sun sign)"), T.sun.map((s) => J.RASHI[s]).join(", ")]);
    if (T.mu) rows.push([tt("चान्द्र मास", "Lunar month"), `${T.mu.map((m) => L2(MASA[m])).join(", ")}${T.mm ? ` · ${tt("मध्यम", "medium")}: ${T.mm.map((m) => L2(MASA[m])).join(", ")}` : ""}`]);
    if (T.lg) rows.push([tt("लग्न", "Lagna"), `${tt("उत्तम", "best")}: ${T.lg.map((s) => J.RASHI[s]).join(", ")}${T.lm && T.lm.length ? ` · ${tt("मध्यम", "medium")}: ${T.lm.map((s) => J.RASHI[s]).join(", ")}` : ""}`]);
    const vj = [T.tm ? tt("अमावस्या", "Amavasya") : tt("रिक्ता तिथि (4, 9, 14), अमावस्या", "Rikta tithis (4, 9, 14), Amavasya")];
    if (!T.noYK) vj.push(tt("भद्रा (विष्टि) व स्थिर करण (शकुनि, चतुष्पद, नाग, किंस्तुघ्न)", "Bhadra (Vishti) and the fixed karanas (Shakuni, Chatushpada, Naga, Kimstughna)"), tt("दुष्ट योग: विष्कुम्भ, अतिगण्ड, शूल, गण्ड, व्याघात, वज्र, व्यतीपात, परिघ, वैधृति", "Bad yogas: Vishkambha, Atiganda, Shula, Ganda, Vyaghata, Vajra, Vyatipata, Parigha, Vaidhriti"), tt("गण्डान्त (रेवती-अश्विनी, आश्लेषा-मघा, ज्येष्ठा-मूल सन्धि का एक-एक चरण)", "Gandanta (one pada either side of the Revati-Ashwini, Ashlesha-Magha, Jyeshtha-Mula junctions)"));
    if (!T.noRahu) vj.push(tt("राहुकाल", "Rahu Kaal"));
    if (T.pp) vj.push(tt("पितृपक्ष", "Pitru Paksha"));
    if (T.ast) vj.push(tt("गुरु या शुक्र अस्त", "Jupiter or Venus combust"));
    if (T.kh) vj.push(tt("खरमास", "Kharmas"));
    if (T.ch) vj.push(tt("चातुर्मास (देवशयनी से देवउठनी एकादशी)", "Chaturmas (Devshayani to Devuthani Ekadashi)"));
    if (T.ho) vj.push(tt("होलाष्टक", "Holashtak"));
    if (T.adh) vj.push(tt("अधिक मास", "Adhika masa"));
    rows.push([tt("वर्ज्य", "Avoid"), vj.join(" · ")]);
    if (T.id === "vivah") rows.push([tt("परम्परा-भेद", "Regional difference"), tt("महाराष्ट्र व दक्षिण भारत (मराठी, तेलुगु, कन्नड़ पंचांग) में पौष शुक्ल पक्ष भी वर्ज्य — फ़ॉर्म में “परम्परा” चुनें।", "In Maharashtra and South India (Marathi, Telugu, Kannada panchangs) Pausha Shukla is also avoided — choose the “Tradition” in the form.")]);
    if (T.noYK) rows.push([tt("पंचांग-पद्धति", "Panchang practice"), tt("प्रकाशित पंचांगों की भाँति यहाँ योग, करण व राहुकाल से दिन नहीं हटाए जाते — शुभ समय चुनते समय आचार्य भद्रा व राहुकाल अवश्य टालें।", "As in the published panchangs, days are not removed for yoga, karana or Rahu Kaal here — when fixing the exact time the Acharya should still avoid Bhadra and Rahu Kaal.")]);
    if (T.night) rows.push([tt("समय", "Time"), tt("सूर्योदय से अगले सूर्योदय तक (रात्रि भी ग्राह्य)", "Sunrise to next sunrise (night also allowed)")]);
    if (T.until) rows.push([tt("समय", "Time"), tt(`सूर्योदय से रात ${T.until}:00 बजे तक`, `Sunrise to ${T.until}:00 at night`)]);
    if (T.ut) rows.push([tt("अयन", "Ayana"), tt("उत्तरायण (सूर्य मकर–मिथुन) श्रेष्ठ; दक्षिणायन में मध्यम", "Uttarayana (Sun Capricorn–Gemini) best; Dakshinayana medium")]);
    return `<table class="mu-meth">${rows.map((r) => `<tr><th>${r[0]}</th><td>${r[1]}</td></tr>`).join("")}</table>${note ? `<p class="note">💡 ${note}</p>` : ""}`;
  }

  // ---------- फ़ॉर्म ----------
  const place = window.PlaceSearch.bindPlace("m_");
  const nowY = new Date().getFullYear(), nowM = new Date().getMonth() + 1;
  function fillForm() {
    const sel = $("m_type"), cur = sel.value || "all";
    const opt = (T) => `<option value="${T.id}">${T.ic} ${T.n ? T.n + ". " : ""}${tt(T.hi, T.en)}</option>`;
    sel.innerHTML = `<option value="all">📅 ${tt("सभी मुहूर्त — वर्ष सारणी", "All muhurtas — year table")}</option>
      <optgroup label="${tt("षोडश संस्कार", "The 16 Samskaras")}">${M.TYPES.filter((t) => t.grp === "s").map(opt).join("")}</optgroup>
      <optgroup label="${tt("अन्य शुभ कार्य", "Other auspicious works")}">${M.TYPES.filter((t) => t.grp === "o").map(opt).join("")}</optgroup>`;
    sel.value = cur;
    const ys = $("m_year"), yv = ys.value || String(nowM >= 10 ? nowY + 1 : nowY);
    ys.innerHTML = [nowY - 1, nowY, nowY + 1, nowY + 2].map((y) => `<option>${y}</option>`).join("");
    ys.value = yv;
    for (const id of ["m_r1", "m_r2"]) { const s = $(id), v = s.value; s.innerHTML = `<option value="">${tt("— नाम से स्वतः —", "— from the name —")}</option>` + J.RASHI.map((r, i) => `<option value="${i}">${r}</option>`).join(""); s.value = v; }
    const nk = $("m_nk1"), v = nk.value; nk.innerHTML = `<option value="">${tt("— ज्ञात नहीं —", "— not known —")}</option>` + J.NAKSHATRA.map((n, i) => `<option value="${i}">${n}</option>`).join(""); nk.value = v;
    onType();
  }
  function onType() {
    const T = M.byId[$("m_type").value];
    $("m_p2").hidden = !(T && T.id === "vivah");
    $("m_l1").textContent = T && T.id === "vivah" ? tt("वर का नाम", "Groom's name") : tt("जातक / यजमान का नाम (वैकल्पिक)", "Name of the person (optional)");
  }
  $("m_type").addEventListener("change", () => { onType(); if (last) { const T = M.byId[$("m_type").value]; if (T) sel.type = T.id; render(); } });

  function person(nameId, rId, nkId) {
    const nm = $(nameId).value.trim(), rv = $(rId).value;
    const rashi = rv !== "" ? +rv : M.rashiFromName(nm);
    const nk = nkId && $(nkId).value !== "" ? +$(nkId).value : null;
    return rashi == null ? (nm ? { name: nm, rashi: null } : null) : { name: nm, rashi, nk, auto: rv === "" };
  }

  // ---------- गणना ----------
  let last = null, cache = {}, sel = { type: null, month: null };
  function locNow() {
    return { lat: parseFloat($("m_lat").value), lon: parseFloat($("m_lon").value), zone: $("m_tzName").value || null, tzH: parseFloat($("m_tz").value) };
  }
  $("muForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    /*sk*/ if (["garbhadhan", "pumsavan", "simant", "namkaran", "nishkraman", "annaprashan", "mundan", "karnavedh", "vidyarambh", "upanayan", "keshant"].includes($("m_type").value)) { location.href = "/granthalaya/sanskar-paddhati/#" + $("m_type").value + "/mu"; return; }
    if (!place.ensure()) { alert(tt("कृपया स्थान चुनें।", "Please choose the place.")); return; }
    const loc = locNow();
    if (!loc.zone) { const off = Math.round(loc.tzH * 60); loc.zone = `Etc/GMT${off <= 0 ? "+" : "-"}${Math.abs(Math.round(off / 60))}`; }
    try { localStorage.setItem("muhurta-place-v1", JSON.stringify({ p: $("m_place").value, lat: loc.lat, lon: loc.lon, z: loc.zone, tz: $("m_tz").value })); } catch (er) { /* */ }
    M.setTradition($("m_trad").value);
    try { localStorage.setItem("muhurta-trad", $("m_trad").value); } catch (er) { /* */ }
    const year = +$("m_year").value, key = `${year}|${loc.lat}|${loc.lon}|${loc.zone}|${M.tradition}`;
    const rep = $("muhurtaReport");
    rep.hidden = false;
    if (!cache[key]) {
      rep.innerHTML = `<section class="card"><p>${tt("⏳ गणना हो रही है… पूरे वर्ष के हर दिन का पंचांग जाँचा जा रहा है।", "⏳ Calculating… checking the panchang of every day of the year.")}</p><div class="mu-prog"><i id="muBar"></i></div></section>`;
      cache[key] = await M.scanYear(year, loc, (f) => { const b = $("muBar"); if (b) b.style.width = `${Math.round(f * 100)}%`; });
    }
    const T = M.byId[$("m_type").value];
    last = { year, loc, data: cache[key], placeName: $("m_place").value.split(",")[0] };
    let month = year === nowY ? nowM : 1;
    if (T && T.calc) { const d = cache[key][T.id]; for (let k = 0; k < 12; k++) { const mm = ((month - 1 + k) % 12) + 1; if ((d[mm] || []).length) { month = mm; break; } } }
    sel = { type: T ? T.id : null, month };
    render();
    rep.scrollIntoView({ behavior: "smooth", block: "start" });
  });

  const fmtT = (jd, di) => {
    const ms = (jd - 2440587.5) * 86400000, o = A.tzOffsetMinutes(ms, last.loc.zone), dt = new Date(ms + o * 60000);
    const t = `${String(dt.getUTCHours()).padStart(2, "0")}:${String(dt.getUTCMinutes()).padStart(2, "0")}`;
    return dt.getUTCDate() !== di.d ? `${t}<sup>+1</sup>` : t;
  };

  function render() {
    if (!last) return;
    const { year, data } = last;
    const T0 = M.byId[$("m_type").value];
    const rows = (T0 && T0.calc ? [T0] : M.CALC).filter((T) => !["garbhadhan", "pumsavan", "simant", "namkaran", "nishkraman", "annaprashan", "mundan", "karnavedh", "vidyarambh", "upanayan", "keshant"].includes(T.id)); /*skr*/
    const p1 = person("m_n1", "m_r1", "m_nk1"), p2 = T0 && T0.id === "vivah" ? person("m_n2", "m_r2") : null;
    // वर्ष-सारणी
    let h = `<section class="card mu-year"><h2>📅 ${tt(`मुहूर्त वर्ष-सारणी ${year}`, `Muhurta year table ${year}`)}</h2>
      <p class="hint">📍 ${esc(last.placeName)} · ${tt("हर खाने में उस मास के शुभ दिनों की संख्या है — संख्या पर क्लिक करें, नीचे तिथि, समय व लग्न खुलेंगे।", "Each cell shows the number of auspicious days in that month — click a number to open the dates, times and Lagna below.")}</p>
      <div class="mu-scroll"><table class="mu-tab"><thead><tr><th>${tt("कार्य", "Work")}</th>${GM.map((m, i) => `<th>${tt(GMS[i][0], GMS[i][1])}<span class="mu-mn">${i + 1}</span></th>`).join("")}<th>${tt("कुल", "Total")}</th></tr></thead><tbody>`;
    for (const T of rows) {
      let tot = 0;
      h += `<tr><th>${T.ic} ${tt(T.hi, T.en)}</th>`;
      for (let m = 1; m <= 12; m++) {
        const list = data[T.id][m] || [], n = list.length, u = list.filter((x) => x.grade === "uttam").length;
        tot += n;
        h += `<td class="${n ? "has" : "nil"}${sel.type === T.id && sel.month === m ? " on" : ""}">${n ? `<button type="button" data-t="${T.id}" data-m="${m}" title="${tt(`उत्तम ${u}`, `best ${u}`)}">${n}</button>` : "–"}</td>`;
      }
      h += `<td class="tot">${tot}</td></tr>`;
    }
    h += `</tbody></table></div><p class="note">${tt("– = उस मास में ग्रंथोक्त नियमों से कोई शुद्ध मुहूर्त नहीं (जैसे खरमास, चातुर्मास, गुरु/शुक्र अस्त)।", "– = no pure muhurta that month under the textual rules (e.g. Kharmas, Chaturmas, Jupiter/Venus combust).")}</p></section>`;
    // तिथि-सूची
    if (sel.type && M.byId[sel.type].calc) {
      const T = M.byId[sel.type], m = sel.month, list = data[T.id][m] || [];
      h += `<section class="card mu-list" id="muList"><h2>${T.ic} ${tt(T.hi, T.en)} — ${L2(GM[m - 1])} ${year}</h2>
        <div class="mu-mnav"><button type="button" class="ghost" data-mv="-1">◀ ${L2(GM[(m + 10) % 12])}</button><b>${tt(`${list.length} शुभ दिन`, `${list.length} auspicious day(s)`)}</b><button type="button" class="ghost" data-mv="1">${L2(GM[m % 12])} ▶</button></div>`;
      if (!list.length) {
        const why = monthWhy(T, m);
        h += `<p>${tt("इस मास में कोई शुद्ध मुहूर्त नहीं मिला।", "No pure muhurta found in this month.")}${why ? ` <span class="note">(${why})</span>` : ""}</p>${refMissing(T, m)}`;
      } else {
        h += `<div class="mu-days">`;
        for (const r of list) h += dayCard(T, r, p1, p2);
        h += `</div>${refMissing(T, m)}${refList(T) ? `<p class="note">${tt("📖 पंचांग-सम्मति: यह तिथि प्रकाशित पंचांगों (भारत के शहरों हेतु) में भी है या नहीं। भारत से बाहर समय-भेद के कारण कुछ अन्तर स्वाभाविक है।", "📖 Panchang agreement: whether the date also appears in the published panchangs (made for Indian cities). Outside India some difference is natural because of the time difference.")}</p>` : ""}<div class="actions"><button type="button" class="ghost" id="muCopy">📋 ${tt("सूची कॉपी करें (WhatsApp हेतु)", "Copy list (for WhatsApp)")}</button></div>`;
      }
      h += refSummary(T) + userRefHtml(T);
      h += `<p class="note">${tt("⚠️ समय स्थान के स्थानीय समय में हैं (+1 = अगले दिन, सूर्योदय से पहले)। अन्तिम निर्णय से पहले आचार्य जातक की कुंडली से लग्न-शुद्धि, चन्द्र-तारा बल व दोष-विचार अवश्य करें।", "⚠️ Times are local to the place (+1 = next day, before sunrise). Before the final decision the Acharya should verify Lagna-shuddhi, Chandra/Tara-bala and doshas from the person's own chart.")}</p></section>`;
    }
    // पद्धति
    const MT = sel.type ? [M.byId[sel.type]] : [];
    h += `<section class="card mu-method"><h2>📖 ${tt("मुहूर्त-पद्धति (ग्रंथ अनुसार)", "Muhurta method (per the texts)")}</h2><p class="hint">${SRC()}</p>`;
    for (const T of MT) h += `<h3>${T.ic} ${tt(T.hi, T.en)}</h3>${methodHtml(T)}`;
    h += `<details class="mu-all"><summary>${tt("🕉️ षोडश संस्कार व अन्य सभी मुहूर्तों की पद्धति", "🕉️ Method for all 16 samskaras and other muhurtas")}</summary>${M.TYPES.map((T) => `<details><summary>${T.ic} ${T.n ? T.n + ". " : ""}${tt(T.hi, T.en)}</summary>${methodHtml(T)}</details>`).join("")}</details>
      <p class="note">${tt("सर्वत्र वर्ज्य: रिक्ता तिथि, अमावस्या, भद्रा, दुष्ट योग, राहुकाल, ग्रहण व उसके आसपास के दिन। स्वयंसिद्ध (अबूझ) मुहूर्त: अक्षय तृतीया, विजयादशमी, बसन्त पंचमी, देवउठनी एकादशी, चैत्र शुक्ल प्रतिपदा (कुछ परम्पराओं में) — इनमें भी आचार्य से परामर्श उचित।", "Always avoid: Rikta tithis, Amavasya, Bhadra, bad yogas, Rahu Kaal, eclipses and days around them. Self-auspicious (abujh) muhurtas: Akshaya Tritiya, Vijayadashami, Vasant Panchami, Devuthani Ekadashi, Chaitra Shukla Pratipada (in some traditions) — still best to consult the Acharya.")}</p></section>`;
    $("muhurtaReport").innerHTML = h;
    for (const b of document.querySelectorAll(".mu-tab button")) b.addEventListener("click", () => { sel = { type: b.dataset.t, month: +b.dataset.m }; render(); const l = $("muList"); if (l) l.scrollIntoView({ behavior: "smooth", block: "start" }); });
    if (sel.type && M.byId[sel.type].calc) bindUserRef(M.byId[sel.type]);
    for (const b of document.querySelectorAll("[data-mv]")) b.addEventListener("click", () => { sel.month = ((sel.month - 1 + +b.dataset.mv + 12) % 12) + 1; render(); });
    /*npdf-k*/(function () {
      if (!sel.type || !M.byId[sel.type] || !M.byId[sel.type].calc || !last) return;
      const T = M.byId[sel.type], EN = !!(window.I18N && window.I18N.lang === "en");
      const PL = EN ? last.placeName.replace(/\s*\([^)]*[ऀ-ॿ][^)]*\)/g, "").trim() : last.placeName;
      const tFull = (t) => (t === 30 ? tt("अमावस्या", "Amavasya") : (t <= 15 ? tt("शुक्ल ", "Shukla ") : tt("कृष्ण ", "Krishna ")) + L2(TITHI[(t - 1) % 15]));
      const strip = (s) => String(s).replace(/<sup>\+1<\/sup>/g, " (+1)").replace(/<[^>]+>/g, "");
      const iso = (dt) => dt.toISOString().slice(0, 10), dOf = (v) => { const [y, m, d] = v.split("-").map(Number); return new Date(Date.UTC(y, m - 1, d)); };
      const dLbl = (dt) => dt.getUTCDate() + " " + L2(GM[dt.getUTCMonth()]) + " " + dt.getUTCFullYear();
      if (!document.getElementById("npdfKcss")) { const st = document.createElement("style"); st.id = "npdfKcss"; st.textContent = ".mu-range{border:1.5px solid #d9ad3c;background:linear-gradient(110deg,#fff8e7,#fdeec8)}.mu-rg{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:8px 0}.mu-rg label{display:flex;flex-direction:column;gap:4px;font-weight:600}.mu-rg input{font:inherit;padding:8px 10px;border-radius:10px;border:1px solid #d9c49a;background:#fff}.mu-qk{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:2px 0 10px;font-size:13px}.mu-qk button{all:unset;cursor:pointer;padding:5px 12px;border-radius:999px;background:#7a1520;color:#fff;font-weight:600;font-size:13px;touch-action:manipulation}.mu-rbar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:10px 0}.mu-range .mu-date .w{display:block}"; document.head.appendChild(st); }

      async function mkPdf(list, label, pm, btn) {
        if (btn.disabled || !window.NPDF) return; btn.disabled = true;
        const H = NPDF.h, td = new Date(), nu = list.filter((r) => r.grade === "uttam").length;
        const blocks = [H.meta([[tt("कार्य", "Work"), tt(T.hi, T.en)], [tt("अवधि", "Period"), label], [tt("स्थान", "Place"), PL], [tt("गणना तिथि", "Prepared on"), td.getDate() + "-" + (td.getMonth() + 1) + "-" + td.getFullYear()]]),
          H.sum([[list.length, tt("शुभ दिन", "Auspicious days")]].concat(nu ? [[nu, tt("उत्तम", "Best")]] : [])), H.h2(tt("⭐ शुभ मुहूर्त", "⭐ Auspicious muhurtas"), "#b8862b")];
        for (const r of list) {
          const di = r.di, w0 = r.wins[0], ms = M.lunarMonth(di.rise), pu = w0.t > 15 ? (ms.idx + 1) % 12 : ms.idx, col = r.grade === "uttam" ? "#1f7a45" : "#b26a00";
          blocks.push(`<div class="pi" style="--lc:${col}"><div class="dt"><div class="dn"><b>${di.d}</b><span>${EN ? GM[di.m - 1][1].slice(0, 3) : GM[di.m - 1][0]} ${di.y}</span><span>${L2(VAAR[di.wd])}</span></div><div>` +
            `<div class="nph"><b>${tFull(w0.t)} · ${J.NAKSHATRA[w0.nk]} ${tt("नक्षत्र", "nakshatra")}</b><span class="npb">${r.grade === "uttam" ? tt("उत्तम", "Best") : tt("मध्यम", "Medium")}</span></div>` +
            `<p>📅 <b>${L2(MASA[ms.idx])}${ms.adhika ? tt(" (अधिक)", " (adhika)") : ""} ${tt("मास (अमान्त)", "(amanta)")} / ${L2(MASA[pu])} ${tt("मास (पूर्णिमान्त)", "(purnimanta)")}</b></p>` +
            `<p class="best">⭐ ${tt("शुभ समय", "Auspicious time")}: ${r.wins.map((w) => strip(fmtT(w.start, di)) + " – " + strip(fmtT(w.end, di))).join(", ")}</p></div></div></div>`);
        }
        blocks.push(H.note(tt("<b>आधार:</b> मुहूर्त चिन्तामणि आदि ग्रंथ। समय स्थान के स्थानीय समय में (+1 = अगले दिन)। अन्तिम निर्णय आचार्य कुल-परम्परा देखकर करें।", "<b>Basis:</b> Muhurta Chintamani and other texts. Times are local (+1 = next day). Final decision by the Acharya.")));
        const title = tt(T.hi, T.en) + (/मुहूर्त|uhurt/.test(tt(T.hi, T.en)) ? "" : tt(" मुहूर्त", " Muhurta"));
        try { await NPDF.make({ title, sub: tt("शुभ मुहूर्त पत्रक", "Auspicious Muhurta") + " · " + label + " · " + PL, blocks, en: EN, filename: `Muhurat-${T.en.replace(/[^\w]+/g, "-")}-${label.replace(/[^\wऀ-ॿ]+/g, "-")}.pdf`.replace(/-+/g, "-"), msg: pm }); } catch (e) { /* message shown */ } finally { btn.disabled = false; }
      }

      // 1) PDF of the month list
      const cp = $("muCopy"), ml = (last.data[T.id] || {})[sel.month] || [];
      if (cp && ml.length) {
        const b = document.createElement("button"); b.type = "button"; b.className = cp.className; b.textContent = "📄 PDF"; b.style.marginLeft = "6px"; cp.after(b);
        const pm = document.createElement("p"); pm.className = "note"; b.parentNode.after(pm);
        b.addEventListener("click", () => mkPdf(ml, L2(GM[sel.month - 1]) + " " + last.year, pm, b));
      }

      // 2) from date – to date
      const anchor = $("muList"); if (!anchor) return;
      const KR = window.__muRange || (window.__muRange = (() => { const t0 = new Date(); const f = new Date(Date.UTC(t0.getFullYear(), t0.getMonth(), t0.getDate())); return { f: iso(f), t: iso(new Date(f.getTime() + 60 * 864e5)) }; })());
      const box = document.createElement("section"); box.className = "card mu-range"; box.id = "muRange";
      box.innerHTML = `<h2>📅 ${tt("तारीख़ से तारीख़ तक मुहूर्त", "Muhurta between two dates")} — ${T.ic} ${tt(T.hi, T.en)}</h2>
        <div class="mu-rg"><label>${tt("कब से", "From")}<input type="date" id="kF" value="${KR.f}"></label><label>${tt("कब तक", "To")}<input type="date" id="kT" value="${KR.t}"></label></div>
        <div class="mu-qk"><span>${tt("झट से चुनें:", "Quick:")}</span>${[1, 2, 3, 6].map((n) => `<button type="button" data-mo="${n}">${n} ${tt("मास", n > 1 ? "months" : "month")}</button>`).join("")}</div>
        <button type="button" class="primary" id="kGo">🪔 ${tt("इन तारीख़ों के मुहूर्त देखें", "Show muhurtas for these dates")}</button><div id="kOut"></div>`;
      anchor.parentNode.insertBefore(box, anchor);
      box.querySelectorAll(".mu-qk button").forEach((b) => b.addEventListener("click", () => { const f = $("kF").value ? dOf($("kF").value) : new Date(); if (!$("kF").value) $("kF").value = iso(f); const d = new Date(f.getTime()); d.setUTCMonth(d.getUTCMonth() + +b.dataset.mo); $("kT").value = iso(d); }));
      const extra = window.__muRangeCache || (window.__muRangeCache = {});
      $("kGo").addEventListener("click", async () => {
        const out = $("kOut"); if (!$("kF").value || !$("kT").value) return;
        let f = dOf($("kF").value), t = dOf($("kT").value); if (t < f) { const x = f; f = t; t = x; }
        if (t - f > 400 * 864e5) t = new Date(f.getTime() + 400 * 864e5);
        KR.f = iso(f); KR.t = iso(t);
        out.innerHTML = `<p class="note">⏳ ${tt("गणना हो रही है…", "Calculating…")}</p>`;
        const need = {}; for (let d = new Date(f.getTime()); d <= t; d.setUTCMonth(d.getUTCMonth() + 1, 1)) (need[d.getUTCFullYear()] = need[d.getUTCFullYear()] || new Set()).add(d.getUTCMonth() + 1);
        need[t.getUTCFullYear()] = (need[t.getUTCFullYear()] || new Set()).add(t.getUTCMonth() + 1);
        const list = [];
        for (const y of Object.keys(need).map(Number).sort()) {
          for (const m of [...need[y]].sort((a, b) => a - b)) {
            let days;
            if (y === last.year) days = (last.data[T.id] || {})[m] || [];
            else {
              const key = `${y}|${m}|${last.loc.lat}|${last.loc.lon}|${last.loc.zone}|${M.tradition}`;
              if (!extra[key]) extra[key] = await M.scanYear(y, last.loc, null, [m]);
              days = (extra[key][T.id] || {})[m] || [];
            }
            for (const r of days) { const dt = Date.UTC(r.di.y, r.di.m - 1, r.di.d); if (dt >= f.getTime() && dt <= t.getTime()) list.push(r); }
          }
        }
        const p1 = person("m_n1", "m_r1", "m_nk1"), p2 = T.id === "vivah" ? person("m_n2", "m_r2") : null, label = dLbl(f) + " – " + dLbl(t);
        out.innerHTML = `<div class="mu-rbar"><b>${tt(`${list.length} शुभ दिन`, `${list.length} auspicious day(s)`)}</b> <span class="note">${label}</span>${list.length ? ` <button type="button" class="primary" id="kPdf">📄 PDF</button>` : ""}</div><p class="note" id="kMsg"></p>` +
          (list.length ? `<div class="mu-days">${list.map((r) => dayCard(T, r, p1, p2).replace('<span class="w">', `<span class="w">${tt(GMS[r.di.m - 1][0], GMS[r.di.m - 1][1])}</span><span class="w">`)).join("")}</div>` : `<p>${tt("इन तारीख़ों के बीच ग्रंथोक्त नियमों से कोई शुद्ध मुहूर्त नहीं मिला।", "No pure muhurta between these dates by the rules of the texts.")}</p>`);
        const kp = $("kPdf"); if (kp) kp.addEventListener("click", () => mkPdf(list, label, $("kMsg"), kp));
      });
    })();/*/npdf-k*/
    const cp = $("muCopy");
    if (cp) cp.addEventListener("click", () => { const txt = copyText(); try { navigator.clipboard.writeText(txt); cp.textContent = tt("✅ कॉपी हो गया", "✅ Copied"); } catch (er) { prompt("", txt); } });
  }

  function monthWhy(T, m) {
    const di = M.dayInfo(last.year, m, 15, last.loc, 360);
    if (!di) return "";
    return M.dayBlocks(T, di).filter((k) => k !== "vaar").map((k) => L2(BLOCK[k])).join(", ");
  }

  const BAL = { ok: "✅", bad: "❌", puja: "🙏" };
  function balaHtml(b, p, role) {
    if (!b) return p && p.name ? `<span class="mu-bal">${esc(p.name)}: ${tt("नाम से राशि नहीं मिली — राशि चुनें", "rashi not found from the name — choose it")}</span>` : "";
    const parts = [`${tt("चन्द्र", "Moon")} ${BAL[b.chandra]}<sub>${b.chH}</sub>`];
    if (b.tara) parts.push(`${tt("तारा", "Tara")} ${BAL[b.tara]}<sub>${b.taraN}</sub>`);
    if (b.guru) parts.push(`${tt("गुरु", "Jupiter")} ${BAL[b.guru]}<sub>${b.guruH}</sub>`);
    if (b.surya) parts.push(`${tt("सूर्य", "Sun")} ${BAL[b.surya]}<sub>${b.suryaH}</sub>`);
    return `<span class="mu-bal ${Object.values(b).includes("bad") ? "bad" : ""}">${esc(p.name || "")} (${J.RASHI[p.rashi]}${p.auto ? "*" : ""}): ${parts.join(" ")}</span>`;
  }

  // प्रकाशित पंचांगों से मिलान (जिस वर्ष का सन्दर्भ उपलब्ध हो)
  // आचार्य द्वारा जोड़े गए पंचांग (जैसे सन्देश) — इसी डिवाइस में सुरक्षित
  const UKEY = "muhurta-user-ref-v1";
  const userRef = () => { try { return JSON.parse(localStorage.getItem(UKEY) || "{}"); } catch (e) { return {}; } };
  function refList(T) {
    const R = ((window.MUHURTA_REF || {})[last.year] || {})[T.id] || [];
    const U = ((userRef()[last.year] || {})[T.id] || []).map(([n, ds]) => ["user", n, n, ds]);
    const all = [...U, ...R];
    return all.length ? all : null;
  }
  // "15/1, 18/1 …" या "2027-01-15" या मास-पंक्ति "जनवरी: 15, 18" → MMDD सूची
  const MN = [["jan", "जन", "જાન"], ["feb", "फ़र", "फर", "ફે"], ["mar", "मार्च", "માર્ચ"], ["apr", "अप्रै", "એપ્રિ"], ["may", "मई", "મે"], ["jun", "जून", "જૂન"], ["jul", "जुला", "જુલા"], ["aug", "अग", "ઓગ"], ["sep", "सित", "સપ્ટે"], ["oct", "अक्टू", "ઓક્ટો"], ["nov", "नव", "નવે"], ["dec", "दिस", "ડિસે"]];
  function parseDates(txt, year) {
    const out = new Set();
    const t = String(txt).replace(/[०-९]/g, (c) => "०१२३४५६७८९".indexOf(c)).replace(/[૦-૯]/g, (c) => "૦૧૨૩૪૫૬૭૮૯".indexOf(c));
    for (const m of t.matchAll(/(\d{4})-(\d{1,2})-(\d{1,2})/g)) if (+m[1] === year) out.add(`${m[2].padStart(2, "0")}${m[3].padStart(2, "0")}`);
    const t2 = t.replace(/\d{4}-\d{1,2}-\d{1,2}/g, " ");
    for (const m of t2.matchAll(/\b(\d{1,2})\s*[\/.]\s*(\d{1,2})\b/g)) out.add(`${m[2].padStart(2, "0")}${m[1].padStart(2, "0")}`);
    for (const line of t2.replace(/\b\d{1,2}\s*[\/.]\s*\d{1,2}\b/g, " ").split(/\n/)) {
      const low = line.toLowerCase(), mi = MN.findIndex((a) => a.some((w) => low.includes(w)));
      if (mi < 0) continue;
      for (const d of line.replace(/\d{4}/g, " ").match(/\b\d{1,2}\b/g) || []) if (+d >= 1 && +d <= 31) out.add(`${String(mi + 1).padStart(2, "0")}${d.padStart(2, "0")}`);
    }
    return [...out].filter((k) => +k.slice(0, 2) >= 1 && +k.slice(0, 2) <= 12).sort();
  }
  function userRefHtml(T) {
    const U = (userRef()[last.year] || {})[T.id] || [];
    return `<details class="mu-uref"><summary>➕ ${tt(`अपने पंचांग की तिथियाँ जोड़ें — जैसे सन्देश पंचांग (${last.year}, ${T.hi})`, `Add dates from your own panchang — e.g. Sandesh Panchang (${last.year}, ${T.en})`)}</summary>
      <p class="hint">${tt("मुद्रित पंचांग (सन्देश, गुजरात समाचार, जन्मभूमि, कालनिर्णय, ठाकुर प्रसाद, महावीर, निर्णय सागर, विश्व विजय आदि) की सूची यहाँ लिखें — हर तिथि पर उसका ✓/✗ भी दिखेगा। लिखने का ढंग: “15/1, 18/1, 2/2” या हर मास की पंक्ति “जनवरी: 15, 18, 19”।", "Type the list from a printed panchang (Sandesh, Gujarat Samachar, Janmabhoomi, Kalnirnay, Thakur Prasad, Mahavir, Nirnay Sagar, Vishva Vijay etc.) — each date will then also show its ✓/✗. Format: “15/1, 18/1, 2/2” or one line per month “January: 15, 18, 19”.")}</p>
      <div class="grid"><label><span>${tt("पंचांग का नाम", "Panchang name")}</span><input id="muRefName" value="${tt("सन्देश पंचांग", "Sandesh Panchang")}"></label>
      <label class="wide"><span>${tt("तिथियाँ", "Dates")}</span><textarea id="muRefDates" rows="4" placeholder="जनवरी: 15, 18, 19, 20&#10;फ़रवरी: 2, 3, 9, 10"></textarea></label></div>
      <div class="actions"><button type="button" class="ghost" id="muRefSave">💾 ${tt("सहेजें व मिलाएँ", "Save & compare")}</button></div>
      ${U.length ? `<p class="note">${U.map(([n, ds], i) => `<span class="mu-uitem">📘 ${esc(n)} — ${ds ? ds.split(" ").length : 0} ${tt("तिथियाँ", "dates")} <button type="button" class="linkbtn" data-urdel="${i}">✕ ${tt("हटाएँ", "remove")}</button></span>`).join(" ")}</p>` : ""}
    </details>`;
  }
  function bindUserRef(T) {
    const save = $("muRefSave");
    if (!save) return;
    save.addEventListener("click", () => {
      const name = $("muRefName").value.trim() || tt("मेरा पंचांग", "My panchang");
      const ds = parseDates($("muRefDates").value, last.year);
      if (!ds.length) { alert(tt("कोई तिथि नहीं पढ़ी जा सकी — जैसे “15/1, 18/1” लिखें।", "No dates could be read — write e.g. “15/1, 18/1”.")); return; }
      const all = userRef(); all[last.year] = all[last.year] || {}; const L = (all[last.year][T.id] = all[last.year][T.id] || []);
      const ex = L.find((x) => x[0] === name);
      if (ex) ex[1] = [...new Set([...ex[1].split(" ").filter(Boolean), ...ds])].sort().join(" "); else L.push([name, ds.join(" ")]);
      try { localStorage.setItem(UKEY, JSON.stringify(all)); } catch (e) { /* */ }
      render();
    });
    for (const b of document.querySelectorAll("[data-urdel]")) b.addEventListener("click", () => {
      const all = userRef(); const L = ((all[last.year] || {})[T.id]) || []; L.splice(+b.dataset.urdel, 1);
      try { localStorage.setItem(UKEY, JSON.stringify(all)); } catch (e) { /* */ }
      render();
    });
  }
  // पूरे वर्ष का मिलान-सार: हमारी कितनी तिथियाँ उस पंचांग में हैं
  function refSummary(T) {
    const L = refList(T);
    if (!L) return "";
    const ours = [];
    for (let m = 1; m <= 12; m++) for (const r of last.data[T.id][m] || []) ours.push(`${String(m).padStart(2, "0")}${String(r.di.d).padStart(2, "0")}`);
    const rows = L.map(([, hi, en, ds]) => { const S = new Set(ds.split(" ").filter(Boolean)); const both = ours.filter((k) => S.has(k)).length; return `<tr><td>${esc(tt(hi, en))}</td><td>${S.size}</td><td>${both} / ${ours.length}</td></tr>`; }).join("");
    return `<details class="mu-sum"><summary>📊 ${tt(`पंचांगों से मिलान — पूरा वर्ष ${last.year}`, `Comparison with panchangs — full year ${last.year}`)}</summary><table class="mu-meth"><tr><th>${tt("पंचांग", "Panchang")}</th><th>${tt("उनकी तिथियाँ", "Their dates")}</th><th>${tt("हमारी तिथियाँ जो उनमें भी हैं", "Our dates also in theirs")}</th></tr>${rows}</table></details>`;
  }
  function refBadge(T, di) {
    const L = refList(T);
    if (!L) return "";
    const k = `${String(di.m).padStart(2, "0")}${String(di.d).padStart(2, "0")}`;
    const hit = L.map(([, hi, en, ds]) => ({ n: tt(hi, en), ok: ds.split(" ").includes(k) }));
    const c = hit.filter((h) => h.ok).length;
    return `<div class="mu-ref ${c ? "" : "none"}">📖 ${tt("पंचांग-सम्मति", "Panchang agreement")}: ${hit.map((h) => `<span class="${h.ok ? "y" : "n"}">${h.ok ? "✓" : "✗"} ${esc(h.n.split(" (")[0])}</span>`).join(" ")}</div>`;
  }
  function refMissing(T, m) {
    const L = refList(T);
    if (!L) return "";
    const ours = new Set((last.data[T.id][m] || []).map((r) => r.di.d));
    const cnt = {};
    for (const [, hi, en, ds] of L) for (const k of ds.split(" ")) if (+k.slice(0, 2) === m && !ours.has(+k.slice(2))) (cnt[+k.slice(2)] = cnt[+k.slice(2)] || []).push(tt(hi, en).split(" (")[0]);
    const ks = Object.keys(cnt).map(Number).sort((a, b) => a - b);
    if (!ks.length) return "";
    return `<p class="note mu-refmiss">📖 ${tt("कुछ पंचांगों में ये तिथियाँ भी हैं, पर यहाँ के नियमों से शुद्ध नहीं निकलीं (बहुत छोटा समय, गण्डान्त, दुष्ट योग/करण, क्षेत्रीय भेद आदि)", "Some panchangs also list these dates, but they do not pass the rules here (very short window, gandanta, bad yoga/karana, regional difference etc.)")}: ${ks.map((d) => `<b>${d}</b> (${cnt[d].join(", ")})`).join(" · ")}</p>`;
  }
  function dayCard(T, r, p1, p2) {
    const di = r.di, w0 = r.wins[0];
    const b1 = p1 ? (p1.rashi != null ? M.personBala(r, p1, T.id === "vivah" ? "var" : null) : null) : null;
    const b2 = p2 ? (p2.rashi != null ? M.personBala(r, p2, "kanya") : null) : null;
    const wins = r.wins.map((w) => `<li><b>${fmtT(w.start, di)} – ${fmtT(w.end, di)}</b> · ${J.NAKSHATRA[w.nk]} · ${tName(w.t)}
      <div class="mu-lag">${w.lag.filter((l) => (l.end - l.start) * 1440 >= 10).map((l) => `<span class="${T.lg && T.lg.includes(l.sign) ? "g" : T.lm && T.lm.includes(l.sign) ? "m" : ""}">${J.RASHI[l.sign]} ${fmtT(l.start, di)}–${fmtT(l.end, di)}</span>`).join("")}</div></li>`).join("");
    const masa = M.lunarMonth(di.rise);
    return `<article class="mu-day ${r.grade}"><div class="mu-date"><span class="d">${di.d}</span><span class="w">${L2(VAAR[di.wd])}</span></div>
      <div class="mu-body"><div class="mu-top"><span class="mu-grade">${r.grade === "uttam" ? tt("⭐ उत्तम", "⭐ Best") : tt("मध्यम", "Medium")}</span> <span class="note">${tName(w0.t)} · ${L2(MASA[masa.idx])}${masa.adhika ? tt(" (अधिक)", " (adhika)") : ""} ${tt("मास (अमान्त)", "(amanta)")} / ${L2(MASA[w0.t > 15 ? (masa.idx + 1) % 12 : masa.idx])} ${tt("मास (पूर्णिमान्त)", "(purnimanta)")}</span></div>
      <ul>${wins}</ul>${refBadge(T, di)}${b1 || p1 ? balaHtml(b1, p1) : ""}${b2 || p2 ? balaHtml(b2, p2) : ""}</div></article>`;
  }

  function copyText() {
    const T = M.byId[sel.type], m = sel.month, list = last.data[T.id][m] || [];
    const strip = (s) => s.replace(/<sup>\+1<\/sup>/g, "(+1)");
    const lines = [`🕉️ ${tt(T.hi, T.en)} ${tt("मुहूर्त", "muhurta")} — ${L2(GM[m - 1])} ${last.year} (📍 ${last.placeName})`, ""];
    for (const r of list) {
      const w = r.wins.map((x) => `${strip(fmtT(x.start, r.di))}–${strip(fmtT(x.end, r.di))}`).join(", ");
      lines.push(`${r.grade === "uttam" ? "⭐" : "•"} ${r.di.d} ${L2(GM[m - 1])} (${L2(VAAR[r.di.wd])}) — ${w} · ${J.NAKSHATRA[r.wins[0].nk]}, ${tName(r.wins[0].t)}`);
    }
    lines.push("", "नियति ज्योतिष कार्यालय · Niyati Jyotish Karyalaya");
    return lines.join("\n");
  }

  // पिछला स्थान याद रखें, अन्यथा लंदन
  try {
    const s = JSON.parse(localStorage.getItem("muhurta-place-v1") || "null");
    const d = s || { p: "London, United Kingdom", lat: 51.5074, lon: -0.1278, z: "Europe/London", tz: 0 };
    $("m_place").value = d.p; $("m_lat").value = d.lat; $("m_lon").value = d.lon; $("m_tzName").value = d.z; $("m_tz").value = d.tz;
  } catch (e) { /* */ }
  try { const tr = localStorage.getItem("muhurta-trad"); if (tr) $("m_trad").value = tr; } catch (e) { /* */ }
  fillForm();
  if (window.I18N) window.I18N.onChange(() => { fillForm(); render(); });
})();
