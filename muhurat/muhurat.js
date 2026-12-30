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
    const nz = (s) => s.toLowerCase().replace(/न्|[ंँ़्]/g, "");
    const w = nz(v);
    return CITIES.find((c) => label(c).toLowerCase() === v) || CITIES.find((c) => c.name.toLowerCase().includes(v) || label(c).toLowerCase().startsWith(v)) ||
      CITIES.find((c) => nz(c.name).includes(w)) || null;
  }
  // a place field: text input (with datalist) + optional custom lat/lon/zone
  // coordinates already filled (picked from the search list, or typed manually) win over the name
  function placeOf(prefix) {
    const lat = parseFloat($(prefix + "Lat").value), lon = parseFloat($(prefix + "Lon").value);
    if (isFinite(lat) && isFinite(lon)) return { name: $(prefix + "Place").value || `${lat}, ${lon}`, lat, lon, zone: $(prefix + "Zone").value.trim() || "Europe/London" };
    const c = findCity($(prefix + "Place").value);
    if (c) return { name: c.name, lat: c.lat, lon: c.lon, zone: c.tz };
    return null;
  }

  // ---------- worldwide city search (built-in list + Open-Meteo / GeoNames, every town of the world) ----------
  const geoCache = {};
  async function geoSearch(q) {
    const key = q.toLowerCase();
    if (geoCache[key]) return geoCache[key];
    const hi = /[\u0900-\u097F]/.test(q);
    const get = async (lang) => {
      const r = await fetch(`https://geocoding-api.open-meteo.com/v1/search?name=${encodeURIComponent(q)}&count=10&language=${lang}&format=json`);
      if (!r.ok) return [];
      const j = await r.json();
      return (j.results || []).filter((x) => x.timezone).map((x) => ({ name: x.name, region: [x.admin1, x.country].filter(Boolean).join(", "), lat: x.latitude, lon: x.longitude, tz: x.timezone }));
    };
    let out = [];
    try { out = await get(hi ? "hi" : "en"); if (!out.length && hi) out = await get("en"); } catch (e) { out = null; }
    if (out) geoCache[key] = out;
    return out;
  }
  const fmtCo = (lat, lon) => `${Math.abs(lat).toFixed(2)}°${lat >= 0 ? "N" : "S"}, ${Math.abs(lon).toFixed(2)}°${lon >= 0 ? "E" : "W"}`;
  function setPlace(prefix, c, fire) {
    const inp = $(prefix + "Place");
    inp.value = c.region ? `${c.name}, ${c.region}` : c.name;
    inp.dataset.picked = inp.value;
    $(prefix + "Lat").value = (+c.lat).toFixed(4); $(prefix + "Lon").value = (+c.lon).toFixed(4); $(prefix + "Zone").value = c.tz;
    showCo(prefix);
    if (fire) inp.dispatchEvent(new Event("change", { bubbles: true }));
  }
  function showCo(prefix) {
    const el = $(prefix + "Co"); if (!el) return;
    const p = placeOf(prefix);
    el.innerHTML = p ? `📍 ${fmtCo(p.lat, p.lon)} · ${esc(p.zone)} <button type="button" class="co-edit" data-p="${prefix}">बदलें</button>` : ($(prefix + "Place").value.trim() ? `<span class="warn-t">सूची से शहर चुनें</span> <button type="button" class="co-edit" data-p="${prefix}">निर्देशांक स्वयं भरें</button>` : "");
    const b = el.querySelector(".co-edit"); if (b) b.onclick = () => { $(prefix + "Custom").hidden = !$(prefix + "Custom").hidden; };
  }
  // turn a plain input into a search box with a suggestion list
  function placeBox(prefix, onPick) {
    const inp = $(prefix + "Place"); if (!inp || inp.dataset.pb) return;
    inp.dataset.pb = 1; inp.removeAttribute("list"); inp.setAttribute("autocomplete", "off");
    const wrap = document.createElement("div"); wrap.className = "pbox"; inp.parentNode.insertBefore(wrap, inp); wrap.appendChild(inp);
    const list = document.createElement("div"); list.className = "plist"; list.hidden = true; wrap.appendChild(list);
    const co = document.createElement("p"); co.className = "co"; co.id = prefix + "Co"; wrap.parentNode.insertBefore(co, wrap.nextSibling);
    let timer = 0, seq = 0, items = [], act = -1;
    const draw = (msg) => {
      list.innerHTML = items.map((c, i) => `<button type="button" class="pi${i === act ? " on" : ""}" data-i="${i}"><b>${esc(c.name)}</b> <small>${esc(c.region || "")}</small></button>`).join("") + (msg ? `<p class="pmsg">${msg}</p>` : "");
      list.hidden = !items.length && !msg;
      list.querySelectorAll(".pi").forEach((b) => b.addEventListener("mousedown", (e) => { e.preventDefault(); pick(+b.dataset.i); }));
    };
    const pick = (i) => { const c = items[i]; if (!c) return; setPlace(prefix, c, false); list.hidden = true; if (onPick) onPick(); };
    inp.addEventListener("input", () => {
      if (inp.value !== inp.dataset.picked) { $(prefix + "Lat").value = ""; $(prefix + "Lon").value = ""; $(prefix + "Zone").value = ""; }
      showCo(prefix);
      const q = inp.value.trim(); clearTimeout(timer); act = -1;
      if (q.length < 2) { items = []; draw(); return; }
      const nz = (s) => s.toLowerCase().replace(/न्|[ंँ़्]/g, "");
      const loc = CITIES.filter((c) => c.name.toLowerCase().includes(q.toLowerCase()) || nz(c.name).includes(nz(q))).slice(0, 6);
      items = loc; draw("🔎 विश्व भर में खोज रहे हैं…");
      const my = ++seq;
      timer = setTimeout(async () => {
        const web = await geoSearch(q);
        if (my !== seq) return;
        const seen = new Set(loc.map((c) => c.lat.toFixed(1) + "," + c.lon.toFixed(1)));
        items = [...loc, ...(web || []).filter((c) => !seen.has(c.lat.toFixed(1) + "," + c.lon.toFixed(1)))].slice(0, 12);
        draw(web === null ? "⚠️ ऑनलाइन खोज नहीं चली — इंटरनेट जाँचें, या निर्देशांक स्वयं भरें" : items.length ? "" : "कोई शहर नहीं मिला — दूसरी वर्तनी (English) में लिखें");
      }, 350);
    });
    inp.addEventListener("keydown", (e) => {
      if (list.hidden || !items.length) return;
      if (e.key === "ArrowDown" || e.key === "ArrowUp") { e.preventDefault(); act = (act + (e.key === "ArrowDown" ? 1 : -1) + items.length) % items.length; draw(); }
      else if (e.key === "Enter") { e.preventDefault(); pick(act < 0 ? 0 : act); }
      else if (e.key === "Escape") list.hidden = true;
    });
    inp.addEventListener("blur", () => setTimeout(() => {
      list.hidden = true;
      if (!$(prefix + "Lat").value && inp.value.trim() && items.length) pick(0); // typed but not picked: take the first match
      showCo(prefix);
    }, 150));
    ["Lat", "Lon", "Zone"].forEach((k) => $(prefix + k).addEventListener("change", () => showCo(prefix)));
    showCo(prefix);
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

  // "अभी" — the choghadiya and named muhurta running now (only when the panchang date is today)
  function nowPanel(di, z) {
    const now = Date.now() / 86400000 + 2440587.5;
    if (now < di.rise || now >= di.rise2) return "";
    const c = chogSegs(di).find((x) => now >= x.s && now < x.e), mu = muhurtaAt(di, now);
    const rk = now >= di.rahu[0] && now < di.rahu[1];
    return `<div class="nowp"><span class="nl">🕰️ अभी ${tm(now, z)}</span>
      <span>चौघड़िया: <b class="${CH_GOOD.includes(c.k) ? "cg" : c.k === "chal" ? "cm" : "cb"}">${CH_HI[c.k]}</b> <small>${tm(c.s, z)}–${tm(c.e, z)}</small></span>
      <span>मुहूर्त: <b>${mu.n}</b> <small>${tm(mu.s, z)}–${tm(mu.e, z)}</small></span>
      ${rk ? `<span class="cb">⚠️ राहुकाल चल रहा है</span>` : ""}</div>`;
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
      ${nowPanel(di, z)}
      <h3 class="sec">चौघड़िया <small>Choghadiya · दिन व रात</small></h3>
      <div class="chog">${chogSegs(di).map((c, i) => `${i === 0 ? '<div class="chc"><h4>☀️ दिन</h4>' : i === 8 ? '</div><div class="chc"><h4>🌙 रात्रि</h4>' : ""}<p class="${CH_GOOD.includes(c.k) ? "cg" : c.k === "chal" ? "cm" : "cb"}"><b>${CH_HI[c.k]}</b> <span>${tm(c.s, z)} – ${tmD(c.e, z, di.rise)}</span></p>${i === 15 ? "</div>" : ""}`).join("")}</div>
      <h3 class="sec">आज के शुभ कार्य <small>Ceremonies with a shubh window this day</small></h3>
      ${good.length ? `<div class="chips">${good.map((x) => `<button type="button" class="chip ${x.r.grade}" data-t="${x.T.id}">${x.T.ic} ${esc(x.T.hi)} <small>${x.r.wins.map((w) => tm(w.start, z) + "–" + tm(w.end, z)).slice(0, 2).join(", ")}</small></button>`).join("")}</div>
        <p class="note">किसी कार्य पर टैप करें — उसका मुहूर्त निकालने का फ़ॉर्म खुल जाएगा।</p>` : `<p class="note">इस दिन मुहूर्त चिन्तामणि अनुसार किसी प्रमुख संस्कार का शुभ समय नहीं मिला।</p>`}`;
    box.querySelectorAll(".chip").forEach((b) => b.addEventListener("click", () => { showTab("tabMuhurat"); choose(b.dataset.t); }));
    /*npdf-p*/(function () {
      const bar = document.createElement("div"); bar.className = "pdfrow"; bar.innerHTML = `<button class="btn sm pdfb" type="button">📄 PDF</button><span class="pmsg"></span>`; box.prepend(bar); if (window.NPDF && NPDF.dual) NPDF.dual(bar.querySelector("button"));
      const b = bar.querySelector("button"), pm = bar.querySelector(".pmsg");
      b.addEventListener("click", async () => {
        if (b.disabled || !window.NPDF) return; b.disabled = true;
        const H = NPDF.h, ch = chogSegs(di);
        const rows = [["वार · Day", `<b>${VAAR[di.wd]}</b>`], ["तिथि · Tithi", seq(P.tithi, (v) => tithiName(v + 1))], ["नक्षत्र · Nakshatra", seq(P.nak, (v) => NAK[v])], ["योग · Yoga", seq(P.yoga, (v) => YOGA[v])], ["करण · Karana", seq(P.karana, karanaName)],
          ["चन्द्र राशि", seq(P.moonSign, (v) => RASHI[v])], ["सूर्य राशि", `<b>${RASHI[sunSign]}</b>`], ["मास", `<b>${MASA[lm.idx]}${lm.adhika ? " (अधिक)" : ""}</b> <small>अमान्त</small> · <b>${MASA[purn]}</b> <small>पूर्णिमान्त · ${krishna ? "कृष्ण" : "शुक्ल"} पक्ष</small>`],
          ["संवत", `<b>विक्रम ${vs}</b> · <small>शक ${vs - 135}</small>`], ["सूर्योदय / सूर्यास्त", `<b>🌅 ${tm(di.rise, z)}</b> · <b>🌇 ${tm(di.set, z)}</b>`],
          ["अभिजित मुहूर्त", di.wd === 3 ? "बुधवार को वर्ज्य" : `<b>${tm(mid - dayLen / 30, z)} – ${tm(mid + dayLen / 30, z)}</b>`], ["राहुकाल", `<b>${tm(di.rahu[0], z)} – ${tm(di.rahu[1], z)}</b>`], ["यमगण्ड · गुलिक", `यम ${seg(yama)} · गुलिक ${seg(gulika)}`]];
        const blocks = [H.meta([["स्थान", loc.name], ["दिनांक", dLabel(y, m, d, di.wd)], ["समय-क्षेत्र", z]]), H.h2("पंचांग", "#7a1520"), H.table(["विषय", "विवरण"], rows)];
        if (warn.length) blocks.push(H.note("⚠️ " + warn.join(" · ")));
        blocks.push(H.h2("चौघड़िया · दिन व रात्रि", "#b8862b"));
        const fl = (c) => CH_GOOD.includes(c.k) ? "✅" : c.k === "chal" ? "➖" : "❌";
        const cc = (c) => c ? [`${fl(c)} <b>${CH_HI[c.k]}</b>`, `${tm(c.s, z)} – ${tmD(c.e, z, di.rise)}`] : ["", ""];
        const dy = ch.filter((c) => !c.night), nt = ch.filter((c) => c.night);
        blocks.push(H.table(["☀️ दिन", "समय", "🌙 रात्रि", "समय"], Array.from({ length: Math.max(dy.length, nt.length) }, (_, i) => cc(dy[i]).concat(cc(nt[i])))));
        blocks.push(H.note("✅ शुभ (अमृत · शुभ · लाभ) · ➖ चल — मध्यम · ❌ अशुभ (उद्वेग · रोग · काल)"));
        if (good.length) { blocks.push(H.h2("आज के शुभ कार्य", "#1f7a45")); blocks.push(H.table(["कार्य", "शुभ समय", "श्रेणी"], good.map((x) => [`${x.T.ic} <b>${H.esc(x.T.hi)}</b>`, x.r.wins.map((w) => tm(w.start, z) + "–" + tm(w.end, z)).join(", "), x.r.grade === "uttam" ? "उत्तम" : "मध्यम"]))); }
        blocks.push(H.note("गणना निरयण (लाहिड़ी अयनांश), स्थान के सूर्योदय से · मुहूर्त चिन्तामणि अनुसार।"));
        try { await NPDF.make({ title: "दैनिक पंचांग", sub: "Panchang · " + dLabel(y, m, d, di.wd) + " · " + loc.name, blocks, filename: `Panchang-${y}${String(m).padStart(2, "0")}${String(d).padStart(2, "0")}.pdf`, msg: pm }); } catch (e) { /* */ } finally { b.disabled = false; }
      });
    })();/*/npdf-p*/
  }

  // ---------- Janma details of a person (prefix a / b) ----------
  function janma(prefix) {
    const box = $(prefix + "Out");
    if (!box) return null;
    const dv = $(prefix + "Date").value;
    if (!dv) { box.innerHTML = `<p class="note">जन्म तिथि, समय व स्थान भरते ही जन्म नक्षत्र व राशि यहाँ अपने-आप दिखेंगे।</p>`; return null; }
    const pl = placeOf(prefix), loc = pl || { name: "London", lat: 51.5074, lon: -0.1278, zone: "Europe/London" };
    const [y, m, d] = dv.split("-").map(Number);
    const tv = $(prefix + "Time").value, [h, mi] = tv ? tv.split(":").map(Number) : [12, 0];
    const jd = localJd(y, m, d, h, mi, loc.zone);
    const s = A.siderealPositionsAt(jd), nk = Math.floor(s.Moon / NK), pada = Math.floor((s.Moon % NK) / (NK / 4)), rashi = Math.floor(s.Moon / 30);
    const asc = Math.floor(A.norm(A.ascendantTropical(jd, loc.lat, loc.lon).asc - A.ayanamsaLahiri(jd)) / 30);
    const nkLo = Math.floor(A.siderealPositionsAt(jd - 0.5).Moon / NK), nkHi = Math.floor(A.siderealPositionsAt(jd + 0.5).Moon / NK);
    const cell = (hh, v) => `<div><h4>${hh}</h4><p>${v}</p></div>`;
    const miss = [];
    if (!tv) miss.push("जन्म समय"); if (!pl) miss.push("जन्म स्थान");
    box.innerHTML = `
      <div class="pg-grid sm">
        ${cell("जन्म नक्षत्र", `<b>${NAK[nk]}</b> <small>पाद ${pada + 1}</small>`)}
        ${cell("जन्म राशि", `<b>${RASHI[rashi]}</b> <small>स्वामी ${GRAHA[RASHI_LORD[rashi]]}</small>`)}
        ${cell("नामाक्षर", `<b class="gu">${PADA[nk][pada]}</b> <small>(${PADA[nk].join(", ")})</small>`)}
        ${cell("लग्न", tv && pl ? `<b>${RASHI[asc]}</b>` : `<small>समय व स्थान दें</small>`)}
        ${cell("नक्षत्र स्वामी", `<b>${GRAHA[NAK_LORD[nk % 9]]}</b>`)}
        ${cell("गण · नाडी", `<b>${GANA[nk]}</b> · ${NADI[NADI_OF[nk]]} नाडी`)}
      </div>
      ${miss.length ? `<p class="alert">⚠️ ${miss.join(" व ")} भी भरें${!tv && (nkLo !== nk || nkHi !== nk) ? " — इस दिन नक्षत्र बदलता है, सही नक्षत्र हेतु समय आवश्यक है" : ""}।</p>` : `<p class="okline">✅ जन्म विवरण पूर्ण — हर तिथि पर चन्द्र-बल व तारा-बल इसी से जाँचा जाएगा।</p>`}`;
    return { nk, rashi, pada, dob: [y, m, d], name: $(prefix + "Name").value.trim() };
  }

  // ---------- Ceremony set-up (who it is for, and the shastriya period) ----------
  // who: child = बालक/बालिका के संस्कार · preg = गर्भवती माता · couple = वर-कन्या · owner = गृहस्वामी / कर्ता
  const WHO = { pumsavan: "preg", simant: "preg", namkaran: "child", nishkraman: "child", annaprashan: "child", mundan: "child", karnavedh: "child",
    vidyarambh: "child", upanayan: "child", vivah: "couple", grihapravesh: "owner", bhoomipujan: "owner", vyapar: "owner", vahan: "owner" };
  const SRC = {
    child: "मुहूर्त चिन्तामणि — संस्कार प्रकरण; काल हेतु पारस्कर गृह्यसूत्र",
    preg: "मुहूर्त चिन्तामणि — संस्कार प्रकरण; पारस्कर गृह्यसूत्र",
    vivah: "मुहूर्त चिन्तामणि — विवाह प्रकरण; वर-कन्या का बल: दोनों की राशि से चन्द्र, वर की राशि से सूर्य, कन्या की राशि से गुरु — 4, 8, 12वें स्थान में न हो",
    grihapravesh: "मुहूर्त चिन्तामणि — वास्तु / गृहप्रवेश प्रकरण", bhoomipujan: "मुहूर्त चिन्तामणि — वास्तु प्रकरण (गृहारम्भ)",
    vyapar: "मुहूर्त चिन्तामणि — नक्षत्र प्रकरण (क्रय-विक्रय, आपण-आरम्भ)", vahan: "मुहूर्त चिन्तामणि — नक्षत्र प्रकरण (वाहन)",
  };
  const OWNER_FOR = { grihapravesh: "गृहस्वामी (जिनके नाम से गृहप्रवेश)", bhoomipujan: "भूमि-स्वामी / कर्ता", vyapar: "व्यापार के स्वामी / कर्ता", vahan: "वाहन के स्वामी" };
  const RELS = ["स्वयं", "पति / पत्नी", "पुत्र", "पुत्री", "माता / पिता", "परिवार", "अन्य"];

  // shastriya period in days from birth (child) or from conception (preg)
  function periods(T, ctx) {
    const boy = ctx.gender !== "f";
    switch (T.id) {
      case "namkaran": return { base: "birth", r: [[10, 40]], pref: [10, 11], txt: "जन्म से 11वाँ या 12वाँ दिन (सूतक-निवृत्ति के बाद); न हो सके तो आगे के शुभ दिन" };
      case "nishkraman": return { base: "birth", r: [[60, 121]], txt: "जन्म से तीसरा या चौथा मास (सूर्य व तारा-दर्शन)" };
      case "annaprashan": return { base: "birth", r: [[150, 241]], txt: "जन्म से छठा, सातवाँ या आठवाँ मास" };
      case "mundan": return { base: "birth", r: [[0, 365], [730, 1095], [1460, 1825]], txt: "पहला, तीसरा या पाँचवाँ वर्ष (विषम वर्ष; कुल-परम्परा अनुसार)" };
      case "karnavedh": return { base: "birth", r: [[180, 241], [270, 301], [330, 361], [730, 1095], [1460, 1825]], txt: "सातवाँ, आठवाँ, दसवाँ या बारहवाँ मास, अथवा तीसरा या पाँचवाँ वर्ष" };
      case "vidyarambh": return { base: "birth", r: [[1460, 1825]], txt: "पाँचवाँ वर्ष (उत्तरायण में श्रेष्ठ)" };
      case "upanayan": { const n = { b: 8, k: 11, v: 12 }[ctx.varna || "b"]; return { base: "birth", r: [[(n - 1) * 365 - 270, n * 365 - 270]], txt: `गर्भ से ${n}वाँ वर्ष (${{ b: "ब्राह्मण", k: "क्षत्रिय", v: "वैश्य" }[ctx.varna || "b"]}); माघ से आषाढ़ — उत्तरायण` }; }
      case "pumsavan": return { base: "garbh", r: [[60, 91]], txt: "गर्भ का तीसरा मास" };
      case "simant": return { base: "garbh", r: [[150, 181], [210, 241]], txt: "गर्भ का छठा या आठवाँ मास" };
      default: return null;
    }
  }
  const ord = (n) => ["", "पहला", "दूसरा", "तीसरा", "चौथा", "पाँचवाँ", "छठा"][n] || n + "वाँ";
  const jdOf = (y, m, d) => Date.UTC(y, m - 1, d) / 86400000;
  const ymd = (n) => { const t = new Date(n * 86400000); return [t.getUTCFullYear(), t.getUTCMonth() + 1, t.getUTCDate()]; };
  const iso = (a) => a.map((v, i) => String(v).padStart(i ? 2 : 4, "0")).join("-");
  const fmtD = (a) => `${a[2]} ${MONTH[a[1] - 1]} ${a[0]}`;
  const todayArr = () => { const t = new Date(); return [t.getFullYear(), t.getMonth() + 1, t.getDate()]; };

  // the list of day-ranges to search: [{from:n, to:n}] (n = days since 1970), plus a text
  function searchPlan(T) {
    const today = jdOf(...todayArr());
    if ($("ownRange").checked && $("mFrom").value && $("mTo").value) {
      const f = jdOf(...$("mFrom").value.split("-").map(Number)), to = jdOf(...$("mTo").value.split("-").map(Number));
      if (to >= f) return { ranges: [{ from: f, to: Math.min(to, f + 400) }], txt: `आपकी चुनी अवधि: ${fmtD(ymd(f))} से ${fmtD(ymd(Math.min(to, f + 400)))}`, own: true };
    }
    const who = WHO[T.id], ctx = getCtx();
    const per = periods(T, ctx);
    if (per) {
      const baseVal = per.base === "birth" ? $("aDate") && $("aDate").value : $("gDate") && $("gDate").value;
      if (!baseVal) return { ranges: [{ from: today, to: today + 180 }], txt: `⚠️ ${per.base === "birth" ? "जन्म तिथि" : "गर्भधारण तिथि"} भरें, तब शास्त्रीय काल (${per.txt}) अपने-आप निकलेगा। अभी आज से 6 मास देखे जाएँगे।`, warn: true };
      const b = jdOf(...baseVal.split("-").map(Number));
      const rs = per.r.map(([s, e]) => ({ from: Math.max(b + s, today), to: b + e })).filter((r) => r.to >= r.from);
      const pref = per.pref ? per.pref.map((k) => b + k) : [];
      const age = today - b, yrs = Math.floor(age / 365.25), mos = Math.floor((age - yrs * 365.25) / 30.44);
      const ageTxt = per.base === "birth" && age >= 0 ? `<br><small>${who === "child" ? "बालक/बालिका" : ""} की आयु: <b>${yrs ? yrs + " वर्ष " : ""}${mos} मास</b> — अभी जन्म से <b>${ord(yrs + 1)} वर्ष</b> (${ord(Math.floor(age / 30.44) + 1)} मास) चल रहा है।</small>` : "";
      if (!rs.length) return { ranges: [{ from: today, to: today + 365 }], txt: `शास्त्रीय काल (${per.txt}) बीत चुका है — परम्परा अनुसार आगे के एक वर्ष के शुभ दिन दिखाए जाएँगे।${ageTxt}`, warn: true, pref };
      const late = rs[0].from > today + 30;
      const near = late && $("nearOpt") && $("nearOpt").checked;
      const ranges = near ? [{ from: today, to: Math.min(today + 180, rs[0].from - 1), outside: true }, ...rs] : rs;
      return { ranges, pref, late, txt: `<b>शास्त्रीय काल:</b> ${per.txt}${ageTxt}<br>${rs.map((r) => `📅 ${fmtD(ymd(r.from))} — ${fmtD(ymd(r.to))}`).join("<br>")}` +
        (late ? `<br><span class="warn-t">ℹ️ अभी शास्त्रीय काल नहीं चल रहा — अगला काल ${fmtD(ymd(rs[0].from))} से आरम्भ होगा, इसलिए मुहूर्त उसी से आगे के हैं।${near ? " साथ में कुल-परम्परा हेतु अभी के निकट के दिन भी (अलग चिह्न से) दिखाए जाएँगे।" : ""}</span>` : "") };
    }
    const span = who === "couple" ? 365 : 180;
    return { ranges: [{ from: today, to: today + span }], txt: `<b>अवधि:</b> आज से ${span === 365 ? "एक वर्ष" : "छह मास"} (${fmtD(ymd(today))} — ${fmtD(ymd(today + span))}). ${T.when ? `<br><small>${esc(T.when[0])}</small>` : ""}` };
  }

  // ---------- Step 1: ceremony tiles ----------
  let CUR = null;
  const GROUPS = [["षोडश संस्कार", M.TYPES.filter((t) => t.grp === "s")], ["गृह, व्यापार व वाहन", M.TYPES.filter((t) => t.grp === "o")]];
  const tileName = (t) => (t.id === "vahan" ? "वाहन क्रय · वाहन (कार) पूजा" : t.hi);
  $("typeGrid").innerHTML = GROUPS.map(([g, list]) => `<h3 class="sec">${g}</h3><div class="tiles">${list.map((t) =>
    `<button type="button" class="tile${t.calc ? "" : " info"}" data-t="${t.id}"><span class="ti">${t.ic}</span><b>${esc(tileName(t))}</b><small>${esc(t.en)}${t.calc ? "" : " · जानकारी"}</small></button>`).join("")}</div>`).join("");
  $("typeGrid").querySelectorAll(".tile").forEach((b) => b.addEventListener("click", () => choose(b.dataset.t)));
  /*skt*/ $("typeGrid").querySelectorAll(".tile").forEach((b) => { if (["garbhadhan", "pumsavan", "simant", "jatakarma", "namkaran", "nishkraman", "annaprashan", "mundan", "karnavedh", "vidyarambh", "upanayan", "keshant", "samavartan", "antyeshti"].includes(b.dataset.t)) b.remove(); }); { const tl = $("typeGrid").querySelector(".tiles"); if (tl) tl.insertAdjacentHTML("beforeend", '<a class="tile info" href="/granthalaya/sanskar-paddhati/"><span class="ti">📜</span><b>अन्य सभी संस्कार</b><small>मुहूर्त व पूजा-विधि — संस्कार पद्धति में (श्रीनैमित्तिककर्मप्रकाश)</small></a>'); }

  function setFlow(n) { document.querySelectorAll("#flow li").forEach((li) => { const s = +li.dataset.s; li.classList.toggle("on", s <= n); }); }

  // ---------- शास्त्रीय पद्धति — यह मुहूर्त कैसे निकाला जाता है ----------
  const LG_TYPE = (s) => ["चर", "स्थिर", "द्विस्वभाव"][s % 3];
  const NOTE = {
    pumsavan: ["पुंसवन गर्भ के तीसरे मास में, गर्भ-चिह्न स्पष्ट होने पर और गर्भ के हिलने-डुलने से पहले किया जाता है।", "पुरुष-संज्ञक नक्षत्र (पुष्य, श्रवण, पुनर्वसु, हस्त आदि) विशेष शुभ माने गए हैं।", "माता का चन्द्र-बल व तारा-बल देखा जाता है।"],
    simant: ["सीमन्तोन्नयन गर्भ के छठे या आठवें मास में होता है; कई कुलों में सातवें मास में भी।", "माता का चन्द्र-बल व तारा-बल देखा जाता है।"],
    namkaran: ["जन्म के बाद 10 दिन का सूतक रहता है; 11वें या 12वें दिन नामकरण श्रेष्ठ है (ब्राह्मण 11वाँ, अन्य कुल-परम्परा अनुसार)।", "यदि उस दिन शुभ योग न हो तो आगे के शुभ नक्षत्र, तिथि व वार वाले दिन में करें।", "नाम का प्रथम अक्षर जन्म-नक्षत्र के चरण के अनुसार रखा जाता है (यह जन्म विवरण भरने पर नीचे दिखता है)।", "रिक्ता तिथि (4, 9, 14), अमावस्या व भद्रा वर्ज्य।"],
    nishkraman: ["जन्म के तीसरे या चौथे मास में शिशु को पहली बार घर से बाहर ले जाकर सूर्यनारायण व तारों के दर्शन (श्रीनैमित्तिककर्मप्रकाश)।", "शुक्ल पक्ष श्रेष्ठ; कृष्ण पक्ष में त्रयोदशी, चतुर्दशी, अमावस्या वर्ज्य। चतुर्थी, नवमी, चतुर्दशी, द्वादशी छोड़कर तिथियाँ; गुरु, शुक्र, बुध वार।", "शुभ नक्षत्र: अश्विनी, रोहिणी, मृगशिरा, पुष्य, उत्तरा फाल्गुनी, उत्तराषाढ़ा, उत्तरा भाद्रपद, हस्त, धनिष्ठा, श्रवण, रेवती, पुनर्वसु, अनुराधा।"],
    annaprashan: ["जन्म से छठे, सातवें या आठवें मास में (श्रीनैमित्तिककर्मप्रकाश — अन्नप्राशनसंस्कारविचार)।", "रिक्ता (चतुर्थी, नवमी, चतुर्दशी), क्षय तिथि, अष्टमी, द्वादशी व अमावस्या वर्ज्य; शुभ वार सोम, बुध, गुरु, शुक्र।", "शुभ नक्षत्र: अश्विनी, रोहिणी, मृगशिरा, पुनर्वसु, उत्तरा फाल्गुनी, हस्त, चित्रा, स्वाती, अनुराधा, उत्तराषाढ़ा, श्रवण, धनिष्ठा, शतभिषा, उत्तरा भाद्रपद, रेवती।", "दाँत निकलने से पहले अन्नप्राशन करना श्रेष्ठ माना गया है।"],
    mundan: ["मुण्डन (चूडाकर्म) जन्म से विषम वर्ष में — पहला, तीसरा या पाँचवाँ वर्ष। कई कुलों में सातवाँ वर्ष भी।", "उत्तरायण (सूर्य मकर से मिथुन तक) श्रेष्ठ; खरमास, चातुर्मास, अधिक मास और गुरु-शुक्र अस्त में नहीं।", "माता गर्भवती हो (पाँचवें मास के बाद) तो मुण्डन नहीं किया जाता।", "बालक का चन्द्र-बल व तारा-बल देखा जाता है।"],
    karnavedh: ["कर्णवेध जन्म के सातवें, आठवें, दसवें या बारहवें मास में, अथवा तीसरे या पाँचवें वर्ष में (श्रीनैमित्तिककर्मप्रकाश)।", "मास: कार्तिक, पौष, फाल्गुन, चैत्र। तिथि: द्वितीया, तृतीया, पंचमी, षष्ठी, सप्तमी, दशमी, द्वादशी, त्रयोदशी। वार: सोम, बुध, गुरु, शुक्र।", "शुभ नक्षत्र: उत्तरा फाल्गुनी, उत्तराषाढ़ा, उत्तरा भाद्रपद, हस्त, चित्रा, अश्विनी, धनिष्ठा, रेवती। पुत्र का पहले दायाँ, पुत्री का पहले बायाँ कान।"],
    vidyarambh: ["विद्यारम्भ (अक्षरारम्भ) पाँचवें वर्ष में, उत्तरायण में श्रेष्ठ।", "पूजा: गणेश, सरस्वती व कुलदेवता; बालक से 'ॐ' और वर्णमाला लिखवाई जाती है।", "गुरु-शुक्र अस्त वर्ज्य।"],
    upanayan: ["गर्भ से गिनकर ब्राह्मण 8वें, क्षत्रिय 11वें, वैश्य 12वें वर्ष में (गौण काल: 16, 22, 24 वर्ष तक)।", "माघ से आषाढ़ — उत्तरायण में; सूर्य मकर, कुम्भ, मेष, वृष, मिथुन राशि में।", "बटुक का गुरु-बल, सूर्य-बल व चन्द्र-बल देखा जाता है।", "खरमास, चातुर्मास, होलाष्टक, अधिक मास व गुरु-शुक्र अस्त वर्ज्य।"],
    vivah: ["पहले वर-कन्या का गुण-मिलान (अष्टकूट) व मंगल-दोष देखा जाता है; फिर विवाह-मुहूर्त।", "सूर्य मेष, वृष, मिथुन, वृश्चिक, मकर, कुम्भ में; देवशयनी से देवउठनी एकादशी (चातुर्मास), खरमास, होलाष्टक, गुरु-शुक्र अस्त वर्ज्य।", "वर का सूर्य-बल, कन्या का गुरु-बल, दोनों का चन्द्र-बल व तारा-बल।", "विवाह रात्रि में भी हो सकता है, इसलिए अगले सूर्योदय तक देखा जाता है। लग्न शुद्धि सबसे महत्वपूर्ण है — लग्न से सातवाँ भाव शुद्ध हो, आठवें में मंगल न हो।", "रिक्ता तिथि (4, 9, 14) मध्यम मानी गई हैं।"],
    grihapravesh: ["नूतन गृहप्रवेश: माघ, फाल्गुन, वैशाख, ज्येष्ठ श्रेष्ठ; कार्तिक, मार्गशीर्ष मध्यम। अन्य मासों में नहीं।", "स्थिर लग्न (वृषभ, सिंह, वृश्चिक, कुम्भ) श्रेष्ठ, द्विस्वभाव मध्यम; चर लग्न वर्ज्य।", "गृहस्वामी का चन्द्र-बल व तारा-बल; कलश, वास्तु-पूजा व गणेश-पूजन के साथ प्रवेश।", "गुरु-शुक्र अस्त, खरमास व अधिक मास वर्ज्य।"],
    bhoomipujan: ["भूमिपूजन / शिलान्यास: सूर्य मेष, वृष, कर्क, सिंह, तुला, वृश्चिक, मकर, कुम्भ में।", "स्थिर लग्न श्रेष्ठ; राहु-मुख / वास्तु-पुरुष की दिशा देखकर खनन की दिशा तय की जाती है (आचार्य द्वारा)।", "चातुर्मास, होलाष्टक, अधिक मास व गुरु-शुक्र अस्त वर्ज्य।"],
    vyapar: ["व्यापार / दुकान आरम्भ: किसी भी मास में; स्थिर लग्न में आरम्भ करने से व्यापार स्थिर रहता है।", "क्षिप्र, मृदु व चर नक्षत्र (अश्विनी, पुष्य, हस्त, चित्रा, अनुराधा, रेवती आदि) शुभ।", "कर्ता का चन्द्र-बल व तारा-बल देखा जाता है; लाभ / अमृत / शुभ चौघड़िया में उद्घाटन श्रेष्ठ।"],
    vahan: ["वाहन क्रय: किसी भी मास में; पितृपक्ष वर्ज्य।", "चर व लघु नक्षत्र शुभ; राहुकाल में वाहन न लें।", "वाहन के स्वामी का चन्द्र-बल व तारा-बल; लाभ, अमृत, शुभ या चल चौघड़िया में घर लाएँ।"],
  };
  function paddhati(T, open) {
    if (!T || !T.calc) return "";
    const tl = (a) => a.map((t) => TITHI[t - 1]).join(", ");
    const L = (a) => a.map((s) => `${RASHI[s]} <small>(${LG_TYPE(s)})</small>`).join(", ");
    const rows = [];
    const per = { pumsavan: 1, simant: 1, namkaran: 1, nishkraman: 1, annaprashan: 1, mundan: 1, karnavedh: 1, vidyarambh: 1, upanayan: 1 }[T.id];
    if (T.when) rows.push(["📅", per ? "काल (आयु / समय)" : "मास / ऋतु", T.when[0]]);
    if (T.sun) rows.push(["☀️", "सूर्य राशि", T.sun.map((s) => RASHI[s]).join(", ") + " — इन्हीं राशियों में सूर्य हो"]);
    if (T.mu) rows.push(["🌙", "चान्द्र मास", `उत्तम: ${T.mu.map((m) => MASA[m]).join(", ")}${T.mm && T.mm.length ? `; मध्यम: ${T.mm.map((m) => MASA[m]).join(", ")}` : ""}`]);
    if (T.ut) rows.push(["🧭", "अयन", "उत्तरायण श्रेष्ठ (सूर्य मकर से मिथुन तक)"]);
    rows.push(["🌗", "तिथि", `<b>शुक्ल पक्ष:</b> ${tl(T.ts)}<br><b>कृष्ण पक्ष:</b> ${tl(T.tk)}${T.tm ? `<br><small>रिक्ता (${T.tm.map((t) => TITHI[t - 1]).join(", ")}) मध्यम</small>` : ""}<br><small>अमावस्या सदा वर्ज्य</small>`]);
    rows.push(["📆", "वार", `<b>उत्तम:</b> ${T.vg.map((v) => VAAR[v]).join(", ")}${T.vm && T.vm.length ? `<br><b>मध्यम:</b> ${T.vm.map((v) => VAAR[v]).join(", ")}` : ""}`]);
    rows.push(["⭐", "नक्षत्र", T.nak.map((n) => NAK[n]).join(", ")]);
    if (T.lg && T.lg.length) rows.push(["🕉️", "लग्न", `<b>उत्तम:</b> ${L(T.lg)}${T.lm && T.lm.length ? `<br><b>मध्यम:</b> ${L(T.lm)}` : ""}<br><small>लग्न कम से कम 30 मिनट शुद्ध मिले तो श्रेष्ठ</small>`]);
    const v = [];
    if (!T.noYK) v.push("भद्रा (विष्टि करण)", "वर्ज्य योग (विष्कुम्भ, अतिगण्ड, शूल, गण्ड, व्याघात, वज्र, व्यतीपात, परिघ, वैधृति)", "गण्डान्त");
    v.push("राहुकाल");
    if (T.ast) v.push("गुरु-शुक्र अस्त");
    if (T.kh) v.push("खरमास (सूर्य धनु व मीन में)");
    if (T.ch) v.push("चातुर्मास (देवशयनी से देवउठनी एकादशी)");
    if (T.adh) v.push("अधिक मास");
    if (T.ho) v.push("होलाष्टक");
    if (T.pp) v.push("पितृपक्ष");
    rows.push(["🚫", "वर्ज्य (त्याज्य)", v.join(" · ")]);
    const who = WHO[T.id];
    rows.push(["👤", "व्यक्तिगत बल", who === "couple" ? "वर का सूर्य-बल, कन्या का गुरु-बल; दोनों का चन्द्र-बल (जन्म राशि से 1, 3, 6, 7, 10, 11वाँ चन्द्र) व तारा-बल (जन्म नक्षत्र से गिनकर 3, 5, 7वीं तारा वर्ज्य)"
      : "जिनका कार्य है उनका चन्द्र-बल (जन्म राशि से 1, 3, 6, 7, 10, 11वाँ चन्द्र शुभ) व तारा-बल (जन्म नक्षत्र से गिनकर विपत्, प्रत्यरि, वध तारा वर्ज्य)"]);
    rows.push(["⏰", "सर्वोत्तम समय", "जहाँ ऊपर की सब शर्तें मिलें, उस अवधि में शुभ लग्न + शुभ चौघड़िया (अमृत, शुभ, लाभ) का मेल — यही टूल ⭐ से दिखाता है"]);
    const steps = ["पहले शास्त्रोक्त काल (आयु / मास / सूर्य राशि) देखें।", "उस काल में तिथि, वार, नक्षत्र — तीनों शुभ हों ऐसा दिन चुनें (पंचांग-शुद्धि)।", "उस दिन वर्ज्य दोष (भद्रा, अशुभ योग, राहुकाल आदि) हटाएँ।", "जिनका कार्य है उनका चन्द्र-बल व तारा-बल मिलाएँ।", "बचे समय में शुभ लग्न और शुभ चौघड़िया देखकर मुहूर्त का निश्चित समय तय करें।"];
    return `<details class="padd"${open ? " open" : ""}><summary>📖 ${esc(tileName(T))} का मुहूर्त कैसे निकाला जाता है? <small>शास्त्रीय पद्धति · How this muhurat is worked out</small></summary>
      <ol class="padd-steps">${steps.map((s) => `<li>${s}</li>`).join("")}</ol>
      <table class="padd-t">${rows.map(([i, k, val]) => `<tr><th>${i} ${k}</th><td>${val}</td></tr>`).join("")}</table>
      ${NOTE[T.id] ? `<ul class="padd-n">${NOTE[T.id].map((s) => `<li>${s}</li>`).join("")}</ul>` : ""}
      <p class="padd-src">📚 आधार: ${SRC[T.id] || SRC[WHO[T.id]] || "मुहूर्त चिन्तामणि"}</p></details>`;
  }

  function choose(id) {
    /*sk*/ if (["garbhadhan", "pumsavan", "simant", "jatakarma", "namkaran", "nishkraman", "annaprashan", "mundan", "karnavedh", "vidyarambh", "upanayan", "keshant", "samavartan", "antyeshti"].includes(id)) return;
    const T = M.byId[id]; if (!T) return;
    CUR = T;
    /*own*/ $("ownRange").checked = !["child", "preg"].includes(WHO[T.id]); $("ownBox").hidden = !$("ownRange").checked;
    document.querySelectorAll(".tile").forEach((b) => b.classList.toggle("sel", b.dataset.t === id));
    $("mOut").innerHTML = "";
    if (!T.calc) {
      $("s2").hidden = false; $("s3").hidden = true;
      $("s2title").textContent = T.hi;
      $("chosen").innerHTML = `${T.ic} <b>${esc(T.hi)}</b>`;
      $("personsBox").innerHTML = `<p class="when">ℹ️ यह संस्कार किसी विशेष घटना (गर्भ / जन्म / गुरुकुल / मृत्यु) से जुड़ा है, इसलिए इसका अलग मुहूर्त नहीं निकाला जाता — घटना के समय ही विधि की जाती है। आचार्य से परामर्श करें।</p>`;
      $("howBox").innerHTML = "";
      setFlow(1); $("s2").scrollIntoView({ behavior: "smooth", block: "start" }); return;
    }
    buildPersons(T);
    /*optp*/ if (T.grp === "o") { const pb = $("personsBox"), dt = document.createElement("details"); dt.className = "optp"; dt.open = true; dt.innerHTML = "<summary>👤 यजमान (जिनका कार्य है) का जन्म विवरण <small>आवश्यक — नाम, जन्म तिथि, समय व स्थान से चन्द्र-बल व तारा-बल जाँचा जाता है</small></summary>"; while (pb.firstChild) dt.appendChild(pb.firstChild); pb.appendChild(dt); }
    $("howBox").innerHTML = paddhati(T, false);
    $("s2").hidden = false; $("s3").hidden = false;
    $("tradBox").hidden = T.id !== "vivah";
    setFlow(2); refresh();
    $("s2").scrollIntoView({ behavior: "smooth", block: "start" });
  }

  // ---------- Step 2: person forms ----------
  const pf = (k, title, extra = "") => `
    <fieldset class="person"><legend>${title}</legend>
      <div class="grid">
        ${extra}
        <label>नाम <small>Name</small><input id="${k}Name" placeholder="जैसे: राजेश पटेल" /></label>
        <label>जन्म तिथि <small>Date of birth</small><input type="date" id="${k}Date" /></label>
        <label>जन्म समय <small>Time of birth</small><input type="time" id="${k}Time" /></label>
        <label>जन्म स्थान <small>Place of birth</small><input id="${k}Place" list="cityList" placeholder="शहर लिखें · Type a city" autocomplete="off" /></label>
      </div>
      <div class="custom-place" id="${k}Custom" hidden>
        <label>अक्षांश Lat<input id="${k}Lat" type="number" step="0.0001" /></label>
        <label>देशान्तर Lon<input id="${k}Lon" type="number" step="0.0001" /></label>
        <label>समय-क्षेत्र Time zone<input id="${k}Zone" placeholder="Europe/London" /></label>
      </div>
      <div id="${k}Out" class="j-out"></div>
    </fieldset>`;
  function buildPersons(T) {
    const who = WHO[T.id];
    $("chosen").innerHTML = `${T.ic} <b>${esc(tileName(T))}</b>${T.when ? ` <small>· ${esc(T.when[0])}</small>` : ""}`;
    /*yf-share*/ (function () {
      const MTK = ["vivah", "grihapravesh", "bhoomipujan", "vyapar", "vahan", "pratishtha"], SKK = ["garbhadhan", "pumsavan", "simant", "jatakarma", "namkaran", "nishkraman", "annaprashan", "mundan", "karnavedh", "vidyarambh", "upanayan", "vedarambh", "keshant", "samavartan"];
      const f = MTK.includes(T.id) ? "m-" + T.id : SKK.includes(T.id) ? "s-" + T.id : "", url = "https://www.niyatiweddings.co.uk/yajman/" + (f ? "?f=" + f : "");
      let b = $("yfShare"); if (!b) { b = document.createElement("div"); b.id = "yfShare"; b.className = "yfs"; $("chosen").insertAdjacentElement("afterend", b); }
      b.innerHTML = `<span>📤 यजमान से विवरण मँगवाना है? उन्हें यह फ़ॉर्म भेजें — वे नाम, जन्म तिथि, समय व स्थान भरकर WhatsApp पर लौटा देंगे।</span><button type="button" class="yfb">📤 फ़ॉर्म भेजें</button><button type="button" class="yfc">🔗 लिंक कॉपी</button>`;
      const txt = "🙏 " + tileName(T) + " हेतु कृपया यह फ़ॉर्म भरकर भेजें — आचार्य श्री हिनलभाई भोगायता";
      b.querySelector(".yfb").onclick = () => { if (navigator.share) navigator.share({ title: tileName(T), text: txt, url }).catch(() => {}); else window.open("https://wa.me/?text=" + encodeURIComponent(txt + "\n" + url), "_blank"); };
      b.querySelector(".yfc").onclick = (e) => { (navigator.clipboard ? navigator.clipboard.writeText(url) : Promise.reject()).then(() => { e.target.textContent = "✓ कॉपी हो गया"; }).catch(() => { prompt("लिंक:", url); }); };
    })(); /*/yf-share*/
    let h = "";
    if (who === "child") {
      $("s2title").textContent = "किस बालक / बालिका का संस्कार?";
      h = pf("a", "👶 बालक / बालिका का विवरण", `<label>बालक या बालिका <small>Boy or girl</small><select id="gender"><option value="m">बालक (पुत्र)</option><option value="f">बालिका (पुत्री)</option></select></label>` +
        (T.id === "upanayan" ? `<label>वर्ण / कुल-परम्परा <small>Varna</small><select id="varna"><option value="b">ब्राह्मण — 8वाँ वर्ष</option><option value="k">क्षत्रिय — 11वाँ वर्ष</option><option value="v">वैश्य — 12वाँ वर्ष</option></select></label>` : ""));
    } else if (who === "preg") {
      $("s2title").textContent = "गर्भवती माता का विवरण";
      h = `<div class="grid"><label>गर्भधारण की अनुमानित तिथि <small>Approx. date of conception (LMP + 14 days)</small><input type="date" id="gDate" /></label></div>` + pf("a", "🤰 माता का जन्म विवरण");
    } else if (who === "couple") {
      $("s2title").textContent = "वर व कन्या का विवरण";
      h = pf("a", "🤵 वर (दूल्हा)") + pf("b", "👰 कन्या (दुल्हन)");
    } else {
      $("s2title").textContent = "किसके लिए मुहूर्त?";
      h = pf("a", "🙏 " + OWNER_FOR[T.id], `<label>किसके लिए <small>For whom</small><select id="rel">${RELS.map((r) => `<option>${r}</option>`).join("")}</select></label>`) +
        `<label class="check"><input type="checkbox" id="twoP" /> पति-पत्नी / सह-कर्ता का विवरण भी जोड़ें <small>Add spouse / co-owner</small></label><div id="bBox" hidden>${pf("b", "🙏 पति / पत्नी / सह-कर्ता")}</div>`;
    }
    $("personsBox").innerHTML = h;
    ["a", "b"].forEach((p) => {
      ["Name", "Date", "Time", "Place", "Lat", "Lon", "Zone"].forEach((k) => { const el = $(p + k); if (el) { el.addEventListener("input", refresh); el.addEventListener("change", refresh); } });
      if ($(p + "Place")) placeBox(p, refresh);
    });
    ["gender", "varna", "gDate", "rel"].forEach((id) => { const el = $(id); if (el) el.addEventListener("change", refresh); });
    if ($("twoP")) $("twoP").addEventListener("change", () => { $("bBox").hidden = !$("twoP").checked; refresh(); });
  }
  function getCtx() { return { gender: $("gender") ? $("gender").value : "m", varna: $("varna") ? $("varna").value : "b" }; }

  const persons = { a: null, b: null };
  function refresh() {
    if (!CUR || !CUR.calc) return;
    persons.a = janma("a");
    persons.b = $("bOut") && (!$("twoP") || $("twoP").checked) ? janma("b") : null;
    const plan = searchPlan(CUR);
    $("rangeInfo").innerHTML = plan.txt;
    $("nearBox").hidden = !plan.late;
    $("rangeInfo").classList.toggle("warn", !!plan.warn);
    const filled = persons.a && (WHO[CUR.id] !== "couple" || persons.b);
    setFlow(filled ? 3 : 2);
  }

  // ---------- Step 3 → results ----------
  const balaText = (b, who) => {
    if (!b) return "";
    const bits = [`चन्द्र-बल ${b.chandra === "ok" ? "✅" : "❌"} <small>(${b.chH}वाँ भाव)</small>`];
    if (b.taraN) bits.push(`तारा-बल ${b.tara === "ok" ? "✅" : "❌"} <small>(${TARA[b.taraN]})</small>`);
    if (b.guru) bits.push(`गुरु-बल ${b.guru === "ok" ? "✅" : b.guru === "bad" ? "❌" : "🙏 पूजा से"}`);
    if (b.surya) bits.push(`सूर्य-बल ${b.surya === "ok" ? "✅" : b.surya === "bad" ? "❌" : "🙏 पूजा से"}`);
    return `<span class="bala">${who ? `<b>${esc(who)}:</b> ` : ""}${bits.join(" · ")}</span>`;
  };
  const balaOk = (b) => !b || (b.chandra === "ok" && b.tara !== "bad" && b.guru !== "bad" && b.surya !== "bad");

  let busy = false;
  $("s3").addEventListener("submit", async (e) => {
    e.preventDefault();
    if (busy || !CUR) return;
    const T = CUR, out = $("mOut"), who = WHO[T.id];
    const loc = placeOf("c");
    if (!loc) { out.innerHTML = `<div class="card warn">कार्य-स्थल (शहर) चुनें।</div>`; $("cPlace").focus(); return; }
    refresh();
    if ((who === "child" || who === "preg") && !$(who === "child" ? "aDate" : "gDate").value && !$("ownRange").checked) {
      out.innerHTML = `<div class="card warn">${who === "child" ? "बालक / बालिका की जन्म तिथि" : "गर्भधारण की अनुमानित तिथि"} भरें — उसी से शास्त्रीय काल निकलेगा।</div>`; return;
    }
    /*karta-req*/ if (who === "owner" || who === "couple") {
      const need = [], chk = (k, lab) => { const mi = []; if (!$(k + "Name") || !$(k + "Name").value.trim()) mi.push("नाम"); if (!$(k + "Date") || !$(k + "Date").value) mi.push("जन्म तिथि"); if (!$(k + "Time") || !$(k + "Time").value) mi.push("जन्म समय"); if (!placeOf(k)) mi.push("जन्म स्थान (सूची से चुनें)"); if (mi.length) need.push("<b>" + lab + ":</b> " + mi.join(", ")); };
      chk("a", who === "couple" ? "वर" : "यजमान / कर्ता"); if (who === "couple") chk("b", "कन्या");
      if (need.length) { out.innerHTML = `<div class="card warn">🙏 यजमान के नाम से चन्द्र-बल व तारा-बल देखने हेतु ये विवरण भरें:<br>${need.join("<br>")}<br><small>जन्म समय पता न हो तो अनुमानित समय लिखें।</small></div>`; out.scrollIntoView({ behavior: "smooth", block: "start" }); return; }
    } /*/karta-req*/
    M.setTradition($("mTrad").value);
    const vivah = T.id === "vivah";
    const nm = (p, d) => (p && p.name) || d;
    const pp = [persons.a && { p: persons.a, who: nm(persons.a, vivah ? "वर" : who === "child" ? "बालक" : who === "preg" ? "माता" : "कर्ता"), role: vivah ? "var" : null },
      persons.b && { p: persons.b, who: nm(persons.b, vivah ? "कन्या" : "सह-कर्ता"), role: vivah ? "kanya" : null }].filter(Boolean);
    const plan = searchPlan(T);
    const days = [], outside = new Set();
    plan.ranges.forEach((r) => { for (let n = r.from; n <= r.to; n++) { if (!days.includes(n)) days.push(n); if (r.outside) outside.add(n); } });
    days.sort((a, b) => a - b);
    busy = true; setFlow(4);
    out.innerHTML = `<div class="card loading">🪔 ${days.length} दिनों का पंचांग जाँचा जा रहा है… <b id="prog">0%</b><div class="bar"><i id="progBar"></i></div></div>`;
    out.scrollIntoView({ behavior: "smooth", block: "start" });
    const res = [], DSR = []; /*ds*/
    for (let k = 0; k < days.length; k++) {
      const [y, m, d] = ymd(days[k]);
      const di = M.dayInfo(y, m, d, loc, 10);
      const r = di && M.evalDay(T, di);
      /*ds*/ const rg = di && M.evalDay(DS_T, di); if (rg) { /*ds2*/ const bg = pp.map((x) => ({ who: x.who, b: M.personBala(rg, x.p, null) })); DSR.push({ y, m, d, n: days[k], r: rg, bal: bg, ok: bg.every((x) => !x.b || (x.b.chandra === "ok" && x.b.tara !== "bad")) }); }
      if (r) {
        const bal = pp.map((x) => ({ who: x.who, b: M.personBala(r, x.p, x.role) }));
        res.push({ y, m, d, n: days[k], r, bal, ok: bal.every((x) => balaOk(x.b)), pref: (plan.pref || []).includes(days[k]), out: outside.has(days[k]) });
      }
      if (k % 3 === 0) { const pc = Math.round((k / days.length) * 100); const el = $("prog"); if (el) { el.textContent = pc + "%"; $("progBar").style.width = pc + "%"; } await new Promise((rr) => setTimeout(rr, 0)); }
    }
    busy = false;
    render(T, loc, res, pp, plan, DSR);
  });

  // ---------- Choghadiya and the 30 named muhurtas ----------
  const CH_D = ["udveg", "chal", "labh", "amrit", "kaal", "shubh", "rog"], CH_N = ["shubh", "amrit", "chal", "rog", "kaal", "labh", "udveg"];
  const CH_HI = { udveg: "उद्वेग", chal: "चल", labh: "लाभ", amrit: "अमृत", kaal: "काल", shubh: "शुभ", rog: "रोग" };
  const CH_GOOD = ["amrit", "shubh", "labh"];
  /*ds*/ // दिन शुद्धि (सामान्य शुभ कार्य): नक्षत्र — अश्विनी, रोहिणी, मृगशिरा, पुनर्वसु, पुष्य, उ.फाल्गुनी, हस्त, चित्रा, स्वाती, अनुराधा, उ.षाढ़ा, श्रवण, धनिष्ठा, शतभिषा, उ.भाद्रपद, रेवती;
  // तिथि — रिक्ता (४, ९, १४), अमावस्या, शुक्ल प्रतिपदा व कृष्ण पक्ष की उत्तरार्ध तिथियाँ वर्ज्य; वार — सोम, बुध, गुरु, शुक्र उत्तम, रवि मध्यम
  const DS_T = { id: "dinshuddhi", hi: "दिन शुद्धि", nak: [0, 3, 4, 6, 7, 11, 12, 13, 14, 16, 20, 21, 22, 23, 25, 26], ts: [2, 3, 5, 7, 10, 11, 12, 13, 15], tk: [1, 2, 3, 5, 7, 10], vg: [1, 3, 4, 5], vm: [0], lm: [] };
  function chogSegs(di) {
    const out = [], dl = (di.set - di.rise) / 8, nl = (di.rise2 - di.set) / 8;
    const d0 = [0, 3, 6, 2, 5, 1, 4][di.wd], n0 = [0, 2, 4, 6, 1, 3, 5][di.wd];
    for (let i = 0; i < 8; i++) out.push({ k: CH_D[(d0 + i) % 7], s: di.rise + i * dl, e: di.rise + (i + 1) * dl, night: false });
    for (let i = 0; i < 8; i++) out.push({ k: CH_N[(n0 + i) % 7], s: di.set + i * nl, e: di.set + (i + 1) * nl, night: true });
    return out;
  }
  const MU_D = ["रुद्र", "आहि", "मित्र", "पितृ", "वसु", "वाराह", "विश्वेदेवा", "विधि (अभिजित)", "सतमुखी", "पुरुहूत", "वाहिनी", "नक्तनकरा", "वरुण", "अर्यमा", "भग"];
  const MU_N = ["गिरीश", "अजपाद", "अहिर्बुध्न्य", "पुष्य", "अश्विनी", "यम", "अग्नि", "विधातृ", "कण्ड", "अदिति", "जीव (अमृत)", "विष्णु", "द्युमद्गद्युति", "ब्रह्म", "समुद्र"];
  function muhurtaAt(di, jd) {
    if (jd < di.set) { const L = (di.set - di.rise) / 15, i = Math.min(14, Math.floor((jd - di.rise) / L)); return { n: MU_D[i], s: di.rise + i * L, e: di.rise + (i + 1) * L }; }
    const L = (di.rise2 - di.set) / 15, i = Math.min(14, Math.floor((jd - di.set) / L)); return { n: MU_N[i], s: di.set + i * L, e: di.set + (i + 1) * L };
  }
  const LGT = ["चर", "स्थिर", "द्विस्वभाव"];
  const lagnaType = (s) => LGT[s % 3];

  // the single best slot inside the shubh windows: uttam lagna ∩ good choghadiya (fallbacks: uttam lagna, good choghadiya, first window)
  function bestSlot(T, x) {
    const ch = chogSegs(x.r.di), goodCh = T.id === "vahan" ? [...CH_GOOD, "chal"] : CH_GOOD;
    const cand = [];
    for (const w of x.r.wins) for (const l of w.lag) for (const c of ch) {
      const s = Math.max(l.start, c.s, w.start), e = Math.min(l.end, c.e, w.end);
      if (e - s < 20 / 1440) continue;
      const lu = T.lg ? T.lg.includes(l.sign) : true, lm = T.lm && T.lm.includes(l.sign), cg = goodCh.includes(c.k);
      cand.push({ s, e, sign: l.sign, ch: c.k, score: (lu ? 4 : lm ? 2 : 0) + (cg ? 3 : 0) + (c.k === "amrit" ? 0.5 : 0) + Math.min(1, (e - s) * 24) });
    }
    if (!cand.length) { const w = x.r.wins[0]; return { s: w.start, e: w.end, sign: w.lag[0] && w.lag[0].sign, ch: null }; }
    cand.sort((a, b) => b.score - a.score || (b.e - b.s) - (a.e - a.s));
    return cand[0];
  }
  const hinduDate = (x) => { const w = x.r.wins[0], f = x.r.di.flags, pu = w.t > 15 ? (f.month + 1) % 12 : f.month; return `${tithiName(w.t)} · ${NAK[w.nk]} नक्षत्र · ${MASA[f.month]}${f.adhika ? " (अधिक)" : ""} मास (अमान्त) / ${MASA[pu]} मास (पूर्णिमान्त)`; };

  function winHtml(T, w, z, base, di) {
    const lg = w.lag.filter((l) => (l.end - l.start) * 1440 >= 20).map((l) => {
      const cls = T.lg && T.lg.includes(l.sign) ? "lg-u" : T.lm && T.lm.includes(l.sign) ? "lg-m" : "";
      return `<span class="${cls}">${RASHI[l.sign]} <small>(${lagnaType(l.sign)})</small> ${tm(l.start, z)}–${tm(l.end, z)}</span>`;
    }).join(" ");
    const ch = di ? chogSegs(di).filter((c) => c.e > w.start && c.s < w.end).map((c) => `<span class="${CH_GOOD.includes(c.k) ? "lg-u" : c.k === "chal" ? "lg-m" : "ch-bad"}">${CH_HI[c.k]} ${tm(Math.max(c.s, w.start), z)}–${tm(Math.min(c.e, w.end), z)}</span>`).join(" ") : "";
    return `<div class="win">⏰ <b>${tm(w.start, z)} – ${tmD(w.end, z, base)}</b> <small>${NAK[w.nk]} · ${tithiName(w.t)}</small>${lg ? `<div class="lg">लग्न: ${lg}</div>` : ""}${ch ? `<div class="lg">चौघड़िया: ${ch}</div>` : ""}</div>`;
  }
  // a simple day timeline: sunrise → end of the search day, shubh windows in green, the best slot in gold
  function timeline(T, x, b, z) {
    const di = x.r.di, a = di.rise, end = T.night ? di.rise2 : di.set, span = end - a;
    const pc = (j) => Math.max(0, Math.min(100, ((j - a) / span) * 100)).toFixed(2);
    const segs = x.r.wins.map((w) => `<i class="tw" style="left:${pc(w.start)}%;width:${(pc(w.end) - pc(w.start)).toFixed(2)}%"></i>`).join("");
    const rk = `<i class="tr" style="left:${pc(di.rahu[0])}%;width:${(pc(di.rahu[1]) - pc(di.rahu[0])).toFixed(2)}%" title="राहुकाल"></i>`;
    return `<div class="tl"><div class="tl-bar">${rk}${segs}<i class="tb" style="left:${pc(b.s)}%;width:${Math.max(1, pc(b.e) - pc(b.s)).toFixed(2)}%"></i></div>
      <div class="tl-lab"><span>🌅 ${tm(a, z)}</span>${T.night ? `<span>🌇 ${tm(di.set, z)}</span>` : ""}<span>${T.night ? "🌅 " + tmD(end, z, a) : "🌇 " + tm(end, z)}</span></div></div>`;
  }
  // why this date is shuddha — the checks that passed
  function reasons(T, x) {
    const w = x.r.wins[0], wd = x.r.di.wd, out = [];
    out.push(`तिथि <b>${tithiName(w.t)}</b> — ग्राह्य`);
    out.push(`नक्षत्र <b>${NAK[w.nk]}</b> — ग्राह्य`);
    out.push(`वार <b>${VAAR[wd]}</b> <small>(${T.vg.includes(wd) ? "उत्तम" : "मध्यम"})</small>`);
    out.push(`योग <b>${YOGA[w.yoga]}</b> — शुभ`);
    if (T.sun) out.push(`सूर्य <b>${RASHI[x.r.di.flags.sunSign]}</b> राशि में — ग्राह्य`);
    if (T.mu) out.push(`मास <b>${MASA[x.r.di.flags.month]}</b> — ${T.mu.includes(x.r.di.flags.month) ? "उत्तम" : "मध्यम"}`);
    const clean = [];
    if (!T.noYK) clean.push("भद्रा", "वर्ज्य योग", "गण्डान्त");
    if (!T.noRahu) clean.push("राहुकाल");
    if (T.ast) clean.push("गुरु-शुक्र अस्त");
    if (T.kh) clean.push("खरमास");
    if (T.ch) clean.push("चातुर्मास");
    if (T.adh) clean.push("अधिक मास");
    if (T.ho) clean.push("होलाष्टक");
    if (T.pp) clean.push("पितृपक्ष");
    return `<ul class="why">${out.map((s) => `<li>✔ ${s}</li>`).join("")}<li>✔ ${clean.join(", ")} — रहित</li></ul>`;
  }

  function render(T, loc, res, pp, plan, DSR) {
    /*ds*/ DSR = DSR || []; const dsOk = DSR.filter((x) => x.ok), dsSet = new Set(dsOk.map((x) => x.n));
    const dsHtml = () => { const L = dsOk.slice(0, 40); if (!L.length) return `<h3 class="sec">🌙 दिन शुद्धि मुहूर्त</h3><p class="small">इस अवधि में सामान्य दिन-शुद्धि${pp.length ? " (यजमान के चन्द्र-बल व तारा-बल सहित)" : ""} वाला कोई दिन नहीं मिला।</p>`;
      const zz = loc.zone; return `<h3 class="sec">🌙 दिन शुद्धि मुहूर्त <small>सामान्य शुभ दिन — जब कार्य-विशेष का पूर्ण मुहूर्त न मिले</small></h3>
      <p class="small">शुभ तिथि (रिक्ता, अमावस्या आदि रहित), शुभ वार, शुभ नक्षत्र; भद्रा, वर्ज्य योग, गण्डान्त व राहुकाल रहित${pp.length ? "; यजमान का <b>चन्द्र-बल व तारा-बल</b> अनुकूल" : ""}।</p>
      <details class="all" open><summary>दिन शुद्धि वाले दिन (${dsOk.length})</summary><table><thead><tr><th>दिनांक</th><th>तिथि · नक्षत्र</th><th>शुभ समय</th>${pp.length ? "<th>व्यक्तिगत बल</th>" : ""}</tr></thead><tbody>${L.map((x) => { const b = bestSlot(DS_T, x); return `<tr class="${res.some((q) => q.n === x.n) ? "uttam" : "madhyam"}"><td><b>${x.d} ${MONTH[x.m - 1]} ${x.y}</b><br><small>${VAAR[x.r.di.wd]}</small></td><td><small>${hinduDate(x)}</small></td><td><b>${tm(b.s, zz)} – ${tmD(b.e, zz, x.r.di.rise)}</b>${b.ch ? `<br><small>${CH_HI[b.ch]} चौघड़िया</small>` : ""}</td>${pp.length ? `<td>${x.bal.map((q) => balaText(q.b, pp.length > 1 ? q.who : "")).join("")}</td>` : ""}</tr>`; }).join("")}</tbody></table>${dsOk.length > 40 ? `<p class="small">पहले 40 दिन दिखाए हैं।</p>` : ""}</details>`; };
    const out = $("mOut"), z = loc.zone, nP = pp.length;
    const names = pp.map((x) => x.who).join(" व ");
    const head = `<div class="res-head"><h2>${T.ic} ${esc(tileName(T))} — शुभ मुहूर्त <small>${names ? esc(names) + " · " : ""}📍 ${esc(loc.name)} · समय ${esc(z)} अनुसार</small></h2>
      <div class="res-act"><button class="btn sm ghost" type="button" onclick="window.print()">🖨️ Print</button><button class="btn sm wa" type="button" id="waBtn">WhatsApp</button></div></div>
      <p class="range small">${plan.txt}</p>`;
    if (!res.length) { out.innerHTML = `<div class="card">${head}<p class="warn">इस अवधि में शास्त्र अनुसार कोई शुद्ध मुहूर्त नहीं मिला। "अपनी अवधि स्वयं चुनें" से अवधि बढ़ाकर देखें, या आचार्य से परामर्श करें।</p>${dsHtml()}</div>`; /*pd-e*/ if (window.__PD) window.__PD.after(T, out, [], [], plan.ranges.map((r) => [iso(ymd(r.from)), iso(ymd(r.to))])); return; }
    res.forEach((x) => { x.b = bestSlot(T, x); });
    /*ds2*/ const good0 = res.filter((x) => x.ok), good2 = res.filter((x) => x.bal.every((q) => !q.b || (q.b.chandra === "ok" && q.b.tara !== "bad"))), gPuja = !good0.length && good2.length > 0;
    const good = gPuja ? good2 : good0, weak = res.filter((x) => !good.includes(x));
    const pool = good.length ? good : res;
    const rank = (x) => (x.r.grade === "uttam" ? 2 : 1) + (x.r.goodLagna ? 0.5 : 0) + (x.b.ch && CH_GOOD.includes(x.b.ch) ? 0.5 : 0) + (x.pref ? 3 : 0) - (x.out ? 4 : 0);
    const nearN = pool.filter((x) => x.out).sort((a, b) => rank(b) - rank(a) || a.n - b.n).slice(0, 3);
    const best = [...nearN, ...pool.filter((x) => !x.out).sort((a, b) => rank(b) - rank(a) || a.n - b.n).slice(0, 5)].sort((a, b) => a.n - b.n);
    const bestSet = new Set(best);
    const bestLine = (x) => `<b>${tm(x.b.s, z)} – ${tmD(x.b.e, z, x.r.di.rise)}</b> <small>${x.b.sign != null ? RASHI[x.b.sign] + " लग्न (" + lagnaType(x.b.sign) + ")" : ""}${x.b.ch ? " · " + CH_HI[x.b.ch] + " चौघड़िया" : ""}</small>`;
    const card = (x, i) => `<article class="mc ${x.r.grade}${x.out ? " out" : ""}">
      <div class="mc-date"><small>${i + 1}</small><b>${x.d}</b><span>${MONTH[x.m - 1]} ${x.y}</span><em>${VAAR[x.r.di.wd]}</em></div>
      <div class="mc-body">
        <div class="mc-top"><span class="tag ${x.out ? "t-out" : x.pref ? "t-pref" : x.r.grade}">${x.out ? "कुल-परम्परा (शास्त्रीय काल से पूर्व)" : x.pref ? "शास्त्रोक्त दिन" : x.r.grade === "uttam" ? "उत्तम मुहूर्त" : "मध्यम मुहूर्त"}</span><span class="hd">${hinduDate(x)}</span>${dsSet.has(x.n) ? `<span class="tag uttam">✅ दिन शुद्धि भी</span>` : ""}</div>${/*nt-c*/""}
        ${x.bal.length ? `<div class="mc-bala">${x.bal.map((b) => balaText(b.b, b.who)).join("")}</div>` : ""}
        <details class="mc-det"><summary>शास्त्रीय जाँच देखें</summary>${/*nt-d*/""}
          ${reasons(T, x)}
        </details>
      </div></article>`;
    const row = (x) => `<tr class="${x.r.grade}"><td><b>${x.d} ${MONTH[x.m - 1]} ${x.y}</b><br><small>${VAAR[x.r.di.wd]}</small></td><td><small>${hinduDate(x)}</small></td>${/*nt-r*/""}<td>${x.r.grade === "uttam" ? "उत्तम" : "मध्यम"}</td><td>${dsSet.has(x.n) ? "✅" : "—"}</td>${nP ? `<td>${x.bal.map((b) => balaText(b.b, nP > 1 ? b.who : "")).join("")}</td>` : ""}</tr>`;
    const table = (list) => `<table><thead><tr><th>दिनांक</th><th>तिथि · नक्षत्र</th><!--nt-h--><th>श्रेणी</th><th>दिन शुद्धि</th>${nP ? "<th>व्यक्तिगत बल</th>" : ""}</tr></thead><tbody>${list.map(row).join("")}</tbody></table>`;
    const others = pool.filter((x) => !bestSet.has(x));
    out.innerHTML = `<div class="card">${head}
      <div class="sumbox"><div><b>${res.length}</b><small>पंचांग-शुद्ध दिन</small></div>${nP ? `<div><b>${good.length}</b><small>${/*ds3*/gPuja ? "चन्द्र-बल अनुकूल (गुरु/सूर्य-पूजा सहित)" : esc(names) + " के लिए भी अनुकूल"}</small></div>` : ""}<div><b>${best.length}</b><small>सर्वश्रेष्ठ चुने गए</small></div></div>
      ${nP ? "" : `<p class="alert">ℹ️ जन्म विवरण नहीं भरा, इसलिए व्यक्तिगत चन्द्र-बल / तारा-बल नहीं जाँचा गया।</p>`}
      ${gPuja ? `<p class="alert">🙏 इस अवधि में ${pp.some((q) => q.role === "kanya") ? "कन्या का गुरु-बल / वर का सूर्य-बल" : "गुरु / सूर्य-बल"} 4, 8 या 12वें भाव में है (गुरु एक राशि में लगभग वर्ष भर रहते हैं, इसलिए हर दिन यही रहता है)। परम्परा अनुसार गुरु / सूर्य-पूजा (शान्ति) करके कार्य किया जाता है — नीचे वे दिन हैं जिनमें <b>चन्द्र-बल अनुकूल</b> है। अन्तिम निर्णय आचार्य करें।</p>` : ""}${nP && !good.length ? `<p class="alert">⚠️ इस अवधि में किसी दिन व्यक्तिगत बल पूर्ण अनुकूल नहीं — नीचे पंचांग-शुद्ध दिन दिखाए हैं; ग्रह-शान्ति / पूजा के साथ आचार्य से निर्णय लें।</p>` : ""}
      <h3 class="sec">⭐ सर्वश्रेष्ठ मुहूर्त <small>Recommended dates, in date order</small></h3>
      <div class="mcs">${best.map(card).join("")}</div> <!--nt-l-->
      ${others.length ? `<details class="all"><summary>अन्य शुभ दिन (${others.length})</summary>${table(others)}</details>` : ""}
      ${good.length && weak.length ? `<details class="all"><summary>पंचांग-शुद्ध, पर व्यक्तिगत बल प्रतिकूल (${weak.length}) — सामान्यतः न लें</summary>${table(weak)}</details>` : ""}
      ${dsHtml()}
      ${paddhati(T, false)}
      <p class="note"><b>आधार:</b> ${esc(SRC[WHO[T.id]] || SRC[T.id] || "मुहूर्त चिन्तामणि")}. गणना निरयण (लाहिड़ी अयनांश), कार्य-स्थल के सूर्योदय से। हर 10 मिनट पर तिथि, नक्षत्र, वार, योग, करण (भद्रा), राहुकाल, गण्डान्त व लग्न जाँचे गए; दिन-स्तर पर मास, खरमास, चातुर्मास, अधिक मास, होलाष्टक व गुरु-शुक्र अस्त। <span class="lg-u">हरा</span> = उत्तम, <span class="lg-m">पीला</span> = मध्यम। अन्तिम निर्णय आचार्य स्वयं करें।</p>
    </div>`;
    /*npdf-r*/(function () {
      const act = out.querySelector(".res-act"); if (!act) return;
      const b = document.createElement("button"); b.className = "btn sm pdfb"; b.type = "button"; b.textContent = "📄 PDF"; act.prepend(b); if (window.NPDF && NPDF.dual) NPDF.dual(b);
      const pm = document.createElement("p"); pm.className = "pmsg"; out.querySelector(".res-head").after(pm);
      b.addEventListener("click", async () => {
        if (b.disabled || !window.NPDF) return; b.disabled = true;
        const H = NPDF.h, strip = (s) => String(s).replace(/<[^>]+>/g, " ").replace(/\s+/g, " ").trim(), td = new Date();
        const EN = window.NPDF && NPDF.isEn && NPDF.isEn(), nmT = EN ? T.en : tileName(T), title = EN ? T.en + " Muhurat" : /मुहूर्त/.test(nmT) ? nmT : nmT + " मुहूर्त";
        const blocks = [H.meta([["कार्य", nmT], ["व्यक्ति", names], ["स्थान", loc.name], ["अवधि", strip(plan.txt)], ["गणना तिथि", td.getDate() + "-" + (td.getMonth() + 1) + "-" + td.getFullYear()]]),
          H.sum([[res.length, "पंचांग-शुद्ध दिन"]].concat(nP ? [[good.length, "व्यक्तिगत बल भी अनुकूल"]] : [], [[best.length, "सर्वश्रेष्ठ मुहूर्त"]])),
          H.h2("⭐ सर्वश्रेष्ठ मुहूर्त", "#b8862b")];
        best.forEach((x) => {
          const col = x.out ? "#6a1b9a" : x.r.grade === "uttam" ? "#1f7a45" : "#b26a00";
          blocks.push(`<div class="pi" style="--lc:${col}"><div class="dt"><div class="dn"><b>${x.d}</b><span>${MONTH[x.m - 1]} ${x.y}</span><span>${VAAR[x.r.di.wd]}</span></div><div>` +
            `<div class="nph"><b>${hinduDate(x)}</b><span class="npb">${x.out ? "कुल-परम्परा" : x.pref ? "शास्त्रोक्त दिन" : x.r.grade === "uttam" ? "उत्तम" : "मध्यम"}</span></div>` +
            
            (x.bal.length ? `<p><small>${x.bal.map((q) => strip(balaText(q.b, q.who))).join(" | ")}</small></p>` : "") + `</div></div></div>`);
        });
        const rowsOf = (list) => list.map((x) => [`<b>${x.d} ${MONTH[x.m - 1]} ${x.y}</b><br><small>${VAAR[x.r.di.wd]}</small>`, `<small>${hinduDate(x)}</small>`, x.r.grade === "uttam" ? "उत्तम" : "मध्यम"]);
        if (others.length) { blocks.push(H.h2("अन्य शुभ दिन", "#7a1520")); const r = rowsOf(others); for (let i = 0; i < r.length; i += 8) blocks.push(H.table(["दिनांक", "तिथि · नक्षत्र", "श्रेणी"], r.slice(i, i + 8))); }
        /*ds*/ if (dsOk.length) { blocks.push(H.h2("🌙 दिन शुद्धि मुहूर्त", "#1f4e79")); const dr = dsOk.slice(0, 40).map((x) => { const b = bestSlot(DS_T, x); return [`<b>${x.d} ${MONTH[x.m - 1]} ${x.y}</b><br><small>${VAAR[x.r.di.wd]}</small>`, `<small>${hinduDate(x)}</small>`, `${tm(b.s, z)} – ${tmD(b.e, z, x.r.di.rise)}`]; }); for (let i = 0; i < dr.length; i += 8) blocks.push(H.table(["दिनांक", "तिथि · नक्षत्र", "शुभ समय"], dr.slice(i, i + 8))); }
        if (window.__PD) blocks.push(...window.__PD.blocks(T.id, plan.ranges.map((r) => [iso(ymd(r.from)), iso(ymd(r.to))]), res.map((x) => iso([x.y, x.m, x.d])), H));
        blocks.push(H.note("<b>आधार:</b> " + H.esc(SRC[WHO[T.id]] || SRC[T.id] || "मुहूर्त चिन्तामणि") + "। गणना निरयण (लाहिड़ी अयनांश), कार्य-स्थल के सूर्योदय से। अन्तिम निर्णय आचार्य कुल-परम्परा देखकर करें।"));
        const fnm = (nmT + " " + (names || "")).trim().replace(/[^\wऀ-ॿ]+/g, "-").slice(0, 50), ds = td.getFullYear() + String(td.getMonth() + 1).padStart(2, "0") + String(td.getDate()).padStart(2, "0");
        try { await NPDF.make({ title, sub: (EN ? "Auspicious Muhurat Sheet" : "शुभ मुहूर्त पत्रक · Auspicious Muhurat") + (names ? " · " + names : ""), blocks, filename: `${fnm}${/मुहूर्त|muhurat/i.test(fnm) ? "" : "-Muhurat"}-${ds}.pdf`, msg: pm }); } catch (e) { /* message shown */ } finally { b.disabled = false; }
      });
    })();/*/npdf-r*/
    /*pd-h*/ if (window.__PD) window.__PD.after(T, out, res.map((x) => iso([x.y, x.m, x.d])), best.map((x) => iso([x.y, x.m, x.d])), plan.ranges.map((r) => [iso(ymd(r.from)), iso(ymd(r.to))]));
    $("waBtn").addEventListener("click", () => {
      const txt = `🕉️ ${tileName(T)} — शुभ मुहूर्त${names ? " (" + names + ")" : ""}\n📍 ${loc.name}\n\n` + best.map((x) => `📅 ${x.d} ${MONTH[x.m - 1]} ${x.y}, ${VAAR[x.r.di.wd]}\n🪔 ${hinduDate(x)}${/*nt-w*/""}`).join("\n\n") +
        `\n\n— Niyati Hindu Religious Work Services\nAcharya Shree Hinalbhai Bhogayata · +44 7741 922710`;
      window.open("https://wa.me/?text=" + encodeURIComponent(txt), "_blank", "noopener");
    });
  }

  // ---------- tabs ----------
  /*mh*/ window.__MH = { placeBox, placeOf };
  function showTab(id) {
    document.querySelectorAll(".mtabs button").forEach((b) => b.classList.toggle("on", b.dataset.tab === id));
    $("tabMuhurat").hidden = id !== "tabMuhurat"; $("tabPanchang").hidden = id !== "tabPanchang"; /*vt*/ if ($("tabVivah")) $("tabVivah").hidden = id !== "tabVivah"; /*yr*/ if ($("tabYearly")) $("tabYearly").hidden = id !== "tabYearly";
    if (id === "tabPanchang") panchang();
  }
  /*p3tab*/ if (/[?&]tab=panchang/.test(location.search)) setTimeout(() => showTab("tabPanchang"), 0); if (location.hash === "#yajman") setTimeout(() => { const y = document.getElementById("yfIn"); if (y) y.scrollIntoView({ block: "start" }); }, 400); /*/p3tab*/
  document.querySelectorAll(".mtabs button").forEach((b) => b.addEventListener("click", () => showTab(b.dataset.tab)));

  // ---------- start ----------
  function start() {
    const today = iso(todayArr());
    $("pDate").value = today; $("mFrom").value = today; $("mTo").value = iso(ymd(jdOf(...todayArr()) + 60));
    let saved = null; try { saved = JSON.parse(localStorage.getItem("mh-place2") || "null"); } catch (e) { /* */ }
    const lon0 = CITIES.find((c) => /London/.test(c.name)) || CITIES[0];
    const def = label(lon0);
    const saveP = (p) => { const x = placeOf(p); if (x) try { localStorage.setItem("mh-place2", JSON.stringify({ name: $(p + "Place").value, lat: x.lat, lon: x.lon, tz: x.zone })); } catch (e) { /* */ } };
    $("pPlace").value = def; $("cPlace").value = def;
    placeBox("p", () => { saveP("p"); panchang(); }); placeBox("c", () => saveP("c"));
    ["p", "c"].forEach((p) => setPlace(p, saved && isFinite(saved.lat) ? { name: saved.name, lat: saved.lat, lon: saved.lon, tz: saved.tz } : { name: def, lat: lon0.lat, lon: lon0.lon, tz: lon0.tz }, false));
    ["pDate", "pLat", "pLon", "pZone"].forEach((id) => $(id).addEventListener("change", panchang));
    $("pToday").addEventListener("click", () => { $("pDate").value = iso(todayArr()); panchang(); });
    const shift = (n) => () => { const [y, m, d] = $("pDate").value.split("-").map(Number); $("pDate").value = iso(addDays(y, m, d, n)); panchang(); };
    $("pPrev").addEventListener("click", shift(-1)); $("pNext").addEventListener("click", shift(1));
    $("ownRange").addEventListener("change", () => { $("ownBox").hidden = !$("ownRange").checked; refresh(); });
    $("nearOpt").addEventListener("change", refresh);
    ["mFrom", "mTo"].forEach((id) => $(id).addEventListener("change", refresh));
    /*qk*/ document.querySelectorAll("#ownQk button").forEach((b) => b.addEventListener("click", () => { const f = $("mFrom").value || iso(todayArr()); $("mFrom").value = f; const [y, m, d] = f.split("-").map(Number), dt = new Date(Date.UTC(y, m - 1 + +b.dataset.mo, d)); $("mTo").value = dt.toISOString().slice(0, 10); refresh(); }));
    const q = new URLSearchParams(location.search).get("t");
    if (q && M.byId[q]) choose(q);
  }
  try { if (localStorage.getItem(KEY) === HASH) unlock(); } catch (e) { /* */ }
})();
