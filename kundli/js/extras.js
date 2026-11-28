/*
 * extras.js — आज का पंचांग (यूके/लंदन मानक, या उज्जैन — सूर्योदय-कालीन उदया तिथि, समाप्ति-समय सहित; राशि व नक्षत्र अनुसार नामाक्षर), स्क्रॉल-प्रगति रेखा, बटन-लहर प्रभाव
 */
(function () {
  "use strict";
  const J = window.Jyotish, A = window.Astro;
  const tt = (hi, en) => (window.I18N && window.I18N.lang === "en" ? en : hi);
  // स्थान: यूके (लंदन) मानक; भारत (उज्जैन) विकल्प — चुनाव ब्राउज़र में याद रहता है
  const LOCS = {
    uk: { lat: 51.5074, lon: -0.1278, zone: "Europe/London", hi: "यूके (लंदन)", en: "UK (London)", flag: "🇬🇧" },
    in: { lat: 23.1765, lon: 75.7885, zone: "Asia/Kolkata", hi: "भारत (उज्जैन)", en: "India (Ujjain)", flag: "🇮🇳" },
  };
  // 📍 स्वतः स्थान: (1) पहले से अनुमति हो तो GPS, (2) अन्यथा डिवाइस के समय-क्षेत्र से निकटतम ज्ञात शहर
  let locKey = "auto";
  try { locKey = localStorage.getItem("panchang-loc") || "auto"; } catch (e) { /* */ }
  if (locKey !== "auto" && !LOCS[locKey]) locKey = "auto";
  const deviceTz = (() => { try { return Intl.DateTimeFormat().resolvedOptions().timeZone || "UTC"; } catch (e) { return "UTC"; } })();
  let geo = null;
  try { geo = JSON.parse(localStorage.getItem("panchang-geo") || "null"); } catch (e) { /* */ }
  const hav = (a, b, c, d) => { const R = Math.PI / 180, x = Math.sin((c - a) * R / 2) ** 2 + Math.cos(a * R) * Math.cos(c * R) * Math.sin((d - b) * R / 2) ** 2; return 12742 * Math.asin(Math.sqrt(x)); };
  const UK_PLACES = [["लेस्टर", "Leicester", 52.6369, -1.1398], ["बर्मिंघम", "Birmingham", 52.4862, -1.8904], ["मैनचेस्टर", "Manchester", 53.4808, -2.2426], ["लीड्स", "Leeds", 53.8008, -1.5491], ["ब्रैडफ़ोर्ड", "Bradford", 53.7960, -1.7594], ["कोवेंट्री", "Coventry", 52.4068, -1.5197], ["वूल्वरहैम्प्टन", "Wolverhampton", 52.5862, -2.1286], ["नॉटिंघम", "Nottingham", 52.9548, -1.1581], ["लिवरपूल", "Liverpool", 53.4084, -2.9916], ["शेफ़ील्ड", "Sheffield", 53.3811, -1.4701], ["प्रेस्टन", "Preston", 53.7632, -2.7031], ["ब्रिस्टल", "Bristol", 51.4545, -2.5879], ["कार्डिफ़", "Cardiff", 51.4816, -3.1791], ["ग्लासगो", "Glasgow", 55.8642, -4.2518], ["एडिनबर्ग", "Edinburgh", 55.9533, -3.1883], ["बेलफ़ास्ट", "Belfast", 54.5973, -5.9301], ["साउथैम्प्टन", "Southampton", 50.9097, -1.4044], ["ल्यूटन", "Luton", 51.8787, -0.42], ["स्लाउ", "Slough", 51.5105, -0.5950], ["रीडिंग", "Reading", 51.4543, -0.9781], ["मिल्टन कीन्स", "Milton Keynes", 52.0406, -0.7594], ["वेम्बली (लंदन)", "Wembley (London)", 51.5588, -0.2817], ["हैरो (लंदन)", "Harrow (London)", 51.5806, -0.3420], ["इलफ़र्ड (लंदन)", "Ilford (London)", 51.5590, 0.0741], ["साउथहॉल (लंदन)", "Southall (London)", 51.5110, -0.3756], ["क्रॉयडन (लंदन)", "Croydon (London)", 51.3762, -0.0982], ["पीटरबरो", "Peterborough", 52.5695, -0.2405], ["डर्बी", "Derby", 52.9225, -1.4746], ["लेस्टर-ऑडबी", "Oadby", 52.6060, -1.0830]];
  function nearestName(lat, lon) {
    let best = null, bd = 1e9;
    for (const [h, e, la, lo] of UK_PLACES) { const dd = hav(lat, lon, la, lo); if (dd < bd) { bd = dd; best = { hi: h, en: e }; } }
    for (const c of window.CITIES || []) { const dd = hav(lat, lon, c.lat, c.lon); if (dd < bd) { bd = dd; best = { hi: c.name.replace(/\s*\(.*\)/, ""), en: (c.name.match(/\(([^)]+)\)/) || [, c.name])[1] }; } }
    if (lat > 6 && lat < 37 && lon > 68 && lon < 98) for (const [n, la, lo, si] of window.IN_PLACES || []) { const dd = hav(lat, lon, la, lo); if (dd < bd) { bd = dd; const st = (window.IN_STATES || [])[si] || []; best = { hi: `${n}${st[1] ? ", " + st[1] : ""}`, en: `${n}${st[0] ? ", " + st[0] : ""}` }; } }
    const coord = `${Math.abs(lat).toFixed(2)}°${lat >= 0 ? "N" : "S"}, ${Math.abs(lon).toFixed(2)}°${lon >= 0 ? "E" : "W"}`;
    return bd < 60 && best ? { hi: `${best.hi} के पास`, en: `near ${best.en}` } : { hi: coord, en: coord };
  }
  function autoLoc() {
    if (geo && geo.lat != null) { const n = nearestName(geo.lat, geo.lon); return { lat: geo.lat, lon: geo.lon, zone: deviceTz, hi: `📍 ${n.hi}`, en: `📍 ${n.en}`, flag: "📍", precise: true }; }
    const c = (window.CITIES || []).find((x) => x.tz === deviceTz);
    if (c) { const en = (c.name.match(/\(([^)]+)\)/) || [, c.name])[1]; return { lat: c.lat, lon: c.lon, zone: deviceTz, hi: `${c.name.replace(/\s*\(.*\)/, "")} (समय-क्षेत्र से)`, en: `${en} (from time zone)`, flag: "📍" }; }
    if (deviceTz === "Asia/Kolkata") return { ...LOCS.in, flag: "📍" };
    return { ...LOCS.uk, zone: "Europe/London", flag: "📍", hi: "यूके (लंदन) — स्थान अज्ञात", en: "UK (London) — location unknown" };
  }
  const curLoc = () => (locKey === "auto" ? autoLoc() : LOCS[locKey]);
  function askGeo(silent) {
    if (!navigator.geolocation) return;
    navigator.geolocation.getCurrentPosition((p) => {
      geo = { lat: +p.coords.latitude.toFixed(4), lon: +p.coords.longitude.toFixed(4), t: Date.now() };
      try { localStorage.setItem("panchang-geo", JSON.stringify(geo)); } catch (e) { /* */ }
      if (locKey === "auto") renderStrip();
    }, () => { if (!silent) alert(tt("स्थान की अनुमति नहीं मिली — समय-क्षेत्र के अनुसार पंचांग दिखाया जा रहा है।", "Location permission was not given — showing the panchang for your time zone.")); }, { enableHighAccuracy: false, timeout: 15000, maximumAge: 6 * 3600 * 1000 });
  }
  // पहले से अनुमति हो तो चुपचाप ताज़ा स्थान लें
  try { if (navigator.permissions && locKey === "auto") navigator.permissions.query({ name: "geolocation" }).then((st) => { if (st.state === "granted") askGeo(true); }).catch(() => {}); } catch (e) { /* */ }

  // राशि अनुसार नामाक्षर (प्रचलित परम्परा)
  const RASHI_AK = [
    ["चू चे चो ला ली लू ले लो अ", "Chu Che Cho La Li Lu Le Lo A"],
    ["इ उ ए ओ वा वी वू वे वो", "I U E O Va Vi Vu Ve Vo"],
    ["का की कू घ ङ छ के को हा", "Ka Ki Ku Gha Na Chha Ke Ko Ha"],
    ["ही हू हे हो डा डी डू डे डो", "Hi Hu He Ho Da Di Du De Do"],
    ["मा मी मू मे मो टा टी टू टे", "Ma Mi Mu Me Mo Ta Ti Tu Te"],
    ["टो पा पी पू ष ण ठ पे पो", "To Pa Pi Pu Sha Na Tha Pe Po"],
    ["रा री रू रे रो ता ती तू ते", "Ra Ri Ru Re Ro Ta Ti Tu Te"],
    ["तो ना नी नू ने नो या यी यू", "To Na Ni Nu Ne No Ya Yi Yu"],
    ["ये यो भा भी भू धा फा ढा भे", "Ye Yo Bha Bhi Bhu Dha Pha Dha Bhe"],
    ["भो जा जी खी खू खे खो गा गी", "Bho Ja Ji Khi Khu Khe Kho Ga Gi"],
    ["गू गे गो सा सी सू से सो दा", "Gu Ge Go Sa Si Su Se So Da"],
    ["दी दू थ झ ञ दे दो चा ची", "Di Du Tha Jha Na De Do Cha Chi"],
  ];

  // किसी कोणीय मान (0–360) के अगली सीमा (span के गुणज) पार करने का समय (JD)
  function boundaryEnd(jd0, f, span) {
    const v0 = f(jd0), need = (Math.floor(v0 / span) + 1) * span - v0;
    const g = (jd) => ((f(jd) - v0) % 360 + 360) % 360;
    let lo = jd0, hi = jd0;
    for (let i = 0; i < 80; i++) { hi = lo + 0.05; if (g(hi) >= need && g(hi) < 300) break; lo = hi; }
    for (let k = 0; k < 40; k++) { const mid = (lo + hi) / 2; if (g(mid) >= need && g(mid) < 300) hi = mid; else lo = mid; }
    return hi;
  }
  const moonLon = (jd) => A.siderealPositionsAt(jd).Moon;
  const yogaLon = (jd) => { const s = A.siderealPositionsAt(jd); return ((s.Sun + s.Moon) % 360 + 360) % 360; };

  function todayPanchang(dayOffset = 0, locOverride = null) {
    const L = locOverride || curLoc();
    const nowMs = Date.now() + dayOffset * 86400000;
    const off = A.tzOffsetMinutes(nowMs, L.zone);
    const now = new Date(nowMs + off * 60000);
    const y = now.getUTCFullYear(), m = now.getUTCMonth() + 1, d = now.getUTCDate();
    const tz = A.tzOffsetMinutes(Date.UTC(y, m - 1, d, 12), L.zone);
    const sun = A.sunriseSunset(y, m, d, L.lat, L.lon, tz);
    const rise = sun ? sun.rise : { h: 6, m: 0 };
    const riseJd = sun ? sun.riseJd : A.dateToJd(new Date(Date.UTC(y, m - 1, d, 6) - tz * 60000));
    const r = J.analyze({ name: "", gender: "M", year: y, month: m, day: d, hour: rise.h, minute: rise.m, lat: L.lat, lon: L.lon, tzOffsetMin: tz });
    const masa = hinduMonth(riseJd, y, m);
    const hm = (t) => `${String(t.h).padStart(2, "0")}:${String(t.m).padStart(2, "0")}`;
    // समाप्ति समय (स्थानीय)
    const nowJd = dayOffset ? riseJd : A.dateToJd(new Date(nowMs));
    const fmtEnd = (jd) => {
      const ms = (jd - 2440587.5) * 86400000, o = A.tzOffsetMinutes(ms, L.zone), dt = new Date(ms + o * 60000);
      const sameDay = dt.getUTCDate() === d && dt.getUTCMonth() + 1 === m;
      const t = `${String(dt.getUTCHours()).padStart(2, "0")}:${String(dt.getUTCMinutes()).padStart(2, "0")}`;
      return sameDay ? t : tt(`${t} (${dt.getUTCDate()}/${dt.getUTCMonth() + 1})`, `${t} (${dt.getUTCDate()}/${dt.getUTCMonth() + 1})`);
    };
    const ends = {
      tithi: fmtEnd(boundaryEnd(riseJd, elong, 12)),
      nak: fmtEnd(boundaryEnd(riseJd, moonLon, 360 / 27)),
      yoga: fmtEnd(boundaryEnd(riseJd, yogaLon, 360 / 27)),
      karana: fmtEnd(boundaryEnd(riseJd, elong, 6)),
      rashi: fmtEnd(boundaryEnd(nowJd, moonLon, 30)),
    };
    // अभी (वर्तमान क्षण) का चन्द्र — नामाक्षर हेतु
    const mNow = moonLon(nowJd);
    const nkNow = J.nakshatraOf(mNow), rashiNow = Math.floor(mNow / 30);
    const nowStr = fmtEnd(nowJd);
    // राहुकाल व अभिजित मुहूर्त (दिनमान के आधार पर)
    let rahu = null, abhijit = null;
    if (sun) {
      const toMin = (t) => t.h * 60 + t.m, rs = toMin(sun.rise), st = toMin(sun.set), part = (st - rs) / 8;
      const wd = new Date(Date.UTC(y, m - 1, d)).getUTCDay();
      const k = [8, 2, 7, 5, 6, 4, 3][wd] - 1;
      const fm = (x) => `${String(Math.floor(x / 60)).padStart(2, "0")}:${String(Math.round(x % 60)).padStart(2, "0")}`.replace(/:60$/, ":59");
      rahu = `${fm(rs + k * part)} – ${fm(rs + (k + 1) * part)}`;
      const mid = (rs + st) / 2, mu = (st - rs) / 15;
      abhijit = wd === 3 ? null : `${fm(mid - mu / 2)} – ${fm(mid + mu / 2)}`;
    }
    return { r, sun, date: new Date(Date.UTC(y, m - 1, d)), hm, masa, ends, nkNow, rashiNow, nowStr, L, tz, rahu, abhijit };
  }
  // ---------- हिन्दू मास (अमान्त / पूर्णिमान्त), अधिक मास, विक्रम व शक संवत ----------
  const MASA = [["चैत्र", "Chaitra"], ["वैशाख", "Vaishakha"], ["ज्येष्ठ", "Jyeshtha"], ["आषाढ़", "Ashadha"], ["श्रावण", "Shravana"], ["भाद्रपद", "Bhadrapada"], ["आश्विन", "Ashvin"], ["कार्तिक", "Kartika"], ["मार्गशीर्ष", "Margashirsha"], ["पौष", "Pausha"], ["माघ", "Magha"], ["फाल्गुन", "Phalguna"]];
  const elong = (jd) => { const s = A.siderealPositionsAt(jd); return ((s.Moon - s.Sun) % 360 + 360) % 360; };
  const sunSign = (jd) => Math.floor(A.siderealPositionsAt(jd).Sun / 30);
  function newMoon(jd, dir) { // dir -1: पिछली अमावस्या, +1: अगली
    let a = jd, e0 = elong(jd);
    // दैनिक कदम से उस दिन तक जाएँ जहाँ elongation 360→0 पार करता है
    for (let i = 0; i < 32; i++) {
      const b = a + dir, eb = elong(b);
      const crossed = dir < 0 ? eb > e0 + 180 || (eb > e0 && e0 < 15) : eb < e0 - 180;
      if (crossed) { let lo = Math.min(a, b), hi = Math.max(a, b);
        for (let k = 0; k < 40; k++) { const mid = (lo + hi) / 2; if (elong(mid) > 180) lo = mid; else hi = mid; }
        return (lo + hi) / 2; }
      a = b; e0 = eb;
    }
    return jd;
  }
  function hinduMonth(jd, y, gm) {
    const prev = newMoon(jd, -1), next = newMoon(jd, 1);
    const s1 = sunSign(prev + 0.01), s2 = sunSign(next + 0.01);
    const idx = (s1 + 1) % 12;
    const adhika = s1 === s2;
    const krishna = elong(jd) >= 180;
    const purn = krishna ? (idx + 1) % 12 : idx; // पूर्णिमान्त: कृष्ण पक्ष में अगला मास
    const vs = y + (gm <= 4 && idx >= 9 ? 56 : 57);
    return { amanta: idx, purnimanta: purn, adhika, krishna, vs, shaka: vs - 135 };
  }
  const SIGN_IC = ["♈", "♉", "♊", "♋", "♌", "♍", "♎", "♏", "♐", "♑", "♒", "♓"];

  function renderStrip() {
    let el = document.getElementById("todayStrip");
    if (!el) {
      el = document.createElement("section");
      el.id = "todayStrip";
      el.className = "today-strip no-print";
      const slot = document.getElementById("panchangSlot");
      if (slot) slot.appendChild(el);
      else { const nav = document.querySelector("nav.services"); nav.parentNode.insertBefore(el, nav); }
    }
    let t;
    try { t = todayPanchang(); } catch (e) { el.hidden = true; return; }
    const { r, sun, date, hm, masa, ends, nkNow, rashiNow, nowStr, L } = t, p = r.panchang;
    const M = (i) => tt(MASA[i][0], MASA[i][1]);
    const adh = masa.adhika ? tt("अधिक ", "Adhika ") : "";
    const masaTxt = masa.amanta === masa.purnimanta ? adh + M(masa.amanta) : tt(`${adh}${M(masa.amanta)} (अमान्त) · ${M(masa.purnimanta)} (पूर्णिमान्त)`, `${adh}${M(masa.amanta)} (amanta) · ${M(masa.purnimanta)} (purnimanta)`);
    const ds = date.toLocaleDateString(tt("hi-IN", "en-GB"), { weekday: "long", day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });
    const till = (x) => `<small class="ts-end">${tt(`${x} तक`, `till ${x}`)}</small>`;
    const nkAk = J.NAK_AKSHAR[nkNow.idx];
    const items = [
      ["🛕", tt("हिन्दू मास", "Hindu month"), masaTxt, "wide"],
      ["📜", tt("संवत", "Samvat"), tt(`विक्रम ${masa.vs} · शक ${masa.shaka}`, `Vikram ${masa.vs} · Shaka ${masa.shaka}`)],
      ["🗓️", tt("वार", "Day"), p.vaar],
      ["🌙", tt("तिथि", "Tithi"), p.tithi + till(ends.tithi)],
      ["✨", tt("नक्षत्र", "Nakshatra"), r.moonNk.name + till(ends.nak)],
      ["🪷", tt("योग", "Yoga"), p.yoga + till(ends.yoga)],
      ["🔱", tt("करण", "Karana"), p.karana + till(ends.karana)],
      [SIGN_IC[rashiNow], tt("चन्द्र राशि", "Moon sign"), J.RASHI[rashiNow] + till(ends.rashi)],
      ["🌅", tt("सूर्योदय / सूर्यास्त", "Sunrise / Sunset"), sun ? `${hm(sun.rise)} / ${hm(sun.set)}` : "—"],
    ];
    const locBtns = `<button type="button" data-loc="auto" class="${locKey === "auto" ? "on" : ""}">📍 ${tt("मेरा स्थान", "My location")}</button>` + Object.entries(LOCS).map(([k, v]) => `<button type="button" data-loc="${k}" class="${k === locKey ? "on" : ""}">${v.flag} ${tt(v.hi, v.en)}</button>`).join("") + (locKey === "auto" && !L.precise && navigator.geolocation ? `<button type="button" class="ts-gps" data-gps="1">🎯 ${tt("सटीक स्थान (GPS)", "Exact location (GPS)")}</button>` : "");
    el.innerHTML = `<div class="ts-head"><span class="ts-diya" aria-hidden="true"><i></i></span><div><b>${tt("आज का पंचांग", "Today's Panchang")}</b><small>${ds} · ${tt(`${L.hi}, सूर्योदय-कालीन · समय: स्थानीय`, `${L.en}, at sunrise · local time`)}</small><div class="ts-loc" role="group" aria-label="Location">${locBtns}</div></div></div>
      <button type="button" class="ts-post only-acharya" data-post="1">📲 ${tt("सोशल मीडिया पोस्ट बनाएँ", "Create social media post")}</button>
      <div class="ts-items">${items.map(([i, k, v, cls], n) => `<div class="ts-it ${cls || ""}" style="--n:${n}"><span class="ts-ic">${i}</span><span class="ts-k">${k}</span><span class="ts-v">${v}</span></div>`).join("")}</div>
      <div class="ts-akshar">
        <div class="ts-ak"><span class="ts-ak-h">🔤 ${tt("राशि अनुसार नामाक्षर", "Name letters by Moon sign")} — <b>${J.RASHI[rashiNow]}</b></span><span class="ts-ak-v">${tt(RASHI_AK[rashiNow][0], RASHI_AK[rashiNow][1])}</span></div>
        <div class="ts-ak"><span class="ts-ak-h">✨ ${tt("नक्षत्र अनुसार नामाक्षर", "Name letters by Nakshatra")} — <b>${nkNow.name}</b></span><span class="ts-ak-v">${nkAk.map((a, i) => `<em class="${i === nkNow.pada - 1 ? "on" : ""}">${a}<sub>${i + 1}</sub></em>`).join("")}</span>
          <small>${tt(`अभी (${nowStr}) चन्द्र ${nkNow.name} के चरण ${nkNow.pada} में है — इस समय जन्मे बालक का नामाक्षर: <b>${nkAk[nkNow.pada - 1]}</b>`, `Right now (${nowStr}) the Moon is in ${nkNow.name} pada ${nkNow.pada} — name letter for a child born now: <b>${nkAk[nkNow.pada - 1]}</b>`)}</small></div>
      </div>`;
    for (const b of el.querySelectorAll("[data-loc]")) b.onclick = () => { locKey = b.dataset.loc; try { localStorage.setItem("panchang-loc", locKey); } catch (e) { /* */ } renderStrip(); if (locKey === "auto" && !geo) askGeo(true); };
    const g = el.querySelector("[data-gps]"); if (g) g.onclick = () => askGeo(false);
    const pb = el.querySelector("[data-post]"); if (pb) pb.onclick = () => openPostMaker();
  }

  // ---------- स्क्रॉल प्रगति ----------
  const bar = document.createElement("div");
  bar.className = "scroll-prog no-print";
  document.body.appendChild(bar);
  const onScroll = () => {
    const h = document.documentElement.scrollHeight - innerHeight;
    bar.style.transform = `scaleX(${h > 0 ? Math.min(1, scrollY / h) : 0})`;
  };
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  // ---------- बटन लहर ----------
  document.addEventListener("pointerdown", (e) => {
    const b = e.target.closest("button.primary, button.ghost, .rtabs button, .tab.svc, .tbtn");
    if (!b || (window.Anim && window.Anim.reduce)) return;
    const rc = b.getBoundingClientRect(), s = Math.max(rc.width, rc.height) * 1.4;
    const w = document.createElement("span");
    w.className = "ripple";
    w.style.cssText = `width:${s}px;height:${s}px;left:${e.clientX - rc.left - s / 2}px;top:${e.clientY - rc.top - s / 2}px`;
    b.appendChild(w);
    setTimeout(() => w.remove(), 650);
  });

  window.__hinduMonth = hinduMonth;
  // ---------- सोशल मीडिया पोस्ट (आचार्य हेतु): 1080×1350 चित्र + कैप्शन ----------
  function postHtml(t, lang) {
    const T = (hi, en) => (lang === "en" ? en : hi);
    const { r, sun, date, hm, masa, ends, nkNow, rashiNow, L, rahu, abhijit } = t, p = r.panchang;
    const M = (i) => T(MASA[i][0], MASA[i][1]);
    const ds = date.toLocaleDateString(T("hi-IN", "en-GB"), { weekday: "long", day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });
    const masaTxt = masa.amanta === masa.purnimanta ? M(masa.amanta) : T(`${M(masa.amanta)} (अमान्त) · ${M(masa.purnimanta)} (पूर्णिमान्त)`, `${M(masa.amanta)} (amanta) · ${M(masa.purnimanta)} (purnimanta)`);
    const row = (ic, k, v, e) => `<div class="pp-row"><span class="pp-ic">${ic}</span><span class="pp-k">${k}</span><span class="pp-v">${v}${e ? `<small>${T(`${e} तक`, `till ${e}`)}</small>` : ""}</span></div>`;
    return `<div class="pp-card">
      ${document.documentElement.dataset.logo === "wide"
        ? `<div class="pp-top pp-top-wide"><img src="img/logo-wide-light.webp" alt=""></div><div class="pp-sub">नियति ज्योतिष कार्यालय · NIYATI JYOTISH KARYALAYA</div>`
        : `<div class="pp-top"><img class="pp-round" src="img/logo-round.webp" alt=""><div><div class="pp-brand">नियति ज्योतिष कार्यालय</div><div class="pp-brand-en">NIYATI JYOTISH KARYALAYA</div></div></div>`}
      <div class="pp-title">🪔 ${T("आज का पंचांग", "Today's Panchang")}</div>
      <div class="pp-date">${ds}</div>
      <div class="pp-loc">📍 ${T(L.hi, L.en).replace(/^📍\s*/, "")} · ${T("सूर्योदय-कालीन, स्थानीय समय", "at sunrise, local time")}</div>
      <div class="pp-grid">
        ${row("🛕", T("मास", "Month"), masaTxt)}
        ${row("📜", T("संवत", "Samvat"), T(`विक्रम ${masa.vs} · शक ${masa.shaka}`, `Vikram ${masa.vs} · Shaka ${masa.shaka}`))}
        ${row("🌙", T("तिथि", "Tithi"), p.tithi, ends.tithi)}
        ${row("✨", T("नक्षत्र", "Nakshatra"), r.moonNk.name, ends.nak)}
        ${row("🪷", T("योग", "Yoga"), p.yoga, ends.yoga)}
        ${row("🔱", T("करण", "Karana"), p.karana, ends.karana)}
        ${row(SIGN_IC[rashiNow], T("चन्द्र राशि", "Moon sign"), J.RASHI[rashiNow], ends.rashi)}
        ${row("🌅", T("सूर्योदय / सूर्यास्त", "Sunrise / Sunset"), sun ? `${hm(sun.rise)} / ${hm(sun.set)}` : "—")}
        ${rahu ? row("⛔", T("राहुकाल", "Rahu Kaal"), rahu) : ""}
        ${abhijit ? row("☀️", T("अभिजित मुहूर्त", "Abhijit Muhurat"), abhijit) : ""}
      </div>
      <div class="pp-ak">🔤 ${T("नामाक्षर", "Name letters")} — ${J.RASHI[rashiNow]}: <b>${T(RASHI_AK[rashiNow][0], RASHI_AK[rashiNow][1])}</b></div>
      <div class="pp-foot"><div class="pp-gurus"><img src="img/acharya.webp" alt=""><img src="img/ravibhai.webp" alt=""></div>
        <div>${T("आचार्य श्री हिनलभाई भोगायता · शास्त्री रविभाई राजगुरु", "Acharya Shri Hinalbhai Bhogayata · Shastri Ravibhai Rajguru")}<br><b>www.niyatiweddings.co.uk/kundli</b></div></div>
    </div>`;
  }
  function postCaption(t, lang) {
    const T = (hi, en) => (lang === "en" ? en : hi);
    const { r, date, masa, ends, rashiNow, L, sun, hm, rahu } = t, p = r.panchang;
    const ds = date.toLocaleDateString(T("hi-IN", "en-GB"), { weekday: "long", day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });
    return T(`🪔 आज का पंचांग — ${ds}
📍 ${L.hi.replace(/^📍\s*/, "")}

🌙 तिथि: ${p.tithi} (${ends.tithi} तक)
✨ नक्षत्र: ${r.moonNk.name} (${ends.nak} तक)
🪷 योग: ${p.yoga} · 🔱 करण: ${p.karana}
♈ चन्द्र राशि: ${J.RASHI[rashiNow]}
🌅 सूर्योदय ${sun ? hm(sun.rise) : "—"} · 🌇 सूर्यास्त ${sun ? hm(sun.set) : "—"}${rahu ? `
⛔ राहुकाल: ${rahu}` : ""}
📜 विक्रम संवत ${masa.vs}

कुंडली, गुण मिलान, मुहूर्त एवं वास्तु परामर्श हेतु संपर्क करें 🙏
नियति ज्योतिष कार्यालय — आचार्य श्री हिनलभाई भोगायता · शास्त्री रविभाई राजगुरु
🌐 www.niyatiweddings.co.uk/kundli

#पंचांग #आजकापंचांग #ज्योतिष #वैदिकज्योतिष #कुंडली #मुहूर्त #panchang #jyotish #vedicastrology #hindu #UKHindu #NiyatiJyotish`,
`🪔 Today's Panchang — ${ds}
📍 ${L.en.replace(/^📍\s*/, "")}

🌙 Tithi: ${p.tithi} (till ${ends.tithi})
✨ Nakshatra: ${r.moonNk.name} (till ${ends.nak})
🪷 Yoga: ${p.yoga} · 🔱 Karana: ${p.karana}
♈ Moon sign: ${J.RASHI[rashiNow]}
🌅 Sunrise ${sun ? hm(sun.rise) : "—"} · 🌇 Sunset ${sun ? hm(sun.set) : "—"}${rahu ? `
⛔ Rahu Kaal: ${rahu}` : ""}
📜 Vikram Samvat ${masa.vs}

For Kundli, marriage matching, Muhurat and Vastu guidance, contact us 🙏
Niyati Jyotish Karyalaya — Acharya Shri Hinalbhai Bhogayata · Shastri Ravibhai Rajguru
🌐 www.niyatiweddings.co.uk/kundli

#Panchang #TodaysPanchang #Jyotish #VedicAstrology #Kundli #Muhurat #Hindu #UKHindu #NiyatiJyotish`);
  }
  function loadScript(src) { return new Promise((res, rej) => { if (document.querySelector(`script[data-src="${src}"]`)) return res(); const s2 = document.createElement("script"); s2.src = src; s2.dataset.src = src; s2.onload = res; s2.onerror = rej; document.head.appendChild(s2); }); }
  async function openPostMaker() {
    let dlg = document.getElementById("postMaker");
    if (dlg) dlg.remove();
    dlg = document.createElement("div");
    dlg.id = "postMaker"; dlg.className = "pmenu no-print";
    let day = 1, lang = window.I18N && window.I18N.lang === "en" ? "en" : "hi";
    const draw = () => {
      const t = todayPanchang(day);
      const pv = dlg.querySelector(".pp-stage");
      pv.innerHTML = postHtml(t, lang);
      requestAnimationFrame(() => { const w = dlg.querySelector(".pp-wrap").clientWidth; pv.style.transform = `scale(${w / 1080})`; });
      dlg.querySelector(".pp-cap").value = postCaption(t, lang);
      for (const b of dlg.querySelectorAll("[data-day]")) b.classList.toggle("on", +b.dataset.day === day);
      for (const b of dlg.querySelectorAll("[data-plang]")) b.classList.toggle("on", b.dataset.plang === lang);
    };
    dlg.innerHTML = `<div class="pm-box pp-box"><h3>📲 ${tt("सोशल मीडिया पोस्ट — पंचांग", "Social media post — Panchang")}</h3>
      <div class="pp-opts"><span>${tt("दिन", "Day")}:</span><button type="button" data-day="0">${tt("आज", "Today")}</button><button type="button" data-day="1">${tt("कल", "Tomorrow")}</button>
        <span>${tt("भाषा", "Language")}:</span><button type="button" data-plang="hi">हिन्दी</button><button type="button" data-plang="en">English</button>
        <span class="note">📍 ${tt("स्थान: पंचांग में चुना हुआ", "Location: as chosen in the panchang")}</span></div>
      <div class="pp-wrap"><div class="pp-stage"></div></div>
      <textarea class="pp-cap" rows="7"></textarea>
      <div class="pp-acts"><button type="button" class="primary pp-dl">⬇️ ${tt("चित्र डाउनलोड (PNG)", "Download image (PNG)")}</button><button type="button" class="ghost pp-copy">📋 ${tt("कैप्शन कॉपी करें", "Copy caption")}</button><button type="button" class="ghost pm-x">✕ ${tt("बंद करें", "Close")}</button></div>
      <p class="note pp-msg">${tt("चित्र 1080×1350 (Instagram/Facebook के लिए सही आकार) में बनेगा। फिर Facebook, Instagram या WhatsApp Status पर चित्र डालें और कैप्शन चिपका दें।", "The image is 1080×1350 (right size for Instagram/Facebook). Post it on Facebook, Instagram or WhatsApp Status and paste the caption.")}</p></div>`;
    document.body.appendChild(dlg);
    dlg.querySelector(".pm-x").onclick = () => dlg.remove();
    dlg.addEventListener("click", (e) => { if (e.target === dlg) dlg.remove(); });
    for (const b of dlg.querySelectorAll("[data-day]")) b.onclick = () => { day = +b.dataset.day; draw(); };
    for (const b of dlg.querySelectorAll("[data-plang]")) b.onclick = () => { lang = b.dataset.plang; draw(); };
    dlg.querySelector(".pp-copy").onclick = async () => { const c = dlg.querySelector(".pp-cap"); try { await navigator.clipboard.writeText(c.value); } catch (e) { c.select(); document.execCommand("copy"); } dlg.querySelector(".pp-copy").textContent = tt("✅ कॉपी हो गया", "✅ Copied"); };
    dlg.querySelector(".pp-dl").onclick = async () => {
      const msg = dlg.querySelector(".pp-msg");
      try {
        msg.textContent = tt("⏳ चित्र बन रहा है…", "⏳ Creating the image…");
        await loadScript("js/vendor/html2canvas.min.js");
        if (document.fonts && document.fonts.ready) await document.fonts.ready;
        const card = dlg.querySelector(".pp-card");
        const host = document.createElement("div"); host.className = "pp-render"; host.appendChild(card.cloneNode(true)); document.body.appendChild(host);
        const cv = await window.html2canvas(host.firstChild, { scale: 1, width: 1080, height: 1350, backgroundColor: null, useCORS: true, logging: false });
        host.remove();
        const a = document.createElement("a");
        const t = todayPanchang(day);
        a.download = `Panchang-${t.date.toISOString().slice(0, 10)}-${lang}.png`;
        a.href = cv.toDataURL("image/png");
        document.body.appendChild(a); a.click(); a.remove();
        msg.textContent = tt("✅ चित्र डाउनलोड हो गया। iPhone पर: फ़ाइलें → Downloads, या चित्र पर देर तक दबाकर “Photos में सहेजें”।", "✅ Image downloaded. On iPhone: Files → Downloads.");
      } catch (e) { console.error(e); msg.textContent = tt("⚠️ चित्र नहीं बन सका — पृष्ठ ताज़ा करके फिर प्रयास करें।", "⚠️ Could not create the image — refresh and try again."); }
    };
    draw();
  }
  window.openPostMaker = openPostMaker;

  renderStrip();
  if (window.I18N) window.I18N.onChange(renderStrip);
})();
