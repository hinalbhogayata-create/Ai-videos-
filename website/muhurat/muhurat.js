/* Niyati — Muhurat Portal: daily Panchang, janma nakshatra and auto-suggested muhurats
   (Muhurta Chintamani rules via ../namkaran/lib/muhurta.js; Lahiri ayanamsa, Drik method) */
(function () {
  "use strict";
  const $ = (id) => document.getElementById(id);
  const A = window.Astro, M = window.Muhurta;

  // ---------- Priest login (same Acharya password and saved session as the Kundli app) ----------
  const HASH = "726641d49087d4c9ff612dbc80a9325ad3691e6d1ea4f00e681c08435c7a8b97", SALT = "niyati-jyotish-karyalaya:", KEY = "niyati-acharya";
  async function sha(t) { const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(t)); return [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, "0")).join(""); }
  let started = false;
  function unlock() { $("lock").hidden = true; $("lock").style.display = "none"; $("app").hidden = false; if (!started) { started = true; start(); } }
  $("lockForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    try {
      if ((await sha(SALT + $("lockPw").value.trim())) === HASH) { try { localStorage.setItem(KEY, HASH); } catch (x) { /* */ } unlock(); }
      else $("lockErr").textContent = "पासवर्ड ग़लत है · Wrong password";
    } catch (x) { $("lockErr").textContent = "https लिंक से खोलें · Open via https"; }
  });

  // ---------- Names ----------
  const NAK = ["अश्विनी", "भरणी", "कृत्तिका", "रोहिणी", "मृगशिरा", "आर्द्रा", "पुनर्वसु", "पुष्य", "आश्लेषा", "मघा", "पूर्वा फाल्गुनी", "उत्तरा फाल्गुनी", "हस्त", "चित्रा", "स्वाती", "विशाखा", "अनुराधा", "ज्येष्ठा", "मूल", "पूर्वाषाढ़ा", "उत्तराषाढ़ा", "श्रवण", "धनिष्ठा", "शतभिषा", "पूर्वा भाद्रपद", "उत्तरा भाद्रपद", "रेवती"];
  const PADA = ["चू चे चो ला", "ली लू ले लो", "अ इ उ ए", "ओ वा वी वू", "वे वो का की", "कु घ ङ छ", "के को हा ही", "हु हे हो डा", "डी डू डे डो", "मा मी मू मे", "मो टा टी टू", "टे टो पा पी", "पू ष ण ठ", "पे पो रा री", "रू रे रो ता", "ती तू ते तो", "ना नी नू ने", "नो या यी यू", "ये यो भा भी", "भू धा फा ढा", "भे भो जा जी", "खी खू खे खो", "गा गी गु गे", "गो सा सी सू", "से सो दा दी", "दू थ झ ञ", "दे दो चा ची"].map((s) => s.split(" "));
  const RASHI = ["मेष", "वृषभ", "मिथुन", "कर्क", "सिंह", "कन्या", "तुला", "वृश्चिक", "धनु", "मकर", "कुम्भ", "मीन"];
  const GRAHA = ["सूर्य", "चन्द्र", "मंगल", "बुध", "गुरु", "शुक्र", "शनि", "राहु", "केतु"];
  const RASHI_LORD = [2, 5, 3, 1, 0, 3, 5, 2, 4, 6, 6, 4];
  const NAK_LORD = [8, 5, 0, 1, 2, 7, 4, 6, 3];
  const GANA = "देव मनुष्य राक्षस मनुष्य देव मनुष्य देव देव राक्षस राक्षस मनुष्य मनुष्य देव राक्षस देव राक्षस देव राक्षस राक्षस मनुष्य मनुष्य देव राक्षस राक्षस मनुष्य मनुष्य देव".split(" ");
  const NADI = ["आदि", "मध्य", "अन्त्य"], NADI_OF = [0, 1, 2, 2, 1, 0, 0, 1, 2, 2, 1, 0, 0, 1, 2, 2, 1, 0, 0, 1, 2, 2, 1, 0, 0, 1, 2];
  const TITHI = ["प्रतिपदा", "द्वितीया", "तृतीया", "चतुर्थी", "पंचमी", "षष्ठी", "सप्तमी", "अष्टमी", "नवमी", "दशमी", "एकादशी", "द्वादशी", "त्रयोदशी", "चतुर्दशी", "पूर्णिमा"];
  const YOGA = ["विष्कुम्भ", "प्रीति", "आयुष्मान", "सौभाग्य", "शोभन", "अतिगण्ड", "सुकर्मा", "धृति", "शूल", "गण्ड", "वृद्धि", "ध्रुव", "व्याघात", "हर्षण", "वज्र", "सिद्धि", "व्यतीपात", "वरीयान", "परिघ", "शिव", "सिद्ध", "साध्य", "शुभ", "शुक्ल", "ब्रह्म", "इन्द्र", "वैधृति"];
  const KAR7 = ["बव", "बालव", "कौलव", "तैतिल", "गर", "वणिज", "विष्टि (भद्रा)"];
  const VAAR = ["रविवार", "सोमवार", "मंगलवार", "बुधवार", "गुरुवार", "शुक्रवार", "शनिवार"];
  const MASA = ["चैत्र", "वैशाख", "ज्येष्ठ", "आषाढ़", "श्रावण", "भाद्रपद", "आश्विन", "कार्तिक", "मार्गशीर्ष", "पौष", "माघ", "फाल्गुन"];
  const RITU = ["वसन्त", "ग्रीष्म", "वर्षा", "शरद्", "हेमन्त", "शिशिर"];
  const MONTH = ["जनवरी", "फ़रवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई", "अगस्त", "सितम्बर", "अक्टूबर", "नवम्बर", "दिसम्बर"];
  const TARA = ["", "जन्म", "सम्पत्", "विपत्", "क्षेम", "प्रत्यरि", "साधक", "वध", "मित्र", "अतिमित्र"];
  const NK = 360 / 27;
  const tithiName = (t) => (t === 30 ? "अमावस्या" : (t <= 15 ? "शुक्ल " : "कृष्ण ") + TITHI[(t - 1) % 15]);
  const karanaName = (k) => (k === 0 ? "किंस्तुघ्न" : k >= 57 ? ["शकुनि", "चतुष्पद", "नाग"][k - 57] : KAR7[(k - 1) % 7]);

  // ---------- Places ----------
  const EXTRA = [["लेस्टर (Leicester)", "UK", 52.6369, -1.1398], ["बर्मिंघम (Birmingham)", "UK", 52.4862, -1.8904], ["मैनचेस्टर (Manchester)", "UK", 53.4808, -2.2426],
    ["लीड्स (Leeds)", "UK", 53.8008, -1.5491], ["ब्रैडफ़ोर्ड (Bradford)", "UK", 53.796, -1.7594], ["कोवेंट्री (Coventry)", "UK", 52.4068, -1.5197],
    ["वॉल्वरहैम्पटन (Wolverhampton)", "UK", 52.5862, -2.1288], ["नॉटिंघम (Nottingham)", "UK", 52.9548, -1.1581], ["ल्यूटन (Luton)", "UK", 51.8787, -0.42],
    ["स्लाउ (Slough)", "UK", 51.5105, -0.5950], ["वेम्बली / हैरो (Wembley, Harrow)", "UK", 51.5588, -0.2817], ["मिल्टन कीन्स (Milton Keynes)", "UK", 52.0406, -0.7594],
    ["रीडिंग (Reading)", "UK", 51.4543, -0.9781], ["ब्रिस्टल (Bristol)", "UK", 51.4545, -2.5879], ["कार्डिफ़ (Cardiff)", "UK", 51.4816, -3.1791],
    ["साउथैम्पटन (Southampton)", "UK", 50.9097, -1.4044], ["प्रेस्टन (Preston)", "UK", 53.7632, -2.7031], ["बोल्टन (Bolton)", "UK", 53.5769, -2.4282],
    ["एडिनबरा (Edinburgh)", "UK", 55.9533, -3.1883], ["ग्लासगो (Glasgow)", "UK", 55.8642, -4.2518], ["बेलफ़ास्ट (Belfast)", "UK", 54.5973, -5.9301]]
    .map(([name, region, lat, lon]) => ({ name, region, lat, lon, tz: "Europe/London" }));
  EXTRA.push({ name: "डबलिन (Dublin)", region: "Ireland", lat: 53.3498, lon: -6.2603, tz: "Europe/Dublin" });
  const CITIES = [...(window.CITIES || []), ...EXTRA].filter((c, i, a) => a.findIndex((x) => x.name === c.name) === i);
  const label = (c) => `${c.name}, ${c.region}`;
  $("cityList").innerHTML = CITIES.map((c) => `<option value="${label(c).replace(/"/g, "&quot;")}">`).join("");
  function findCity(v) {
    v = String(v || "").trim().toLowerCase();
    if (!v) return null;
    return CITIES.find((c) => label(c).toLowerCase() === v) || CITIES.find((c) => c.name.toLowerCase().includes(v) || label(c).toLowerCase().startsWith(v)) || null;
  }
  // a place field: text input (with datalist) + optional custom lat/lon/zone
  function placeOf(prefix) {
    const c = findCity($(prefix + "Place").value);
    if (c) return { name: c.name, lat: c.lat, lon: c.lon, zone: c.tz };
    const lat = parseFloat($(prefix + "Lat").value), lon = parseFloat($(prefix + "Lon").value);
    if (isFinite(lat) && isFinite(lon)) return { name: $(prefix + "Place").value || `${lat}, ${lon}`, lat, lon, zone: $(prefix + "Zone").value.trim() || "Europe/London" };
    return null;
  }

  // ---------- helpers ----------
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const tm = (jd, zone) => new Date((jd - 2440587.5) * 86400000).toLocaleTimeString("en-GB", { timeZone: zone, hour: "2-digit", minute: "2-digit" });
  const dKey = (jd, zone) => new Date((jd - 2440587.5) * 86400000).toLocaleDateString("en-CA", { timeZone: zone });
  const tmD = (jd, zone, baseJd) => { const t = tm(jd, zone); return dKey(jd, zone) !== dKey(baseJd, zone) ? `${t} <small>(अगले दिन)</small>` : t; };
  const addDays = (y, m, d, n) => { const t = new Date(Date.UTC(y, m - 1, d + n)); return [t.getUTCFullYear(), t.getUTCMonth() + 1, t.getUTCDate()]; };
  const dLabel = (y, m, d, wd) => `${d} ${MONTH[m - 1]} ${y} · ${VAAR[wd]}`;
  const localJd = (y, m, d, h, mi, zone) => { const off = A.offsetForLocal(y, m, d, h, mi, zone); return A.dateToJd(new Date(Date.UTC(y, m - 1, d, h, mi) - off * 60000)); };
  const elong = (s) => A.norm(s.Moon - s.Sun);
  const P = {
    tithi: (s) => Math.floor(elong(s) / 12),
    nak: (s) => Math.floor(s.Moon / NK),
    yoga: (s) => Math.floor(A.norm(s.Sun + s.Moon) / NK),
    karana: (s) => Math.floor(elong(s) / 6),
    moonSign: (s) => Math.floor(s.Moon / 30),
  };
  // the moment the given panchang element changes after jd0 (30-min scan, then bisection to ~1 min)
  function endOf(fn, jd0) {
    const v0 = fn(A.siderealPositionsAt(jd0));
    let a = jd0, b = jd0;
    for (let i = 0; i < 160; i++) { b = a + 1 / 48; if (fn(A.siderealPositionsAt(b)) !== v0) break; a = b; }
    for (let i = 0; i < 12; i++) { const c = (a + b) / 2; if (fn(A.siderealPositionsAt(c)) === v0) a = c; else b = c; }
    return b;
  }
  // element at sunrise + any that begin before next sunrise
  function sequence(fn, rise, rise2) {
    const out = []; let jd = rise;
    for (let i = 0; i < 4 && jd < rise2; i++) { const v = fn(A.siderealPositionsAt(jd + 1e-6)); const e = endOf(fn, jd + 1e-6); out.push({ v, end: e }); jd = e; }
    return out;
  }

  // ---------- 1. Panchang of a day ----------
  function panchang() {
    const loc = placeOf("p"), box = $("pOut");
    if (!loc) { box.innerHTML = `<p class="warn">स्थान चुनें · Choose a place</p>`; return; }
    const [y, m, d] = ($("pDate").value || new Date().toISOString().slice(0, 10)).split("-").map(Number);
    const di = M.dayInfo(y, m, d, loc, 10);
    if (!di) { box.innerHTML = `<p class="warn">इस स्थान पर सूर्योदय नहीं (ध्रुवीय क्षेत्र)</p>`; return; }
    const z = loc.zone, f = di.flags;
    const seq = (fn, nameFn) => sequence(fn, di.rise, di.rise2).map((x, i, a) => `${i ? "<br><small>फिर</small> " : ""}<b>${nameFn(x.v)}</b>${` <small>${tmD(x.end, z, di.rise)} तक</small>`}`).join("");
    const s0 = A.siderealPositionsAt(di.rise);
    const t0 = P.tithi(s0) + 1, krishna = t0 > 15;
    const lm = M.lunarMonth(di.rise);
    const purn = krishna ? (lm.idx + 1) % 12 : lm.idx;
    const vs = y + (lm.idx <= 8 || m >= 10 ? 57 : 56);
    const sunSign = Math.floor(s0.Sun / 30);
    const dayLen = di.set - di.rise, mid = di.rise + dayLen / 2;
    const part = dayLen / 8;
    const seg = (k) => `${tm(di.rise + (k - 1) * part, z)} – ${tm(di.rise + k * part, z)}`;
    const yama = [5, 4, 3, 2, 1, 7, 6][di.wd], gulika = [7, 6, 5, 4, 3, 2, 1][di.wd];
    const warn = [];
    if (f.adhika) warn.push("अधिक (पुरुषोत्तम) मास"); if (f.kharmas) warn.push("खरमास (मलमास)"); if (f.chaturmas) warn.push("चातुर्मास");
    if (f.holashtak) warn.push("होलाष्टक"); if (f.pitru) warn.push("पितृपक्ष"); if (f.guruAst) warn.push("गुरु अस्त"); if (f.shukraAst) warn.push("शुक्र अस्त");
    // ceremonies with a shubh window this day
    const good = M.CALC.map((T) => ({ T, r: M.evalDay(T, di) })).filter((x) => x.r);
    const cell = (h, v) => `<div><h4>${h}</h4><p>${v}</p></div>`;
    box.innerHTML = `
      <p class="meta">📍 ${esc(loc.name)} · ${dLabel(y, m, d, di.wd)} · समय: ${esc(z)}</p>
      <div class="pg-grid">
        ${cell("वार · Day", `<b>${VAAR[di.wd]}</b>`)}
        ${cell("तिथि · Tithi", seq(P.tithi, (v) => tithiName(v + 1)))}
        ${cell("नक्षत्र · Nakshatra", seq(P.nak, (v) => NAK[v]))}
        ${cell("योग · Yoga", seq(P.yoga, (v) => YOGA[v] + (M.BAD_YOGA.includes(v) ? " ⚠️" : "")))}
        ${cell("करण · Karana", seq(P.karana, karanaName))}
        ${cell("चन्द्र राशि · Moon sign", seq(P.moonSign, (v) => RASHI[v]))}
        ${cell("सूर्य राशि · Sun sign", `<b>${RASHI[sunSign]}</b> <small>${sunSign >= 9 || sunSign <= 2 ? "उत्तरायण" : "दक्षिणायन"} · ${RITU[Math.floor(((sunSign + 1) % 12) / 2)]} ऋतु</small>`)}
        ${cell("मास · Month", `<b>${MASA[lm.idx]}${lm.adhika ? " (अधिक)" : ""}</b> <small>अमान्त</small><br><b>${MASA[purn]}</b> <small>पूर्णिमान्त · ${krishna ? "कृष्ण" : "शुक्ल"} पक्ष</small>`)}
        ${cell("संवत · Samvat", `<b>विक्रम ${vs}</b><br><small>शक ${vs - 135}</small>`)}
        ${cell("सूर्योदय / सूर्यास्त", `<b>🌅 ${tm(di.rise, z)}</b> · <b>🌇 ${tm(di.set, z)}</b>`)}
        ${cell("अभिजित मुहूर्त", di.wd === 3 ? `<small>बुधवार को वर्ज्य</small>` : `<b>${tm(mid - dayLen / 30, z)} – ${tm(mid + dayLen / 30, z)}</b>`)}
        ${cell("राहुकाल · Rahu Kaal", `<b>${tm(di.rahu[0], z)} – ${tm(di.rahu[1], z)}</b>`)}
        ${cell("यमगण्ड · गुलिक", `<small>यम</small> ${seg(yama)}<br><small>गुलिक</small> ${seg(gulika)}`)}
      </div>
      ${warn.length ? `<p class="alert">⚠️ ${warn.join(" · ")}</p>` : ""}
      <h3 class="sec">आज के शुभ कार्य <small>Ceremonies with a shubh window this day</small></h3>
      ${good.length ? `<div class="chips">${good.map((x) => `<button type="button" class="chip ${x.r.grade}" data-t="${x.T.id}">${x.T.ic} ${esc(x.T.hi)} <small>${x.r.wins.map((w) => tm(w.start, z) + "–" + tm(w.end, z)).slice(0, 2).join(", ")}</small></button>`).join("")}</div>
        <p class="note">किसी कार्य पर टैप करें — उसके आगे के शुभ मुहूर्त नीचे खोजे जाएँगे।</p>` : `<p class="note">इस दिन मुहूर्त चिन्तामणि अनुसार किसी प्रमुख संस्कार का शुभ समय नहीं मिला।</p>`}`;
    box.querySelectorAll(".chip").forEach((b) => b.addEventListener("click", () => { $("mType").value = b.dataset.t; showWhen(); $("mFrom").value = $("pDate").value; $("muhurtForm").requestSubmit(); }));
  }

  // ---------- 2. Janma details (auto) ----------
  function janma(prefix) {
    const box = $(prefix + "Out"), dv = $(prefix + "Date").value;
    if (!dv) { box.innerHTML = `<p class="note">जन्म तिथि, समय व स्थान भरते ही नक्षत्र-राशि यहाँ अपने-आप दिखेंगे।</p>`; return null; }
    const loc = placeOf(prefix) || { name: "London", lat: 51.5074, lon: -0.1278, zone: "Europe/London" };
    const [y, m, d] = dv.split("-").map(Number);
    const tv = $(prefix + "Time").value, [h, mi] = tv ? tv.split(":").map(Number) : [12, 0];
    const jd = localJd(y, m, d, h, mi, loc.zone);
    const s = A.siderealPositionsAt(jd), nk = Math.floor(s.Moon / NK), pada = Math.floor((s.Moon % NK) / (NK / 4)), rashi = Math.floor(s.Moon / 30);
    const asc = Math.floor(A.norm(A.ascendantTropical(jd, loc.lat, loc.lon).asc - A.ayanamsaLahiri(jd)) / 30);
    // a nakshatra/rashi change within ±12 h makes the time essential
    const nkLo = Math.floor(A.siderealPositionsAt(jd - 0.5).Moon / NK), nkHi = Math.floor(A.siderealPositionsAt(jd + 0.5).Moon / NK);
    const name = $(prefix + "Name").value.trim();
    const p = { nk, rashi, pada, name };
    const cell = (hh, v) => `<div><h4>${hh}</h4><p>${v}</p></div>`;
    box.innerHTML = `
      <div class="pg-grid sm">
        ${cell("जन्म नक्षत्र", `<b>${NAK[nk]}</b> <small>पाद ${pada + 1}</small>`)}
        ${cell("जन्म राशि", `<b>${RASHI[rashi]}</b> <small>स्वामी ${GRAHA[RASHI_LORD[rashi]]}</small>`)}
        ${cell("नामाक्षर", `<b class="gu">${PADA[nk][pada]}</b> <small>(${PADA[nk].join(", ")})</small>`)}
        ${cell("लग्न", tv ? `<b>${RASHI[asc]}</b>` : `<small>समय दें</small>`)}
        ${cell("नक्षत्र स्वामी", `<b>${GRAHA[NAK_LORD[nk % 9]]}</b>`)}
        ${cell("गण · नाडी", `<b>${GANA[nk]}</b> · ${NADI[NADI_OF[nk]]} नाडी`)}
      </div>
      ${!tv && (nkLo !== nk || nkHi !== nk) ? `<p class="alert">⚠️ इस दिन नक्षत्र बदलता है — सही नक्षत्र हेतु जन्म समय अवश्य भरें।</p>` : ""}`;
    return p;
  }
  const persons = { a: null, b: null };
  function refreshJanma() { persons.a = janma("a"); persons.b = $("twoP").checked ? janma("b") : null; }
  function wireJanma(prefix) { ["Name", "Date", "Time", "Place", "Lat", "Lon", "Zone"].forEach((k) => { const el = $(prefix + k); if (el) { el.addEventListener("input", refreshJanma); el.addEventListener("change", refreshJanma); } }); }

  // ---------- 3. Muhurat search ----------
  const grpName = { s: "षोडश संस्कार", o: "अन्य शुभ कार्य" };
  $("mType").innerHTML = ["o", "s"].map((g) => `<optgroup label="${grpName[g]}">${M.TYPES.filter((t) => t.grp === g).map((t) => `<option value="${t.id}">${t.ic} ${esc(t.hi)} · ${esc(t.en)}${t.calc ? "" : " (केवल जानकारी)"}</option>`).join("")}</optgroup>`).join("");
  $("mType").value = "grihapravesh";
  function showWhen() {
    const T = M.byId[$("mType").value];
    $("mWhen").innerHTML = T && T.when ? `🕉️ <b>शास्त्रीय काल:</b> ${esc(T.when[0])} <small>· ${esc(T.when[1])}</small>` : (T && !T.calc ? `ℹ️ यह संस्कार किसी विशेष घटना (जन्म / गर्भ / मृत्यु) से जुड़ा है — इसका मुहूर्त अलग से नहीं निकाला जाता; आचार्य से परामर्श करें।` : "");
    $("roleNote").hidden = $("mType").value !== "vivah";
  }
  $("mType").addEventListener("change", showWhen);

  const balaText = (b, who) => {
    if (!b) return "";
    const bits = [`चन्द्र ${b.chandra === "ok" ? "✅" : "❌"} <small>(भाव ${b.chH})</small>`];
    if (b.taraN) bits.push(`तारा ${b.tara === "ok" ? "✅" : "❌"} <small>(${TARA[b.taraN]})</small>`);
    if (b.guru) bits.push(`गुरु ${b.guru === "ok" ? "✅" : b.guru === "bad" ? "❌" : "🙏 पूजा"}`);
    if (b.surya) bits.push(`सूर्य ${b.surya === "ok" ? "✅" : b.surya === "bad" ? "❌" : "🙏 पूजा"}`);
    return `<span class="bala">${who ? `<b>${esc(who)}:</b> ` : ""}${bits.join(" · ")}</span>`;
  };
  const balaOk = (b) => !b || (b.chandra === "ok" && b.tara !== "bad" && b.guru !== "bad" && b.surya !== "bad");

  let busy = false;
  $("muhurtForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    if (busy) return;
    const T = M.byId[$("mType").value], out = $("mOut");
    if (!T.calc) { out.innerHTML = `<div class="card">${$("mWhen").innerHTML}</div>`; return; }
    const loc = placeOf("p");
    if (!loc) { out.innerHTML = `<div class="card warn">ऊपर पंचांग में कार्य-स्थल (स्थान) चुनें।</div>`; return; }
    refreshJanma();
    M.setTradition($("mTrad").value);
    const vivah = T.id === "vivah";
    const pp = [persons.a && { p: persons.a, who: persons.a.name || (vivah ? "वर" : "जातक"), role: vivah ? "var" : null },
      persons.b && { p: persons.b, who: persons.b.name || (vivah ? "कन्या" : "दूसरा व्यक्ति"), role: vivah ? "kanya" : null }].filter(Boolean);
    const [y0, m0, d0] = ($("mFrom").value || new Date().toISOString().slice(0, 10)).split("-").map(Number);
    const span = +$("mSpan").value;
    busy = true;
    out.innerHTML = `<div class="card loading">🪔 पंचांग गणना हो रही है… <b id="prog">0%</b><div class="bar"><i id="progBar"></i></div></div>`;
    const res = [];
    for (let k = 0; k < span; k++) {
      const [y, m, d] = addDays(y0, m0, d0, k);
      const di = M.dayInfo(y, m, d, loc, 10);
      const r = di && M.evalDay(T, di);
      if (r) {
        const bal = pp.map((x) => ({ who: x.who, b: M.personBala(r, x.p, x.role) }));
        res.push({ y, m, d, r, bal, ok: bal.every((x) => balaOk(x.b)) });
      }
      if (k % 3 === 0) { const pc = Math.round((k / span) * 100); const el = $("prog"); if (el) { el.textContent = pc + "%"; $("progBar").style.width = pc + "%"; } await new Promise((rr) => setTimeout(rr, 0)); }
    }
    busy = false;
    render(T, loc, res, pp.length, span, [y0, m0, d0]);
  });

  function winHtml(T, w, z, base) {
    const lg = w.lag.filter((l) => (l.end - l.start) * 1440 >= 20).map((l) => {
      const cls = T.lg && T.lg.includes(l.sign) ? "lg-u" : T.lm && T.lm.includes(l.sign) ? "lg-m" : "";
      return `<span class="${cls}">${RASHI[l.sign]} ${tm(l.start, z)}–${tm(l.end, z)}</span>`;
    }).join(" ");
    return `<div class="win">⏰ <b>${tm(w.start, z)} – ${tmD(w.end, z, base)}</b> <small>${NAK[w.nk]} · ${tithiName(w.t)}</small>${lg ? `<div class="lg">लग्न: ${lg}</div>` : ""}</div>`;
  }

  function render(T, loc, res, nP, span, from) {
    const out = $("mOut"), z = loc.zone;
    if (!res.length) { out.innerHTML = `<div class="card"><h2>${T.ic} ${esc(T.hi)}</h2><p class="warn">इस अवधि (${span} दिन) में कोई शुद्ध मुहूर्त नहीं मिला। अवधि बढ़ाकर देखें।</p><p class="note">${$("mWhen").innerHTML}</p></div>`; return; }
    const rank = (x) => (x.r.grade === "uttam" ? 2 : 1) + (x.ok ? 2 : 0) + (x.r.goodLagna ? 0.5 : 0);
    const best = [...res].sort((a, b) => rank(b) - rank(a) || (a.y - b.y) || (a.m - b.m) || (a.d - b.d)).slice(0, 6)
      .sort((a, b) => (a.y - b.y) || (a.m - b.m) || (a.d - b.d));
    const card = (x) => `<div class="best-c ${x.r.grade}"><span class="badge">${x.r.grade === "uttam" ? "उत्तम" : "मध्यम"}</span>
      <b>${dLabel(x.y, x.m, x.d, x.r.di.wd)}</b>
      ${x.r.wins.slice(0, 2).map((w) => winHtml(T, w, z, x.r.di.rise)).join("")}
      ${x.bal.map((b) => balaText(b.b, nP > 1 ? b.who : "")).join("")}</div>`;
    out.innerHTML = `<div class="card">
      <div class="res-head"><h2>${T.ic} ${esc(T.hi)} — शुभ मुहूर्त <small>${esc(loc.name)} · ${from[2]} ${MONTH[from[1] - 1]} ${from[0]} से ${span} दिन</small></h2>
        <div class="res-act"><button class="btn sm ghost" type="button" onclick="window.print()">🖨️ Print</button><button class="btn sm wa" type="button" id="waBtn">WhatsApp</button></div></div>
      <p class="meta">कुल ${res.length} शुद्ध दिन मिले${nP ? ` · ${res.filter((x) => x.ok).length} में जातक का चन्द्र-बल व तारा-बल भी अनुकूल` : " · जातक का जन्म विवरण भरें तो चन्द्र-बल / तारा-बल भी जुड़ेगा"}</p>
      <h3 class="sec">⭐ सुझाए गए सर्वश्रेष्ठ दिन <small>Suggested best dates</small></h3>
      <div class="best">${best.map(card).join("")}</div>
      <details class="all"><summary>सभी ${res.length} शुभ दिन देखें · All dates</summary>
      <table><thead><tr><th>दिनांक</th><th>शुभ समय, नक्षत्र, तिथि, लग्न</th><th>श्रेणी</th>${nP ? "<th>व्यक्तिगत बल</th>" : ""}</tr></thead><tbody>
      ${res.map((x) => `<tr class="${x.r.grade}"><td><b>${dLabel(x.y, x.m, x.d, x.r.di.wd)}</b></td><td>${x.r.wins.map((w) => winHtml(T, w, z, x.r.di.rise)).join("")}</td><td>${x.r.grade === "uttam" ? "उत्तम" : "मध्यम"}</td>${nP ? `<td>${x.bal.map((b) => balaText(b.b, nP > 1 ? b.who : "")).join("<br>")}</td>` : ""}</tr>`).join("")}
      </tbody></table></details>
      <p class="note">उत्तम = उत्तम वार + अनुकूल मास + उत्तम लग्न। <span class="lg-u">हरा लग्न</span> = उत्तम, <span class="lg-m">पीला</span> = मध्यम। तिथि, नक्षत्र, योग, भद्रा, राहुकाल, गण्डान्त, गुरु-शुक्र अस्त, खरमास, चातुर्मास, अधिक मास व होलाष्टक की जाँच मुहूर्त चिन्तामणि अनुसार हुई है। अन्तिम निर्णय आचार्य स्वयं करें।</p>
    </div>`;
    $("waBtn").addEventListener("click", () => {
      const txt = `🕉️ ${T.hi} — शुभ मुहूर्त (${loc.name})\n\n` + best.map((x) => `📅 ${dLabel(x.y, x.m, x.d, x.r.di.wd)}\n⏰ ${x.r.wins.slice(0, 2).map((w) => tm(w.start, z) + " – " + tm(w.end, z)).join(", ")}`).join("\n\n") +
        `\n\n— Niyati Hindu Religious Work Services\nAcharya Shree Hinalbhai Bhogayata · +44 7741 922710`;
      window.open("https://wa.me/?text=" + encodeURIComponent(txt), "_blank", "noopener");
    });
    out.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  // ---------- start ----------
  function start() {
    const today = new Date().toISOString().slice(0, 10);
    $("pDate").value = today; $("mFrom").value = today;
    let saved = null; try { saved = localStorage.getItem("mh-place"); } catch (e) { /* */ }
    $("pPlace").value = saved && findCity(saved) ? saved : label(CITIES.find((c) => /London/.test(c.name)) || CITIES[0]);
    const q = new URLSearchParams(location.search).get("t");
    if (q && M.byId[q]) $("mType").value = q;
    showWhen();
    const onPlace = () => { const c = findCity($("pPlace").value); $("pCustom").hidden = !!c || !$("pPlace").value.trim(); if (c) { try { localStorage.setItem("mh-place", label(c)); } catch (e) { /* */ } } panchang(); };
    ["pDate", "pLat", "pLon", "pZone"].forEach((id) => $(id).addEventListener("change", panchang));
    $("pPlace").addEventListener("change", onPlace);
    $("pToday").addEventListener("click", () => { $("pDate").value = new Date().toISOString().slice(0, 10); panchang(); });
    $("pPrev").addEventListener("click", () => { const [y, m, d] = $("pDate").value.split("-").map(Number); const t = addDays(y, m, d, -1); $("pDate").value = t.map((v, i) => String(v).padStart(i ? 2 : 4, "0")).join("-"); panchang(); });
    $("pNext").addEventListener("click", () => { const [y, m, d] = $("pDate").value.split("-").map(Number); const t = addDays(y, m, d, 1); $("pDate").value = t.map((v, i) => String(v).padStart(i ? 2 : 4, "0")).join("-"); panchang(); });
    ["a", "b"].forEach((p) => {
      wireJanma(p);
      $(p + "Place").addEventListener("change", () => { $(p + "Custom").hidden = !!findCity($(p + "Place").value) || !$(p + "Place").value.trim(); });
    });
    $("twoP").addEventListener("change", () => { $("bBox").hidden = !$("twoP").checked; refreshJanma(); });
    refreshJanma();
    panchang();
  }
  try { if (localStorage.getItem(KEY) === HASH) unlock(); } catch (e) { /* */ }
})();
