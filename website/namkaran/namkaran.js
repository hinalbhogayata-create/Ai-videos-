/* Niyati — Namkaran Sanskar page: naam-akshar, shubh muhurat (Muhurta Chintamani rules via lib/muhurta.js), vidhi */
(function () {
  "use strict";
  const $ = (id) => document.getElementById(id);
  const A = window.Astro, M = window.Muhurta, T = M && M.byId.namkaran;

  // ---------- Priest login (same Acharya password and saved session as the Kundli app) ----------
  const HASH = "726641d49087d4c9ff612dbc80a9325ad3691e6d1ea4f00e681c08435c7a8b97", SALT = "niyati-jyotish-karyalaya:", KEY = "niyati-acharya";
  async function sha(t) { const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(t)); return [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, "0")).join(""); }
  function unlock() { $("lock").hidden = true; $("lock").style.display = "none"; $("app").hidden = false; }
  try { if (localStorage.getItem(KEY) === HASH) unlock(); } catch (e) { /* */ }
  $("lockForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    try {
      if ((await sha(SALT + $("lockPw").value.trim())) === HASH) { try { localStorage.setItem(KEY, HASH); } catch (x) { /* */ } unlock(); }
      else $("lockErr").textContent = "पासवर्ड ग़लत है · Wrong password";
    } catch (x) { $("lockErr").textContent = "https लिंक से खोलें · Open via https"; }
  });

  // ---------- Data ----------
  const NAK = ["अश्विनी", "भरणी", "कृत्तिका", "रोहिणी", "मृगशिरा", "आर्द्रा", "पुनर्वसु", "पुष्य", "आश्लेषा", "मघा", "पूर्वा फाल्गुनी", "उत्तरा फाल्गुनी", "हस्त", "चित्रा", "स्वाती", "विशाखा", "अनुराधा", "ज्येष्ठा", "मूल", "पूर्वाषाढ़ा", "उत्तराषाढ़ा", "श्रवण", "धनिष्ठा", "शतभिषा", "पूर्वा भाद्रपद", "उत्तरा भाद्रपद", "रेवती"];
  const PADA = ["चू चे चो ला", "ली लू ले लो", "अ इ उ ए", "ओ वा वी वू", "वे वो का की", "कु घ ङ छ", "के को हा ही", "हु हे हो डा", "डी डू डे डो", "मा मी मू मे", "मो टा टी टू", "टे टो पा पी", "पू ष ण ठ", "पे पो रा री", "रू रे रो ता", "ती तू ते तो", "ना नी नू ने", "नो या यी यू", "ये यो भा भी", "भू धा फा ढा", "भे भो जा जी", "खी खू खे खो", "गा गी गु गे", "गो सा सी सू", "से सो दा दी", "दू थ झ ञ", "दे दो चा ची"].map((s) => s.split(" "));
  const RASHI = ["मेष", "वृषभ", "मिथुन", "कर्क", "सिंह", "कन्या", "तुला", "वृश्चिक", "धनु", "मकर", "कुम्भ", "मीन"];
  const RASHI_GU = ["અ લ ઈ", "બ વ ઉ", "ક છ ઘ", "ડ હ", "મ ટ", "પ ઠ ણ", "ર ત", "ન ય", "ભ ધ ફ ઢ", "ખ જ", "ગ શ સ ષ", "દ ચ ઝ થ"];
  const RASHI_HI = ["अ ल इ", "ब व उ", "क छ घ", "ड ह", "म ट", "प ठ ण", "र त", "न य", "भ ध फ ढ", "ख ज", "ग श स ष", "द च झ थ"];
  const NAK_DEVA = ["अश्विनीकुमार", "यम", "अग्नि", "ब्रह्मा", "चन्द्र", "रुद्र", "अदिति", "बृहस्पति", "सर्प", "पितर", "भग", "अर्यमा", "सविता", "विश्वकर्मा", "वायु", "इन्द्राग्नि", "मित्र", "इन्द्र", "निऋति", "आप (जल)", "विश्वेदेव", "विष्णु", "वसु", "वरुण", "अजैकपाद", "अहिर्बुध्न्य", "पूषा"];
  const TITHI = ["प्रतिपदा", "द्वितीया", "तृतीया", "चतुर्थी", "पंचमी", "षष्ठी", "सप्तमी", "अष्टमी", "नवमी", "दशमी", "एकादशी", "द्वादशी", "त्रयोदशी", "चतुर्दशी", "पूर्णिमा"];
  const VAAR = ["रविवार", "सोमवार", "मंगलवार", "बुधवार", "गुरुवार", "शुक्रवार", "शनिवार"];
  const MONTH = ["जनवरी", "फ़रवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई", "अगस्त", "सितम्बर", "अक्टूबर", "नवम्बर", "दिसम्बर"];
  const GANDA = [0, 8, 9, 17, 18, 26]; // अश्विनी, आश्लेषा, मघा, ज्येष्ठा, मूल, रेवती
  const tithiName = (t) => (t === 30 ? "अमावस्या" : (t <= 15 ? "शुक्ल " : "कृष्ण ") + TITHI[(t - 1) % 15]);
  const BLOCK = { sun: "सूर्य-राशि", month: "मास", kharmas: "खरमास", adhika: "अधिक मास", chaturmas: "चातुर्मास", holashtak: "होलाष्टक", guruAst: "गुरु अस्त", shukraAst: "शुक्र अस्त", pitru: "पितृपक्ष", vaar: "वार अनुकूल नहीं" };

  const PLACES = [
    ["London, UK", 51.5074, -0.1278, "Europe/London"], ["Edinburgh, UK", 55.9533, -3.1883, "Europe/London"], ["Glasgow, UK", 55.8642, -4.2518, "Europe/London"],
    ["Manchester, UK", 53.4808, -2.2426, "Europe/London"], ["Birmingham, UK", 52.4862, -1.8904, "Europe/London"], ["Leicester, UK", 52.6369, -1.1398, "Europe/London"],
    ["Leeds, UK", 53.8008, -1.5491, "Europe/London"], ["Dublin, Ireland", 53.3498, -6.2603, "Europe/Dublin"],
    ["Ahmedabad, India", 23.0225, 72.5714, "Asia/Kolkata"], ["Rajkot, India", 22.3039, 70.8022, "Asia/Kolkata"], ["Vadodara, India", 22.3072, 73.1812, "Asia/Kolkata"],
    ["Surat, India", 21.1702, 72.8311, "Asia/Kolkata"], ["Mumbai, India", 19.076, 72.8777, "Asia/Kolkata"], ["Delhi, India", 28.6139, 77.209, "Asia/Kolkata"],
    ["Dubai, UAE", 25.2048, 55.2708, "Asia/Dubai"], ["New York, USA", 40.7128, -74.006, "America/New_York"], ["Toronto, Canada", 43.6532, -79.3832, "America/Toronto"],
  ];
  const sel = $("fPlace");
  sel.innerHTML = PLACES.map((p, i) => `<option value="${i}">${p[0]}</option>`).join("") + `<option value="c">अन्य स्थान (अक्षांश/देशान्तर) · Other</option>`;
  try { const sv = localStorage.getItem("nk-place"); if (sv !== null) sel.value = sv; } catch (e) { /* */ }
  const togglePlace = () => { $("customPlace").hidden = sel.value !== "c"; };
  sel.addEventListener("change", togglePlace); togglePlace();
  $("fDate").value = new Date().toISOString().slice(0, 10);

  // ---------- helpers ----------
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const NK = 360 / 27;
  const tm = (jd, zone) => new Date((jd - 2440587.5) * 86400000).toLocaleTimeString("en-GB", { timeZone: zone, hour: "2-digit", minute: "2-digit" });
  const addDays = (y, m, d, n) => { const t = new Date(Date.UTC(y, m - 1, d + n)); return [t.getUTCFullYear(), t.getUTCMonth() + 1, t.getUTCDate()]; };
  const dLabel = (y, m, d, wd) => `${d} ${MONTH[m - 1]} ${y} · ${VAAR[wd]}`;
  function moonAt(jd) { const s = A.siderealPositionsAt(jd); const nk = Math.floor(s.Moon / NK); return { nk, pada: Math.floor((s.Moon % NK) / (NK / 4)), rashi: Math.floor(s.Moon / 30) }; }
  function birthJd(y, m, d, h, mi, zone) { const off = A.offsetForLocal(y, m, d, h, mi, zone); return A.dateToJd(new Date(Date.UTC(y, m - 1, d, h, mi) - off * 60000)); }

  // ---------- main ----------
  $("nkForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    const out = $("out");
    let loc;
    if (sel.value === "c") loc = { name: "", lat: parseFloat($("fLat").value), lon: parseFloat($("fLon").value), zone: $("fZone").value.trim() || "Europe/London" };
    else { const p = PLACES[+sel.value]; loc = { name: p[0], lat: p[1], lon: p[2], zone: p[3] }; }
    if (!isFinite(loc.lat) || !isFinite(loc.lon)) { out.innerHTML = `<div class="card warn">कृपया स्थान का अक्षांश-देशान्तर भरें।</div>`; return; }
    try { localStorage.setItem("nk-place", sel.value); } catch (x) { /* */ }
    const [y, m, d] = $("fDate").value.split("-").map(Number);
    const tval = $("fTime").value, boy = $("fGender").value === "b", fam = $("fName").value.trim();
    out.innerHTML = `<div class="card loading">🪔 गणना हो रही है… Calculating…</div>`;
    await new Promise((r) => setTimeout(r, 30));

    // 1. Naam-akshar
    let akHtml;
    if (tval) {
      const [h, mi] = tval.split(":").map(Number);
      const b = moonAt(birthJd(y, m, d, h, mi, loc.zone));
      const pl = PADA[b.nk];
      akHtml = `
        <div class="ak-main"><span>नामाक्षर</span><b>${pl[b.pada]}</b><small>${NAK[b.nk]} नक्षत्र, ${b.pada + 1}वाँ चरण</small></div>
        <div class="ak-grid">
          <div><h4>जन्म नक्षत्र</h4><p><b>${NAK[b.nk]}</b> · चरण ${b.pada + 1}<br><small>नक्षत्र देवता: ${NAK_DEVA[b.nk]}</small></p></div>
          <div><h4>जन्म राशि</h4><p><b>${RASHI[b.rashi]}</b></p></div>
          <div><h4>नक्षत्र के चारों अक्षर</h4><p class="pads">${pl.map((s, i) => `<span class="${i === b.pada ? "on" : ""}">${s}</span>`).join("")}</p></div>
          <div><h4>राशि अक्षर <small>(गुजराती परम्परा)</small></h4><p><b>${RASHI_HI[b.rashi]}</b><br><span class="gu">${RASHI_GU[b.rashi]}</span></p></div>
        </div>
        ${GANDA.includes(b.nk) ? `<p class="alert">⚠️ ${NAK[b.nk]} गण्डमूल नक्षत्र है — 27वें दिन इसी नक्षत्र में <b>मूल शान्ति</b> का विचार करें।</p>` : ""}
        <p class="note">${boy ? "बालक: सम अक्षरों (2 या 4) का नाम शुभ।" : "बालिका: विषम अक्षरों (3 या 5) का नाम शुभ।"}</p>`;
    } else {
      const a = moonAt(birthJd(y, m, d, 0, 0, loc.zone)), z = moonAt(birthJd(y, m, d, 23, 59, loc.zone));
      akHtml = a.nk === z.nk
        ? `<p>उस दिन पूरे दिन <b>${NAK[a.nk]}</b> नक्षत्र रहा (राशि ${RASHI[a.rashi]}${a.rashi !== z.rashi ? " / " + RASHI[z.rashi] : ""}). अक्षर: <b>${PADA[a.nk].join(" · ")}</b>.</p><p class="note">सही चरण-अक्षर हेतु <b>जन्म समय</b> भरें।</p>`
        : `<p>उस दिन नक्षत्र बदला: <b>${NAK[a.nk]}</b> → <b>${NAK[z.nk]}</b>.</p><p class="note">सही नामाक्षर हेतु <b>जन्म समय</b> अवश्य भरें।</p>`;
    }

    // 2. Muhurat scan
    const from = +$("fFrom").value, span = +$("fSpan").value;
    const rows = [];
    for (let k = from - 1; k < from - 1 + span; k++) {
      const [yy, mm, dd] = addDays(y, m, d, k);
      const di = M.dayInfo(yy, mm, dd, loc);
      if (!di) continue;
      const r = M.evalDay(T, di);
      const s0 = di.samples[0];
      rows.push({ k: k + 1, yy, mm, dd, di, r, blocks: r ? [] : M.dayBlocks(T, di), t: s0.t, nk: s0.nk });
      if (k % 5 === 0) await new Promise((res) => setTimeout(res, 0));
    }
    const good = rows.filter((x) => x.r);
    const best = good.filter((x) => x.r.grade === "uttam").slice(0, 3);
    const top = (best.length ? best : good).slice(0, 3);
    const winTxt = (x) => x.r.wins.map((w) => `${tm(w.start, loc.zone)} – ${tm(w.end, loc.zone)} <small>(${NAK[w.nk]}, ${tithiName(w.t)})</small>`).join("<br>");
    const reason = (x) => {
      if (x.blocks.length) return x.blocks.map((b) => BLOCK[b] || b).join(", ");
      return T.nak.includes(x.nk) ? "तिथि / योग / भद्रा अनुकूल नहीं" : `नक्षत्र (${NAK[x.nk]}) अनुकूल नहीं`;
    };

    const day12 = rows.filter((x) => x.k === 11 || x.k === 12);
    out.innerHTML = `
      <section class="card result">
        <div class="res-head"><h2><span class="step">२</span> परिणाम ${fam ? "· " + esc(fam) : ""}</h2>
          <div class="res-act"><button type="button" class="btn sm ghost" id="btnPrint">🖨️ Print</button><button type="button" class="btn sm wa" id="btnWa">WhatsApp</button></div></div>
        <p class="meta">जन्म: ${dLabel(y, m, d, new Date(Date.UTC(y, m - 1, d)).getUTCDay())}${tval ? ", " + tval : ""} · ${esc(loc.name || `${loc.lat}, ${loc.lon}`)} · ${boy ? "बालक" : "बालिका"}</p>

        <h3 class="sec">📝 नामाक्षर · Name letters</h3>
        <div class="ak">${akHtml}</div>

        <h3 class="sec">🌟 सर्वश्रेष्ठ नामकरण मुहूर्त</h3>
        ${top.length ? `<div class="best">${top.map((x) => `
          <div class="best-c ${x.r.grade}"><span class="badge">${x.r.grade === "uttam" ? "उत्तम" : "मध्यम"}</span>
            <b>${dLabel(x.yy, x.mm, x.dd, x.di.wd)}</b><small>जन्म से ${x.k}वाँ दिन</small><p>${winTxt(x)}</p></div>`).join("")}</div>`
          : `<p class="alert">इस अवधि में कोई शास्त्रोक्त मुहूर्त नहीं मिला — अवधि बढ़ाकर देखें।</p>`}

        ${day12.length ? `<h3 class="sec">🏠 11वाँ / 12वाँ दिन (परम्परागत)</h3>
        <div class="trad-days">${day12.map((x) => `<div class="td ${x.r ? "ok" : "no"}"><b>${x.k}वाँ दिन · ${dLabel(x.yy, x.mm, x.dd, x.di.wd)}</b>
          <p>${tithiName(x.t)} · ${NAK[x.nk]} नक्षत्र · सूर्योदय ${tm(x.di.rise, loc.zone)} · राहुकाल ${tm(x.di.rahu[0], loc.zone)}–${tm(x.di.rahu[1], loc.zone)}</p>
          <p class="st">${x.r ? "✅ शुभ समय: " + winTxt(x) : "ℹ️ शास्त्रोक्त मुहूर्त नहीं (" + reason(x) + ") — बहुत से परिवार सूतक-निवृत्ति पर इसी दिन नामकरण करते हैं; राहुकाल टालें।"}</p></div>`).join("")}</div>` : ""}

        <details class="all"><summary>📅 सभी दिनों की सूची (${rows.length} दिन · ${good.length} शुभ)</summary>
          <table><thead><tr><th>दिन</th><th>तारीख़</th><th>तिथि · नक्षत्र</th><th>मुहूर्त</th></tr></thead><tbody>
          ${rows.map((x) => `<tr class="${x.r ? x.r.grade : "no"}"><td>${x.k}</td><td>${x.dd} ${MONTH[x.mm - 1].slice(0, 3)} · ${VAAR[x.di.wd].replace("वार", "")}</td><td>${tithiName(x.t)}<br><small>${NAK[x.nk]}</small></td>
            <td>${x.r ? `<b>${x.r.grade === "uttam" ? "उत्तम" : "मध्यम"}</b><br><small>${winTxt(x)}</small>` : `<small>— ${reason(x)}</small>`}</td></tr>`).join("")}
          </tbody></table></details>
        <p class="note">समय ${esc(loc.zone)} के अनुसार। अभिजित/चौघड़िया, स्थानीय पंचांग व कुल-परम्परा से मिलाकर अन्तिम निर्णय आचार्य करें।</p>
      </section>`;

    $("btnPrint").onclick = () => window.print();
    $("btnWa").onclick = () => {
      const lines = [`🙏 नामकरण संस्कार${fam ? " · " + fam : ""}`, `जन्म: ${d}/${m}/${y}${tval ? " " + tval : ""} · ${loc.name}`];
      const ak = out.querySelector(".ak-main b"); if (ak) lines.push(`नामाक्षर: ${ak.textContent}`);
      if (top.length) { lines.push("", "शुभ मुहूर्त:"); top.forEach((x) => lines.push(`• ${x.dd} ${MONTH[x.mm - 1]} (${VAAR[x.di.wd]}): ${x.r.wins.map((w) => tm(w.start, loc.zone) + "–" + tm(w.end, loc.zone)).join(", ")}`)); }
      lines.push("", "— Niyati Hindu Religious Work Service · www.niyatiweddings.co.uk");
      window.open("https://wa.me/?text=" + encodeURIComponent(lines.join("\n")), "_blank");
    };
    out.scrollIntoView({ behavior: "smooth", block: "start" });
  });

  // ---------- mode tabs: simple page vs the Kundli app's full Muhurat portal ----------
  let fpLoaded = false;
  function openFull() {
    const fr = $("fpFrame");
    if (fpLoaded) return; fpLoaded = true;
    fr.onload = () => {
      let n = 0;
      const iv = setInterval(() => {
        const d = fr.contentDocument, btn = d && d.querySelector('[data-view="muhurtaView"]');
        const sel = d && d.getElementById("m_type");
        if (btn && sel && [...sel.options].some((o) => o.value === "namkaran")) {
          clearInterval(iv); btn.click();
          sel.value = "namkaran"; sel.dispatchEvent(new Event("change", { bubbles: true }));
          (d.getElementById("muhurtaView") || btn).scrollIntoView({ block: "start" });
        } else if (++n > 60) clearInterval(iv);
      }, 150);
    };
    fr.src = "../kundli/";
  }
  document.querySelectorAll("#modeTabs button").forEach((b) => b.addEventListener("click", () => {
    document.querySelectorAll("#modeTabs button").forEach((x) => x.classList.toggle("on", x === b));
    const full = b.dataset.m === "full";
    $("fullPortal").hidden = !full; $("simpleMode").hidden = full;
    if (full) openFull();
    window.scrollTo({ top: 0 });
  }));

  // ---------- tradition tabs ----------
  document.querySelectorAll("#tradTabs button").forEach((b) => b.addEventListener("click", () => {
    document.querySelectorAll("#tradTabs button").forEach((x) => x.classList.toggle("on", x === b));
    document.querySelectorAll(".trad").forEach((x) => x.classList.toggle("on", x.dataset.t === b.dataset.t));
  }));
})();
