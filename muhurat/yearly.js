/* 📆 पंचांग 2026–2030 — UK (लन्दन) या भारत (अहमदाबाद) के अनुसार, कई वर्ष एक साथ।
   डेटा: yearly_data.js (नियति गणना, yearly_gen.js से पहले से बना — फ़ोन में तुरन्त, बिना नेट भी)।
   📖 = वही तारीख छपे संदेश पंचांग में भी (केवल भारत-दृश्य में)। केवल तारीखें — समय आचार्य स्वयं देखें। */
(function () {
  const Y = window.YEARLY, M = window.Muhurta, box = document.getElementById('tabYearly');
  if (!Y || !box) return;
  const TITHI = ['प्रतिपदा', 'द्वितीया', 'तृतीया', 'चतुर्थी', 'पंचमी', 'षष्ठी', 'सप्तमी', 'अष्टमी', 'नवमी', 'दशमी', 'एकादशी', 'द्वादशी', 'त्रयोदशी', 'चतुर्दशी', 'पूर्णिमा'];
  const NAK = ['अश्विनी', 'भरणी', 'कृत्तिका', 'रोहिणी', 'मृगशिरा', 'आर्द्रा', 'पुनर्वसु', 'पुष्य', 'आश्लेषा', 'मघा', 'पूर्वा फाल्गुनी', 'उत्तरा फाल्गुनी', 'हस्त', 'चित्रा', 'स्वाति', 'विशाखा', 'अनुराधा', 'ज्येष्ठा', 'मूल', 'पूर्वाषाढ़ा', 'उत्तराषाढ़ा', 'श्रवण', 'धनिष्ठा', 'शतभिषा', 'पूर्वा भाद्रपद', 'उत्तरा भाद्रपद', 'रेवती'];
  const MASA = ['चैत्र', 'वैशाख', 'ज्येष्ठ', 'आषाढ़', 'श्रावण', 'भाद्रपद', 'आश्विन', 'कार्तिक', 'मार्गशीर्ष', 'पौष', 'माघ', 'फाल्गुन'];
  const RASHI = ['मेष', 'वृष', 'मिथुन', 'कर्क', 'सिंह', 'कन्या', 'तुला', 'वृश्चिक', 'धनु', 'मकर', 'कुम्भ', 'मीन'];
  const VAAR = ['रवि', 'सोम', 'मंगल', 'बुध', 'गुरु', 'शुक्र', 'शनि'];
  const MON = ['जनवरी', 'फ़रवरी', 'मार्च', 'अप्रैल', 'मई', 'जून', 'जुलाई', 'अगस्त', 'सितम्बर', 'अक्टूबर', 'नवम्बर', 'दिसम्बर'];
  const MONEN = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  const NAMES = { vivah: '💍 विवाह', grihapravesh: '🏠 गृहप्रवेश', bhoomipujan: '⛏️ भूमिपूजन / खात', vyapar: '🏪 व्यापार / दुकान आरम्भ', vahan: '🚗 वाहन क्रय / पूजा',
    upanayan: '🧵 उपनयन (जनेऊ)', mundan: '✂️ मुण्डन', annaprashan: '🍚 अन्नप्राशन', karnavedh: '💎 कर्णवेध', vidyarambh: '📚 विद्यारम्भ', namkaran: '👶 नामकरण' };
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const tName = (t) => (t === 30 ? 'अमावस्या' : (t > 15 ? 'कृष्ण ' : 'शुक्ल ') + TITHI[(t - 1) % 15]);
  // छपे पंचांग की तारीखें (गुजरात — केवल भारत-दृश्य में)
  const PR = {};
  try { PR.vivah = new Set((window.VIVAH_PANCHANG || []).flatMap((p) => p.dates || [])); } catch (e) {}
  try { const T = (window.PANCHANG_DATES || {}).types || {}; for (const k in T) PR[k] = new Set((T[k].rows || []).map((r) => r.d)); } catch (e) {}
  const thisYear = new Date().getFullYear();
  const yrs = []; for (let y = Y.from; y <= Y.to; y++) yrs.push(y);
  const st = { loc: localStorage.getItem('nYearLoc') || 'uk', what: 'vivah', yr: String(Math.min(Math.max(thisYear + (new Date().getMonth() >= 10 ? 1 : 0), Y.from), Y.to)) };

  box.innerHTML = `
  <section class="card yr">
    <h2 class="yr-h">📆 पंचांग ${Y.from}–${Y.to} <small>कई वर्ष एक साथ · UK या भारत के अनुसार</small></h2>
    <div class="yr-seg" role="group" aria-label="स्थान">
      <button type="button" data-l="uk">🇬🇧 UK <small>लन्दन समय</small></button>
      <button type="button" data-l="in">🇮🇳 भारत <small>अहमदाबाद (IST)</small></button>
    </div>
    <label class="yr-l">क्या देखना है? <small>What to see</small>
      <select id="yrWhat">
        <optgroup label="शुभ मुहूर्त की तारीखें">${Y.types.map((t) => `<option value="${t}">${NAMES[t] || t}</option>`).join('')}</optgroup>
        <optgroup label="पंचांग"><option value="tithi">🌕 मुख्य तिथियाँ — एकादशी, पूर्णिमा, अमावस्या, संक्रान्ति</option><option value="all">📅 पूरा दैनिक पंचांग (तिथि, नक्षत्र, मास)</option></optgroup>
      </select></label>
    <div class="yr-years" role="group" aria-label="वर्ष">${yrs.map((y) => `<button type="button" data-y="${y}">${y}</button>`).join('')}<button type="button" data-y="all">सभी ${Y.from}–${Y.to}</button></div>
    <p class="yr-note">नियति गणना: निरयण (लाहिड़ी), उदय-तिथि, मुहूर्त चिन्तामणि के नियम — खरमास, चातुर्मास, गुरु-शुक्र अस्त, होलाष्टक, अधिक मास आदि छोड़कर। <b>📖</b> = वही तारीख छपे संदेश पंचांग में भी है।
      केवल तारीखें दी गई हैं — मुहूर्त का समय और वर-कन्या / यजमान का व्यक्तिगत बल “🪔 मुहूर्त निकालें” में देखें। अन्तिम निर्णय आचार्य स्वयं करें।</p>
    <div class="yr-act"><button type="button" class="btn" id="yrPrint">🖨️ प्रिंट / PDF</button><button type="button" class="btn" id="yrShare">📲 WhatsApp पर भेजें</button></div>
  </section>
  <div id="yrOut"></div>`;

  const css = document.createElement('style'); css.id = 'yrCss';
  css.textContent = `.yr-h{margin:0 0 10px;color:#7a1520}.yr-h small{display:block;font-size:14px;color:#6e5a4c;font-weight:400}
  .yr-seg{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:8px 0 12px}.yr-seg button,.yr-years button{font:inherit;cursor:pointer;border:1.5px solid #d9ad3c;background:#fffdf6;color:#5c0f12;border-radius:14px;padding:10px 6px;font-weight:700}
  .yr-seg button small{display:block;font-weight:400;font-size:12.5px;color:#6e5a4c}.yr-seg button.on,.yr-years button.on{background:linear-gradient(135deg,#7a1520,#a0281d);color:#fff;border-color:#7a1520}.yr-seg button.on small{color:#ffe3a3}
  .yr-l{display:block;font-weight:700;color:#5c0f12;margin:6px 0}.yr-l small{color:#6e5a4c;font-weight:400}.yr-l select{display:block;width:100%;margin-top:4px;padding:11px;border-radius:12px;border:1.5px solid #e3c88f;font:inherit;background:#fff}
  .yr-years{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0}.yr-years button{padding:8px 12px}
  .yr-note{font-size:13.5px;color:#6e5a4c;line-height:1.55;margin:8px 0}.yr-act{display:flex;gap:8px;flex-wrap:wrap}
  .yr-y{margin:16px 0 6px;font:400 24px/1.2 "Yatra One",serif;color:#7a1520;border-bottom:2px solid #d9ad3c;padding-bottom:4px}
  .yr-m{background:#fffdf8;border:1px solid #e3c88f;border-radius:16px;padding:10px 12px;margin:8px 0;break-inside:avoid}
  .yr-m h4{margin:0 0 6px;color:#c43e00;font-size:16px;display:flex;justify-content:space-between;gap:6px}.yr-m h4 small{color:#6e5a4c;font-weight:400}
  .yr-d{display:grid;grid-template-columns:62px 1fr;gap:8px;padding:6px 0;border-top:1px dashed #ead9b9;align-items:baseline}.yr-d:first-of-type{border-top:0}
  .yr-d b{color:#5c0f12;font-size:17px}.yr-d b small{display:block;font-size:12.5px;font-weight:400;color:#6e5a4c}.yr-d span{font-size:14.5px;color:#2b1a12;line-height:1.45}
  .yr-u{display:inline-block;font-size:12px;font-weight:700;border-radius:999px;padding:1px 8px;margin-left:4px;background:#e8f5e9;color:#1b5e20;border:1px solid #a5d6a7}.yr-u.m{background:#fff8e1;color:#8a5a00;border-color:#f0d58a}
  .yr-p{display:inline-block;font-size:12px;border-radius:999px;padding:1px 8px;margin-left:4px;background:#fdeaea;color:#7a1520;border:1px solid #e9b3b3}
  .yr-none{color:#6e5a4c;font-size:14px;margin:0}.yr-sum{font-weight:700;color:#1b5e20}
  @media print{.mtabs,.top,.yr-seg,.yr-l,.yr-years,.yr-act,footer,.foot,#nRot{display:none!important}.yr-m{border-color:#999}}`;
  document.head.appendChild(css);

  const out = document.getElementById('yrOut');
  function keyToDate(k) { return [+k.slice(0, 4), +k.slice(4, 6), +k.slice(6, 8)]; }
  function wd(y, m, d) { return new Date(Date.UTC(y, m - 1, d)).getUTCDay(); }
  function dayLine(L, k) {
    const v = L.days[k]; if (!v) return '';
    return `${tName(v[0])} · ${NAK[v[1]]} · ${MASA[v[2]]}${v[3] ? ' (अधिक)' : ''}`;
  }
  function render() {
    box.querySelectorAll('.yr-seg button').forEach((b) => b.classList.toggle('on', b.dataset.l === st.loc));
    box.querySelectorAll('.yr-years button').forEach((b) => b.classList.toggle('on', b.dataset.y === st.yr));
    document.getElementById('yrWhat').value = st.what;
    const L = Y.loc[st.loc], years = st.yr === 'all' ? yrs : [+st.yr];
    const byMonth = {}; // 'YYYYMM' → [[key, html]]
    const add = (k, h) => { (byMonth[k.slice(0, 6)] = byMonth[k.slice(0, 6)] || []).push([k, h]); };
    let count = 0;
    if (Y.types.includes(st.what)) {
      const pr = st.loc === 'in' ? PR[st.what] : null;
      for (const x of L.mu[st.what]) {
        const k = x.slice(0, 8); if (!years.includes(+k.slice(0, 4))) continue;
        const iso = `${k.slice(0, 4)}-${k.slice(4, 6)}-${k.slice(6, 8)}`;
        add(k, `${dayLine(L, k)} <i class="yr-u${x[8] === 'u' ? '' : ' m'}">${x[8] === 'u' ? 'उत्तम' : 'मध्यम'}</i>${pr && pr.has(iso) ? ' <i class="yr-p">📖 छपा पंचांग</i>' : ''}${st.what === 'vivah' && (L.days[k] || [])[5] & 128 ? ' <small style="color:#a0281d">· सिंहस्थ गुरु — गुजरात के पंचांगों में विवाह प्रायः वर्ज्य</small>' : ''}`); count++;
      }
    } else {
      for (const k in L.days) {
        if (!years.includes(+k.slice(0, 4))) continue;
        const v = L.days[k], t = v[0], tags = [];
        if (t === 11 || t === 26) tags.push('<b style="color:#1b5e20">एकादशी</b>');
        if (t === 15) tags.push('<b style="color:#c43e00">🌕 पूर्णिमा</b>');
        if (t === 30) tags.push('<b style="color:#283593">🌑 अमावस्या</b>');
        if (v[5] & 64) tags.push(`<b style="color:#8a5a00">☀️ ${RASHI[(v[4] + 1) % 12]} संक्रान्ति</b> <small>(संक्रमण की तारीख)</small>`);
        if (st.what === 'tithi' && !tags.length) continue;
        const fl = [];
        if (st.what === 'all') { if (v[5] & 1) fl.push('खरमास'); if (v[5] & 2) fl.push('चातुर्मास'); if (v[5] & 4) fl.push('होलाष्टक'); if (v[5] & 8) fl.push('पितृपक्ष'); if (v[5] & 16) fl.push('गुरु अस्त'); if (v[5] & 32) fl.push('शुक्र अस्त'); if (v[5] & 128) fl.push('सिंहस्थ गुरु'); }
        add(k, `${tags.length ? tags.join(' · ') + '<br>' : ''}${dayLine(L, k)}${fl.length ? ` <small style="color:#a0281d">· ${fl.join(', ')}</small>` : ''}`); count++;
      }
    }
    let h = `<p class="yr-sum">📍 ${st.loc === 'uk' ? '🇬🇧 UK — लन्दन समय (Europe/London)' : '🇮🇳 भारत — अहमदाबाद (IST)'} · ${esc((document.getElementById('yrWhat').selectedOptions[0] || {}).textContent || '')} · ${st.yr === 'all' ? `${Y.from}–${Y.to}` : st.yr} · ${count} तारीखें</p>`;
    for (const y of years) {
      h += `<h3 class="yr-y">${y}</h3>`;
      for (let m = 1; m <= 12; m++) {
        const km = `${y}${String(m).padStart(2, '0')}`, list = byMonth[km] || [];
        if (st.what === 'all' || list.length || Y.types.includes(st.what)) {
          h += `<div class="yr-m"><h4>${MON[m - 1]} ${y} <small>${MONEN[m - 1]} · ${list.length ? list.length + ' तारीखें' : ''}</small></h4>` +
            (list.length ? list.map(([k, t]) => { const [yy, mm, dd] = keyToDate(k); return `<div class="yr-d"><b>${dd} ${MONEN[mm - 1]}<small>${VAAR[wd(yy, mm, dd)]}वार</small></b><span>${t}</span></div>`; }).join('')
              : `<p class="yr-none">इस मास में शुभ तारीख नहीं (खरमास / चातुर्मास / अस्त आदि)।</p>`) + '</div>';
        }
      }
    }
    out.innerHTML = h;
  }
  box.querySelectorAll('.yr-seg button').forEach((b) => b.addEventListener('click', () => { st.loc = b.dataset.l; localStorage.setItem('nYearLoc', st.loc); render(); }));
  box.querySelectorAll('.yr-years button').forEach((b) => b.addEventListener('click', () => { st.yr = b.dataset.y; render(); }));
  document.getElementById('yrWhat').addEventListener('change', (e) => { st.what = e.target.value; render(); });
  document.getElementById('yrPrint').addEventListener('click', () => window.print());
  document.getElementById('yrShare').addEventListener('click', () => {
    const L = Y.loc[st.loc], years = st.yr === 'all' ? yrs : [+st.yr];
    const name = (document.getElementById('yrWhat').selectedOptions[0] || {}).textContent || '';
    let txt = `🙏 ${name} — ${st.loc === 'uk' ? 'UK (लन्दन)' : 'भारत (अहमदाबाद)'} · ${st.yr === 'all' ? `${Y.from}–${Y.to}` : st.yr}\n`;
    out.querySelectorAll('.yr-m').forEach((mEl) => { const ds = [...mEl.querySelectorAll('.yr-d b')].map((b) => b.firstChild.textContent.split(' ')[0]); if (ds.length) txt += `\n${mEl.querySelector('h4').firstChild.textContent.trim()}: ${ds.join(', ')}`; });
    txt += `\n\n— आचार्य श्री हिनलभाई भोगायता · Niyati · 07459088180`;
    window.open('https://wa.me/?text=' + encodeURIComponent(txt), '_blank');
  });
  render();
})();
