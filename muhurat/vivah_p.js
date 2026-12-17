/* 💍 विवाह मुहूर्त — पंचांग आधारित (संदेश, हरिलाल प्रेस आदि में लिखी तारीखें)
   हर तारीख पर: वर व कन्या दोनों की राशि से चन्द्र 4, 8, 12वें न हो; वर की राशि से सूर्य 4, 8, 12वें न हो;
   कन्या की राशि से गुरु 4, 8, 12वें न हो। गणना: निरयण (लाहिड़ी), विवाह-स्थल के सूर्योदय से अगले सूर्योदय तक। */
(function () {
  "use strict";
  const piHtml = (x) => (x.pi || []).map((q) => `<p class="vp-pi" style="margin:4px 0;padding:5px 9px;border-radius:8px;background:#fff6dc;border:1px solid #ecd28f;font-size:13.5px">📖 <b>${q.n.replace(/ \(.*\)$/, "")} में छपा:</b> वि.सं. ${q.vs} · ${q.m} ${q.t} · ${q.nk} · <b>${q.w}</b> <small>(गुजरात समय)</small>${q.bb ? ` <span style="display:inline-block;margin-left:4px;padding:0 7px;border-radius:10px;background:#7a1520;color:#fff;font-size:11.5px">बुधवार / बारस मुहूर्त</span>` : ""}</p>`).join("");
  const M = window.Muhurta, A = window.Astro, MH = window.__MH || {};
  const box = document.getElementById("tabVivah"); if (!M || !A || !box) return;
  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const RASHI = ["मेष", "वृषभ", "मिथुन", "कर्क", "सिंह", "कन्या", "तुला", "वृश्चिक", "धनु", "मकर", "कुम्भ", "मीन"];
  const MONTH = ["जनवरी", "फ़रवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई", "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर"];
  const VAAR = ["रविवार", "सोमवार", "मंगलवार", "बुधवार", "गुरुवार", "शुक्रवार", "शनिवार"];
  const MASA = ["चैत्र", "वैशाख", "ज्येष्ठ", "आषाढ़", "श्रावण", "भाद्रपद", "आश्विन", "कार्तिक", "मार्गशीर्ष", "पौष", "माघ", "फाल्गुन"];
  const TN = ["प्रतिपदा", "द्वितीया", "तृतीया", "चतुर्थी", "पंचमी", "षष्ठी", "सप्तमी", "अष्टमी", "नवमी", "दशमी", "एकादशी", "द्वादशी", "त्रयोदशी", "चतुर्दशी", "पूर्णिमा"];
  const NAK = ["अश्विनी", "भरणी", "कृत्तिका", "रोहिणी", "मृगशिरा", "आर्द्रा", "पुनर्वसु", "पुष्य", "आश्लेषा", "मघा", "पूर्वा फाल्गुनी", "उत्तरा फाल्गुनी", "हस्त", "चित्रा", "स्वाती", "विशाखा", "अनुराधा", "ज्येष्ठा", "मूल", "पूर्वाषाढ़ा", "उत्तराषाढ़ा", "श्रवण", "धनिष्ठा", "शतभिषा", "पूर्वा भाद्रपद", "उत्तरा भाद्रपद", "रेवती"];
  const BAD = [4, 8, 12];
  const OWN = { id: "niyati", name: "नियति गणना — मुहूर्त चिन्तामणि (विवाह प्रकरण)", own: true };
  const LS = "vivahP-local-v1";
  const tname = (t) => (t === 30 ? "अमावस्या" : (t > 15 ? "कृष्ण " : "शुक्ल ") + TN[(t - 1) % 15]);
  const ord = (n) => n + (n === 1 ? "ला" : n === 2 ? "रा" : n === 3 ? "रा" : n === 4 ? "था" : n === 6 ? "ठा" : "वाँ");
  const house = (from, sign) => ((sign - from + 12) % 12) + 1;
  const pad = (n) => String(n).padStart(2, "0");
  const isoOf = (y, m, d) => `${y}-${pad(m)}-${pad(d)}`;

  // ---------- पंचांग-तारीखें: फ़ाइल + इसी फ़ोन में जोड़ी गई ----------
  function localStore() { try { return JSON.parse(localStorage.getItem(LS) || "{}"); } catch (e) { return {}; } }
  function sources() {
    const loc = localStore(), out = (window.VIVAH_PANCHANG || []).map((p) => ({ ...p, dates: [...new Set([...(p.dates || []), ...((loc[p.id] && loc[p.id].dates) || [])])].sort() }));
    for (const id of Object.keys(loc)) if (!out.some((p) => p.id === id)) out.push({ id, name: loc[id].name || id, dates: [...new Set(loc[id].dates || [])].sort(), local: true });
    return out;
  }
  const MN = [["jan", "जनवरी", "જાન્યુઆરી", "जन"], ["feb", "फ़रवरी", "फरवरी", "ફેબ્રુઆરી"], ["mar", "मार्च", "માર્ચ"], ["apr", "अप्रैल", "એપ્રિલ"], ["may", "मई", "મે"], ["jun", "जून", "જૂન"],
    ["jul", "जुलाई", "જુલાઈ"], ["aug", "अगस्त", "ઓગસ્ટ"], ["sep", "सितंबर", "सितम्बर", "સપ્ટેમ્બર"], ["oct", "अक्टूबर", "ઓક્ટોબર"], ["nov", "नवंबर", "नवम्बर", "નવેમ્બર"], ["dec", "दिसंबर", "दिसम्बर", "ડિસેમ્બર"]];
  const digits = (s) => s.replace(/[०-९]/g, (c) => "०१२३४५६७८९".indexOf(c)).replace(/[૦-૯]/g, (c) => "૦૧૨૩૪૫૬૭૮૯".indexOf(c));
  // "19-1-2027", "2027-01-19", "19/01/2027" या "जनवरी 2027: 19, 20, 24" — हर पंक्ति
  function parseDates(txt) {
    const out = [], bad = [];
    for (let line of digits(String(txt || "")).split(/\n/)) {
      line = line.trim(); if (!line) continue;
      const low = line.toLowerCase();
      const mi = MN.findIndex((row) => row.some((w) => low.includes(w.toLowerCase())));
      const yr = (low.match(/\b(20\d\d)\b/) || [])[1];
      if (mi >= 0 && yr) {
        const rest = low.replace(/\b20\d\d\b/, " ");
        for (const n of rest.match(/\b\d{1,2}\b/g) || []) { const d = +n; if (d >= 1 && d <= 31) out.push(isoOf(+yr, mi + 1, d)); }
        continue;
      }
      for (const tok of line.split(/[,;\s]+/)) {
        if (!tok) continue;
        let m = tok.match(/^(20\d\d)[-/.](\d{1,2})[-/.](\d{1,2})$/);
        if (m) { out.push(isoOf(+m[1], +m[2], +m[3])); continue; }
        m = tok.match(/^(\d{1,2})[-/.](\d{1,2})[-/.](20\d\d)$/);
        if (m) { out.push(isoOf(+m[3], +m[2], +m[1])); continue; }
        bad.push(tok);
      }
    }
    return { dates: [...new Set(out.filter((s) => !isNaN(Date.parse(s))))].sort(), bad };
  }

  // ---------- रूप ----------
  const person = (k, t) => `<fieldset class="vp-p"><legend>${t}</legend><div class="grid">
      <label>नाम <small>Name</small><input id="${k}Name" placeholder="पूरा नाम" autocomplete="off" /></label>
      <label>जन्म तिथि <small>Date of birth</small><input type="date" id="${k}Date" /></label>
      <label>जन्म समय <small>Time of birth</small><input type="time" id="${k}Time" /></label>
      <label>जन्म स्थान <small>Place of birth</small><input id="${k}Place" list="cityList" placeholder="शहर लिखें · Type a city" autocomplete="off" /></label>
    </div><div class="custom-place" id="${k}Custom" hidden><label>अक्षांश Lat<input id="${k}Lat" type="number" step="0.0001" /></label><label>देशान्तर Lon<input id="${k}Lon" type="number" step="0.0001" /></label><label>समय-क्षेत्र Time zone<input id="${k}Zone" placeholder="Asia/Kolkata" /></label></div>
    <div class="vp-r" id="${k}R"></div>
    <label class="vp-ov">राशि स्वयं चुनें <small>(वैकल्पिक)</small><select id="${k}Ov"><option value="">— स्वतः —</option>${RASHI.map((r, i) => `<option value="${i}">${r}</option>`).join("")}</select></label></fieldset>`;
  const now = new Date(), ym = (d) => `${d.getFullYear()}-${pad(d.getMonth() + 1)}`;
  box.innerHTML = `<section class="card">
    <h2><span class="step">💍</span> विवाह मुहूर्त — पंचांग अनुसार <small>Marriage dates from the printed panchang, checked for the couple</small></h2>
    <p class="vp-intro">गुजरात के <b>संदेश पंचांग</b>, <b>हरिलाल प्रेस पंचांग</b> आदि में लिखी विवाह की तारीखों में से, वर-कन्या के लिए शुभ तारीखें — मास अनुसार।<br>
    <small>नियम: वर व कन्या दोनों की राशि से <b>चन्द्र</b> 4, 8, 12वें न हो · वर की राशि से <b>सूर्य</b> 4, 8, 12वें न हो · कन्या की राशि से <b>गुरु</b> 4, 8, 12वें न हो।</small></p>
    <h3 class="sec">१. पंचांग</h3><div id="vpSrc"></div>
    <details class="vp-ed"><summary>✍️ पंचांग की तारीखें जोड़ें / बदलें</summary>
      <div class="grid"><label>पंचांग <small>Panchang</small><select id="vpEdP"></select></label><label id="vpNewL" hidden>नए पंचांग का नाम<input id="vpNew" placeholder="जैसे: जन्मभूमि पंचांग" /></label></div>
      <label class="wide">विवाह की तारीखें <small>हर पंक्ति में एक मास — जैसे “जनवरी 2027: 19, 20, 24” — या 19-01-2027</small><textarea id="vpEdT" rows="6" placeholder="जनवरी 2027: 19, 20, 24, 26&#10;फ़रवरी 2027: 3, 5, 10"></textarea></label>
      <div class="pdfrow"><button type="button" class="btn sm" id="vpEdS">💾 सहेजें</button><button type="button" class="btn sm ghost" id="vpEdX">इस पंचांग की जोड़ी हुई तारीखें हटाएँ</button></div>
      <p class="pmsg" id="vpEdM"></p>
      <p class="muted"><small>ये तारीखें इसी फ़ोन/ब्राउज़र में सहेजी जाती हैं। पंचांग के पृष्ठ की फ़ोटो भेजें तो सबके लिए स्थायी रूप से जोड़ दी जाएँगी।</small></p>
    </details>
    <h3 class="sec">२. वर व कन्या</h3>
    <label class="wide">राशि का आधार <small>Rashi from</small><select id="vpBasis"><option value="name">नाम राशि (नाम के प्रथम अक्षर से)</option><option value="birth">जन्म राशि (जन्म तिथि, समय, स्थान से)</option></select></label>
    ${person("vA", "🤵 वर · Groom")}${person("vB", "👰 कन्या · Bride")}
    <h3 class="sec">३. विवाह-स्थल व अवधि</h3>
    <div class="grid"><label class="wide">विवाह कहाँ होगा? <small>Place of the wedding</small><input id="vWPlace" list="cityList" placeholder="शहर लिखें · Type a city" autocomplete="off" /></label></div>
    <div class="custom-place" id="vWCustom" hidden><label>अक्षांश Lat<input id="vWLat" type="number" step="0.0001" /></label><label>देशान्तर Lon<input id="vWLon" type="number" step="0.0001" /></label><label>समय-क्षेत्र Time zone<input id="vWZone" placeholder="Europe/London" /></label></div>
    <div class="grid"><label>किस मास से <small>From month</small><input type="month" id="vpF" value="${ym(now)}" /></label><label>किस मास तक <small>To month</small><input type="month" id="vpT" value="${ym(new Date(now.getFullYear(), now.getMonth() + 11, 1))}" /></label></div>
    <label class="check"><input type="checkbox" id="vpBoth" checked /> 🇮🇳 भारत (अहमदाबाद) व 🇬🇧 UK (लन्दन) — <b>दोनों के समय</b> दिखाएँ</label>
    <label class="check"><input type="checkbox" id="vpAll" /> जो तारीखें वर-कन्या के लिए शुभ नहीं, उन्हें भी कारण सहित दिखाएँ</label>
    <button class="btn big" type="button" id="vpGo">💍 विवाह मुहूर्त निकालें</button>
  </section><div id="vpOut"></div>`;
  const st = document.createElement("style");
  st.textContent = `.vp-intro{font-size:15px;line-height:1.6}.vp-p{border:1.5px solid #ecd9b4;border-radius:14px;padding:10px 12px;margin:10px 0}.vp-p legend{font-weight:700;color:#7a1520;padding:0 6px}
  .vp-r{font-size:14.5px;margin:6px 0 2px}.vp-r b{color:#7a1520}.vp-ov{display:block;font-size:13px;margin-top:4px}.vp-ov select{margin-left:6px}
  .vp-src{display:flex;flex-direction:column;gap:6px}.vp-src label{display:flex;gap:8px;align-items:flex-start;font-size:15px}.vp-src small{color:#8a6a4a}
  .vp-ed{margin:10px 0;border:1px dashed #d9ad3c;border-radius:12px;padding:8px 12px}.vp-ed summary{cursor:pointer;font-weight:600;color:#7a1520}.vp-ed textarea{width:100%;font:15px/1.5 Mukta,sans-serif;border-radius:10px;border:1px solid #e3cfa8;padding:8px}
  .vp-m{margin:16px 0 6px;color:#7a1520;font:600 20px Mukta,sans-serif;border-bottom:1.5px dashed #e8c98c}
  .vp-d{display:flex;gap:12px;border:1px solid #ecd9b4;border-left:6px solid var(--c,#1f7a45);border-radius:12px;padding:10px 12px;margin:8px 0;background:#fff}
  .vp-d .dn{flex:none;width:74px;text-align:center;border-radius:10px;background:var(--c,#1f7a45);color:#fff;padding:6px 2px}.vp-d .dn b{display:block;font:700 26px/1.1 Poppins,sans-serif;font-variant-numeric:lining-nums}.vp-d .dn span{display:block;font-size:12.5px}
  .vp-d p{margin:2px 0;font-size:14.5px}.vp-d .ok{color:#1f7a45}.vp-d .no{color:#b3261e}.vp-tag{display:inline-block;font-size:12px;border-radius:20px;padding:1px 8px;margin:2px 4px 0 0;background:#fff1d6;color:#7a4b00;border:1px solid #ecd090}
  .vp-sum{display:flex;gap:10px;flex-wrap:wrap;margin:8px 0}.vp-sum div{flex:1;min-width:120px;text-align:center;border:1px solid #ecd9b4;border-radius:12px;padding:8px;background:#fffaf0}.vp-sum b{display:block;font:700 24px Poppins,sans-serif;color:#7a1520}`;
  document.head.appendChild(st);
  ["vA", "vB", "vW"].forEach((k) => { if (MH.placeBox) MH.placeBox(k, () => rashiInfo()); });

  // ---------- पंचांग सूची ----------
  function drawSrc() {
    const S = sources(), sel = JSON.parse(localStorage.getItem("vivahP-sel") || "null");
    $("vpSrc").innerHTML = `<div class="vp-src">${S.map((p) => `<label><input type="checkbox" class="vpS" value="${esc(p.id)}" ${!sel || sel.includes(p.id) ? "checked" : ""}/> <span><b>${esc(p.name)}</b><br><small>${p.dates.length ? p.dates.length + " तारीखें (" + esc(fmtSpan(p.dates)) + ")" : "⚠️ इस पंचांग की तारीखें अभी जोड़ी नहीं गईं — नीचे “✍️ पंचांग की तारीखें जोड़ें” से जोड़ें"}</small></span></label>`).join("")}
      <label><input type="checkbox" class="vpS" value="niyati" ${!sel || sel.includes("niyati") ? "checked" : ""}/> <span><b>${OWN.name}</b><br><small>पंचांग की तारीखें न हों तो यह गणना भी देखें (शुभ समय सहित)</small></span></label></div>`;
    $("vpEdP").innerHTML = S.map((p) => `<option value="${esc(p.id)}">${esc(p.name)}</option>`).join("") + `<option value="__new">+ नया पंचांग</option>`;
    edLoad();
  }
  function fmtSpan(ds) { const a = ds[0].split("-"), b = ds[ds.length - 1].split("-"); return `${MONTH[+a[1] - 1]} ${a[0]} — ${MONTH[+b[1] - 1]} ${b[0]}`; }
  function edLoad() {
    const id = $("vpEdP").value; $("vpNewL").hidden = id !== "__new";
    const loc = localStore()[id]; const by = {};
    for (const d of (loc && loc.dates) || []) { const [y, m, dd] = d.split("-"); (by[y + "-" + m] = by[y + "-" + m] || []).push(+dd); }
    $("vpEdT").value = Object.keys(by).sort().map((k) => `${MONTH[+k.slice(5) - 1]} ${k.slice(0, 4)}: ${by[k].join(", ")}`).join("\n");
  }
  $("vpEdP").addEventListener("change", edLoad);
  $("vpEdS").addEventListener("click", () => {
    let id = $("vpEdP").value, name = null;
    if (id === "__new") { name = $("vpNew").value.trim(); if (!name) { $("vpEdM").textContent = "⚠️ नए पंचांग का नाम लिखें।"; return; } id = "p" + Date.now().toString(36); }
    const r = parseDates($("vpEdT").value), loc = localStore();
    const base = (window.VIVAH_PANCHANG || []).find((p) => p.id === id);
    loc[id] = { name: name || (loc[id] && loc[id].name) || (base && base.name) || id, dates: r.dates };
    localStorage.setItem(LS, JSON.stringify(loc));
    $("vpEdM").textContent = `✓ ${r.dates.length} तारीखें सहेजी गईं।` + (r.bad.length ? ` ये समझ नहीं आईं: ${r.bad.slice(0, 6).join(", ")}` : "");
    drawSrc(); $("vpEdP").value = id; edLoad();
  });
  $("vpEdX").addEventListener("click", () => {
    const id = $("vpEdP").value, loc = localStore(); if (!loc[id]) return;
    if (!confirm("इस पंचांग की इस फ़ोन में जोड़ी हुई तारीखें हटाएँ?")) return;
    delete loc[id]; localStorage.setItem(LS, JSON.stringify(loc)); $("vpEdM").textContent = "✓ हटा दी गईं।"; drawSrc();
  });

  // ---------- राशि ----------
  function placeOf(k) { return MH.placeOf ? MH.placeOf(k) : null; }
  function birthMoon(k) {
    const dv = $(k + "Date").value; if (!dv) return null;
    const [y, m, d] = dv.split("-").map(Number), tv = $(k + "Time").value, pl = placeOf(k);
    const zone = pl ? pl.zone : "Asia/Kolkata";
    const at = (h, mi) => { const off = A.tzOffsetMinutes(Date.UTC(y, m - 1, d, h, mi), zone); const jd = (Date.UTC(y, m - 1, d, h, mi) - off * 60000) / 86400000 + 2440587.5; return Math.floor(A.siderealPositionsAt(jd).Moon / 30); };
    if (tv) { const [h, mi] = tv.split(":").map(Number); return { r: at(h, mi), sure: !!pl }; }
    const a = at(0, 1), b = at(23, 59); return { r: at(12, 0), sure: a === b, noTime: true };
  }
  function rashiOf(k) {
    const ov = $(k + "Ov").value; if (ov !== "") return { r: +ov, how: "स्वयं चुनी" };
    const nm = $(k + "Name").value.trim(), bm = birthMoon(k), nr = nm ? M.rashiFromName(nm) : null;
    if ($("vpBasis").value === "name") {
      if (nr != null) return { r: nr, how: "नाम राशि", alt: bm };
      if (bm) return { r: bm.r, how: "जन्म राशि (नाम से राशि नहीं मिली)", warn: !bm.sure };
      return null;
    }
    if (bm) return { r: bm.r, how: "जन्म राशि", warn: !bm.sure, alt: nr != null ? { r: nr } : null, noTime: bm.noTime };
    if (nr != null) return { r: nr, how: "नाम राशि (जन्म विवरण अधूरा)" };
    return null;
  }
  function rashiInfo() {
    for (const k of ["vA", "vB"]) {
      const q = rashiOf(k), el = $(k + "R");
      el.innerHTML = q ? `राशि: <b>${RASHI[q.r]}</b> <small>(${q.how}${q.alt && q.alt.r !== q.r ? ` · ${q.how.startsWith("नाम") ? "जन्म" : "नाम"} राशि ${RASHI[q.alt.r]}` : ""})</small>${q.warn ? ` <small class="no">⚠️ ${q.noTime ? "जन्म समय भरें — उस दिन चन्द्र राशि बदलती है" : "जन्म स्थान भी भरें"}</small>` : ""}` :
        `<small>नाम या जन्म विवरण भरें — राशि अपने-आप आएगी।</small>`;
    }
  }
  ["vpBasis", "vAName", "vBName", "vADate", "vBDate", "vATime", "vBTime", "vAOv", "vBOv", "vAPlace", "vBPlace"].forEach((id) => { $(id).addEventListener("input", rashiInfo); $(id).addEventListener("change", rashiInfo); });

  // ---------- एक दिन की जाँच ----------
  function tm(jd, zone) { return new Date((jd - 2440587.5) * 86400000).toLocaleTimeString("en-GB", { hour: "2-digit", minute: "2-digit", timeZone: zone }); }
  function moonEdge(a, b, sa) { for (let i = 0; i < 24; i++) { const m = (a + b) / 2; if (Math.floor(A.siderealPositionsAt(m).Moon / 30) === sa) a = m; else b = m; } return b; }
  function checkDay(y, m, d, loc, rA, rB) {
    const di = M.dayInfo(y, m, d, loc); if (!di) return null;
    const s0 = A.siderealPositionsAt(di.rise), s1 = A.siderealPositionsAt(di.rise2 - 1 / 1440);
    const sun = Math.floor(s0.Sun / 30), gu = Math.floor(s0.Jupiter / 30), m0 = Math.floor(s0.Moon / 30), m1 = Math.floor(s1.Moon / 30);
    const parts = [{ sign: m0, from: di.rise }];
    if (m1 !== m0) { const e = moonEdge(di.rise, di.rise2, m0); parts[0].to = e; parts.push({ sign: m1, from: e, to: di.rise2 }); } else parts[0].to = di.rise2;
    parts.forEach((p) => { p.hA = house(rA, p.sign); p.hB = house(rB, p.sign); p.ok = !BAD.includes(p.hA) && !BAD.includes(p.hB); });
    const hS = house(rA, sun), hG = house(rB, gu), okS = !BAD.includes(hS), okG = !BAD.includes(hG);
    const okM = parts.some((p) => p.ok);
    const st0 = M.stateAt(di.rise, loc.lat, loc.lon), lm = M.lunarMonth(di.rise);
    const okP = parts.filter((p) => p.ok), part = parts.length > 1 && okP.length === 1 ? okP[0] : null;
    return { di, sun, gu, parts, hS, hG, okS, okG, okM, ok: okS && okG && okM, part, t: st0.t, nk: st0.nk, lm };
  }
  const masaTxt = (r) => { const am = MASA[r.lm.idx] + (r.lm.adhika ? " (अधिक)" : ""), pu = MASA[r.t > 15 ? (r.lm.idx + 1) % 12 : r.lm.idx]; return `${am} मास (अमान्त) / ${pu} मास (पूर्णिमान्त)`; };
  const mark = (ok) => (ok ? "✅" : "❌");
  const partTxt = (r, z) => (r.part ? (r.part.from === r.di.rise ? `${tm(r.part.to, z)} तक` : `${tm(r.part.from, z)} के बाद`) : "");
  const clip = (r, wins) => { if (!wins) return null; if (!r.part) return wins; const a = r.part.from, b = r.part.to; return wins.map((w) => ({ start: Math.max(w.start, a), end: Math.min(w.end, b) })).filter((w) => (w.end - w.start) * 1440 >= 20); };
  function reasons(r, zone) {
    const mp = r.parts.map((p, i) => `${r.parts.length > 1 ? (i ? `${tm(p.from, zone)} के बाद ` : `${tm(p.to, zone)} तक `) : ""}चन्द्र ${RASHI[p.sign]} में — वर से ${ord(p.hA)} ${mark(!BAD.includes(p.hA))}, कन्या से ${ord(p.hB)} ${mark(!BAD.includes(p.hB))}`);
    return { moon: mp, sun: `सूर्य ${RASHI[r.sun]} में — वर की राशि से ${ord(r.hS)} ${mark(r.okS)}`, guru: `गुरु ${RASHI[r.gu]} में — कन्या की राशि से ${ord(r.hG)} ${mark(r.okG)}` };
  }

  // ---------- गणना ----------
  let LAST = null;
  function cityLoc(re, nm, lat, lon, zone) { const c = (window.CITIES || []).find((x) => re.test(x.name)); return c ? { name: c.name, lat: c.lat, lon: c.lon, zone: c.tz } : { name: nm, lat, lon, zone }; }
  function dualTxt(x, br) {
    if (!x.dual) return "";
    const one = (w, L, flag, lab) => { const c = w ? clip(x.r, w) : null; return `${flag} <b>${lab}</b> (${L.zone === "Asia/Kolkata" ? "IST" : "UK समय"}): ` + (c && c.length ? c.map((q) => tm(q.start, L.zone) + " – " + tm(q.end, L.zone)).join(", ") : "इस दिन शुभ समय नहीं"); };
    return one(x.dual.in, LAST.LIN, "🇮🇳", "भारत") + br + one(x.dual.uk, LAST.LUK, "🇬🇧", "UK");
  }
  $("vpGo").addEventListener("click", run);
  async function run() {
    const out = $("vpOut"), sel = [...document.querySelectorAll(".vpS:checked")].map((i) => i.value);
    localStorage.setItem("vivahP-sel", JSON.stringify(sel));
    const qa = rashiOf("vA"), qb = rashiOf("vB"), loc = placeOf("vW");
    const miss = [!qa && "वर का नाम या जन्म विवरण", !qb && "कन्या का नाम या जन्म विवरण", !loc && "विवाह-स्थल (सूची से चुनें)", !sel.length && "कम से कम एक पंचांग"].filter(Boolean);
    if (miss.length) { out.innerHTML = `<div class="card warn">⚠️ कृपया भरें: ${miss.join(", ")}।</div>`; return; }
    const [fy, fm] = $("vpF").value.split("-").map(Number), [ty, tmn] = ($("vpT").value || $("vpF").value).split("-").map(Number);
    const from = isoOf(fy, fm, 1), toD = new Date(Date.UTC(ty, tmn, 0)), to = isoOf(toD.getUTCFullYear(), toD.getUTCMonth() + 1, toD.getUTCDate());
    if (to < from) { out.innerHTML = `<div class="card warn">⚠️ “किस मास तक” बाद का मास चुनें।</div>`; return; }
    const S = sources().filter((p) => sel.includes(p.id)), map = {};
    for (const p of S) for (const d of p.dates) if (d >= from && d <= to) { (map[d] = map[d] || { src: [] }).src.push(p.name); const pi = p.info && p.info[d]; if (pi) (map[d].pi = map[d].pi || []).push({ n: p.name, ...pi }); }
    out.innerHTML = `<div class="card"><p>🔎 गणना हो रही है…</p></div>`;
    await new Promise((r) => setTimeout(r, 30));
    // नियति गणना (मुहूर्त चिन्तामणि) — दिन-दिन
    const T = M.byId.vivah, both = $("vpBoth").checked, LIN = cityLoc(/Ahmedabad/, "अहमदाबाद (Ahmedabad)", 23.0225, 72.5714, "Asia/Kolkata"), LUK = cityLoc(/London/, "लन्दन (London)", 51.5072, -0.1276, "Europe/London");
    if (sel.includes("niyati") && T) {
      let cur = Date.UTC(fy, fm - 1, 1), end = toD.getTime(), n = 0;
      while (cur <= end) {
        const dt = new Date(cur), y = dt.getUTCFullYear(), m = dt.getUTCMonth() + 1, d = dt.getUTCDate(), k = isoOf(y, m, d);
        const ev = (L) => { const di = M.dayInfo(y, m, d, L); return di && M.evalDay(T, di); };
        if (both) { const a = ev(LIN), b = ev(LUK); if (a || b) { (map[k] = map[k] || { src: [] }).src.push(OWN.name); map[k].dual = { in: a && a.wins, uk: b && b.wins }; map[k].wins = (a || b).wins; } }
        else { const r = ev(loc); if (r) { (map[k] = map[k] || { src: [] }).src.push(OWN.name); map[k].wins = r.wins; } }
        cur += 86400000; if (++n % 20 === 0) { out.querySelector("p").textContent = `🔎 गणना हो रही है… ${MONTH[m - 1]} ${y}`; await new Promise((r) => setTimeout(r, 0)); }
      }
    }
    const keys = Object.keys(map).sort(), rows = [];
    for (const k of keys) { const [y, m, d] = k.split("-").map(Number); const r = checkDay(y, m, d, loc, qa.r, qb.r); if (!r) continue; const w = map[k].wins && map[k].wins[0]; if (w) { r.t = w.t; r.nk = w.nk; } if (r.ok && r.part && map[k].wins && map[k].src.length === 1 && !(map[k].dual ? [map[k].dual.in, map[k].dual.uk].some((w) => w && clip(r, w).length) : clip(r, map[k].wins).length)) { r.ok = false; r.noWin = true; } rows.push({ k, y, m, d, ...map[k], r }); }
    LAST = { rows, qa, qb, loc, from, to, S, sel, LIN, LUK };
    draw();
  }
  function draw() {
    const { rows, qa, qb, loc, S, sel } = LAST, z = loc.zone, all = $("vpAll").checked, good = rows.filter((x) => x.r.ok);
    const nA = $("vAName").value.trim() || "वर", nB = $("vBName").value.trim() || "कन्या";
    const empty = S.filter((p) => !p.dates.length).map((p) => p.name);
    let h = `<section class="card"><div class="res-head"><h2>💍 विवाह मुहूर्त — ${esc(nA)} व ${esc(nB)}</h2></div>
      <p>🤵 ${esc(nA)}: <b>${RASHI[qa.r]}</b> राशि <small>(${qa.how})</small> · 👰 ${esc(nB)}: <b>${RASHI[qb.r]}</b> राशि <small>(${qb.how})</small><br>📍 ${esc(loc.name)} · ${esc(z)}<br>📜 पंचांग: ${S.map((p) => esc(p.name)).concat(sel.includes("niyati") ? [OWN.name] : []).join(" · ")}</p>
      ${empty.length ? `<p class="no"><small>⚠️ ${empty.map(esc).join(", ")} — तारीखें अभी जोड़ी नहीं गईं, इसलिए इनसे कोई तारीख नहीं आई।</small></p>` : ""}
      <div class="vp-sum"><div><b>${rows.length}</b>पंचांग की तारीखें</div><div><b>${good.length}</b>वर-कन्या के लिए शुभ</div></div>
      <div class="pdfrow res-act"><button type="button" class="btn sm pdfb" id="vpPdf">📄 PDF</button><button type="button" class="btn sm" id="vpWa">WhatsApp</button></div><p class="pmsg" id="vpPm"></p>`;
    const list = all ? rows : good;
    if (!list.length) h += `<p>इस अवधि में ${rows.length ? "पंचांग की कोई तारीख वर-कन्या के लिए शुभ नहीं निकली।" : "चुने गए पंचांगों में कोई तारीख नहीं है।"}</p>`;
    let lastM = "";
    for (const x of list) {
      const mk = x.y + "-" + x.m; if (mk !== lastM) { h += `<h3 class="vp-m">${MONTH[x.m - 1]} ${x.y}</h3>`; lastM = mk; }
      const rs = reasons(x.r, z), c = x.r.ok ? (x.r.part ? "#b26a00" : "#1f7a45") : "#9a8a7a", wn = clip(x.r, x.wins);
      h += `<div class="vp-d" style="--c:${c}"><div class="dn"><b>${x.d}</b><span>${MONTH[x.m - 1]}</span><span>${VAAR[x.r.di.wd]}</span></div><div>
        <p><b>${tname(x.r.t)} · ${NAK[x.r.nk]} नक्षत्र</b> ${x.r.ok ? `<span class="ok">✅ शुभ${x.r.part ? " — केवल " + partTxt(x.r, z) : ""}</span>` : '<span class="no">❌ अनुकूल नहीं</span>'}</p>
        <p><small>${masaTxt(x.r)}</small></p>
        ${x.dual ? `<p>⏰ ${dualTxt(x, "<br>⏰ ")}</p>` : wn && wn.length ? `<p>⏰ शुभ समय: ${wn.map((w) => tm(w.start, z) + " – " + tm(w.end, z)).join(", ")}</p>` : ""}
        <p><small>${rs.moon.join("<br>")}<br>${rs.sun}<br>${rs.guru}${x.r.noWin ? "<br>❌ चन्द्र जिस भाग में शुभ है, उसमें शास्त्रीय शुभ समय नहीं" : ""}</small></p>
        ${piHtml(x)}<p>${x.src.map((s) => `<span class="vp-tag">📜 ${esc(s)}</span>`).join("")}</p></div></div>`;
    }
    h += `<p class="muted"><small>गणना: निरयण (लाहिड़ी अयनांश), विवाह-स्थल के सूर्योदय से अगले सूर्योदय तक। चन्द्र राशि दिन में बदले तो जिस भाग में चन्द्र शुभ है, वही समय लें। पंचांग की तारीख का लग्न/समय उसी पंचांग से देखें।</small></p></section>`;
    $("vpOut").innerHTML = h;
    $("vpPdf").addEventListener("click", () => pdf(list, nA, nB)); if (window.NPDF && NPDF.dual) NPDF.dual($("vpPdf"));
    $("vpWa").addEventListener("click", () => {
      const txt = `💍 विवाह मुहूर्त — ${nA} व ${nB}\n📍 ${loc.name}\n\n` + good.map((x) => `📅 ${x.d} ${MONTH[x.m - 1]} ${x.y}, ${VAAR[x.r.di.wd]} — ${tname(x.r.t)}${x.r.part ? " (केवल " + partTxt(x.r, z) + ")" : ""}${x.dual ? "\n⏰ " + dualTxt(x, "\n⏰ ").replace(/<\/?b>/g, "") : ""}${(x.pi || []).map((q) => "\n📖 पंचांग: " + q.t + " · " + q.nk + " · " + q.w + (q.bb ? " (बुधवार/बारस)" : "")).join("")}\n📜 ${x.src.join(", ")}`).join("\n\n") + `\n\n— Niyati Hindu Religious Work Services · WhatsApp 07459088180`;
      window.open("https://wa.me/?text=" + encodeURIComponent(txt), "_blank", "noopener");
    });
    $("vpOut").scrollIntoView({ behavior: "smooth", block: "start" });
  }
  $("vpAll").addEventListener("change", () => { if (LAST) draw(); });

  async function pdf(list, nA, nB) {
    if (!window.NPDF) return; const b = $("vpPdf"), pm = $("vpPm"); if (b.disabled) return; b.disabled = true;
    const H = NPDF.h, { qa, qb, loc, S, sel, rows } = LAST, z = loc.zone, td = new Date();
    const blocks = [H.meta([["वर", `${nA} · ${RASHI[qa.r]} राशि`], ["कन्या", `${nB} · ${RASHI[qb.r]} राशि`], ["विवाह-स्थल", loc.name], ["समय-क्षेत्र", z],
      ["पंचांग", S.map((p) => p.name).concat(sel.includes("niyati") ? [OWN.name] : []).join(", ")], ["गणना तिथि", td.getDate() + "-" + (td.getMonth() + 1) + "-" + td.getFullYear()]]),
      H.sum([[rows.length, "पंचांग की तारीखें"], [rows.filter((x) => x.r.ok).length, "वर-कन्या के लिए शुभ"]])];
    let lastM = "";
    for (const x of list) {
      const mk = x.y + "-" + x.m; if (mk !== lastM) { blocks.push(H.h2(`${MONTH[x.m - 1]} ${x.y}`, "#b8862b")); lastM = mk; }
      const rs = reasons(x.r, z), col = x.r.ok ? (x.r.part ? "#b26a00" : "#1f7a45") : "#8a7a6a", wn = clip(x.r, x.wins);
      blocks.push(`<div class="pi" style="--lc:${col}"><div class="dt"><div class="dn"><b>${x.d}</b><span>${MONTH[x.m - 1]} ${x.y}</span><span>${VAAR[x.r.di.wd]}</span></div><div>` +
        `<div class="nph"><b>${tname(x.r.t)} · ${NAK[x.r.nk]} नक्षत्र</b><span class="npb">${x.r.ok ? (x.r.part ? "शुभ · " + partTxt(x.r, z) : "शुभ") : "अनुकूल नहीं"}</span></div><p><small>${masaTxt(x.r)}</small></p>` +
        (x.dual ? `<p class="best">⏰ ${dualTxt(x, "<br>⏰ ")}</p>` : wn && wn.length ? `<p class="best">⏰ शुभ समय: ${wn.map((w) => tm(w.start, z) + " – " + tm(w.end, z)).join(", ")}</p>` : "") +
        `<p><small>${rs.moon.join("<br>")}<br>${rs.sun}<br>${rs.guru}</small></p>${piHtml(x)}<p><small>📜 ${x.src.map(H.esc).join(" · ")}</small></p></div></div></div>`);
    }
    blocks.push(H.note("<b>नियम:</b> वर व कन्या दोनों की राशि से चन्द्र 4, 8, 12वें न हो; वर की राशि से सूर्य 4, 8, 12वें न हो; कन्या की राशि से गुरु 4, 8, 12वें न हो। गणना निरयण (लाहिड़ी अयनांश), विवाह-स्थल के सूर्योदय से। तारीखें ऊपर लिखे पंचांग से ली गई हैं।"));
    if (NPDF.isEn && NPDF.isEn()) for (let i = 0; i < blocks.length; i++) blocks[i] = blocks[i].replace(/वर-कन्या/g, "वर-वधू").replace(/वर व कन्या/g, "वर व वधू").replace(/कन्या(?= की| का| के| से| ·|<|:|,)/g, "वधू").replace(/<td>कन्या<\/td>/g, "<td>वधू</td>");
    const fn = ("Vivah-Muhurat-" + nA + "-" + nB).replace(/[^\wऀ-ॿ]+/g, "-").slice(0, 60) + ".pdf";
    try { await NPDF.make({ title: "विवाह मुहूर्त", sub: "पंचांग अनुसार शुभ विवाह तिथियाँ · " + nA + " व " + nB, blocks, filename: fn, msg: pm }); } catch (e) { /* message shown */ } finally { b.disabled = false; }
  }

  drawSrc(); rashiInfo();
})();
