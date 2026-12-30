"""मुहूर्त पोर्टल: हर मुहूर्त-परिणाम में “दिन शुद्धि मुहूर्त” — सामान्य दिन-शुद्धि (शुभ तिथि, वार, नक्षत्र; भद्रा, वर्ज्य योग,
गण्डान्त, राहुकाल रहित) + यजमान का चन्द्र-बल व तारा-बल। उपयोग: dinshuddhi_patch.py <gh-pages dir>  (idempotent)"""
import sys
P = sys.argv[1] + '/muhurat/muhurat.js'
s = open(P, encoding='utf-8').read()
DONE1 = '/*ds*/' in s
def rep(a, b):
    global s
    assert s.count(a) == 1, ('anchor', a[:60], s.count(a))
    s = s.replace(a, b)
if not DONE1:
    # 1. सामान्य दिन-शुद्धि का प्रकार (मुहूर्त चिन्तामणि की सर्वसाधारण शुभ तिथि-वार-नक्षत्र)
    rep('const CH_GOOD = ["amrit", "shubh", "labh"];', '''const CH_GOOD = ["amrit", "shubh", "labh"];
      /*ds*/ // दिन शुद्धि (सामान्य शुभ कार्य): नक्षत्र — अश्विनी, रोहिणी, मृगशिरा, पुनर्वसु, पुष्य, उ.फाल्गुनी, हस्त, चित्रा, स्वाती, अनुराधा, उ.षाढ़ा, श्रवण, धनिष्ठा, शतभिषा, उ.भाद्रपद, रेवती;
      // तिथि — रिक्ता (४, ९, १४), अमावस्या, शुक्ल प्रतिपदा व कृष्ण पक्ष की उत्तरार्ध तिथियाँ वर्ज्य; वार — सोम, बुध, गुरु, शुक्र उत्तम, रवि मध्यम
      const DS_T = { id: "dinshuddhi", hi: "दिन शुद्धि", nak: [0, 3, 4, 6, 7, 11, 12, 13, 14, 16, 20, 21, 22, 23, 25, 26], ts: [2, 3, 5, 7, 10, 11, 12, 13, 15], tk: [1, 2, 3, 5, 7, 10], vg: [1, 3, 4, 5], vm: [0], lm: [] };''')
    # 2. हर दिन सामान्य दिन-शुद्धि भी जाँचें
    rep('    const res = [];\n    for (let k = 0; k < days.length; k++) {', '    const res = [], DSR = []; /*ds*/\n    for (let k = 0; k < days.length; k++) {')
    rep('      const r = di && M.evalDay(T, di);\n', '''      const r = di && M.evalDay(T, di);
          /*ds*/ const rg = di && M.evalDay(DS_T, di); if (rg) { const bg = pp.map((x) => ({ who: x.who, b: M.personBala(rg, x.p, x.role) })); DSR.push({ y, m, d, n: days[k], r: rg, bal: bg, ok: bg.every((x) => balaOk(x.b)) }); }
    ''')
    rep('    render(T, loc, res, pp, plan);\n  });', '    render(T, loc, res, pp, plan, DSR);\n  });')
    rep('function render(T, loc, res, pp, plan) {', '''function render(T, loc, res, pp, plan, DSR) {
        /*ds*/ DSR = DSR || []; const dsOk = DSR.filter((x) => x.ok), dsSet = new Set(dsOk.map((x) => x.n));
        const dsHtml = () => { const L = dsOk.slice(0, 40); if (!L.length) return `<h3 class="sec">🌙 दिन शुद्धि मुहूर्त</h3><p class="small">इस अवधि में सामान्य दिन-शुद्धि${pp.length ? " (यजमान के चन्द्र-बल व तारा-बल सहित)" : ""} वाला कोई दिन नहीं मिला।</p>`;
          const zz = loc.zone; return `<h3 class="sec">🌙 दिन शुद्धि मुहूर्त <small>सामान्य शुभ दिन — जब कार्य-विशेष का पूर्ण मुहूर्त न मिले</small></h3>
          <p class="small">शुभ तिथि (रिक्ता, अमावस्या आदि रहित), शुभ वार, शुभ नक्षत्र; भद्रा, वर्ज्य योग, गण्डान्त व राहुकाल रहित${pp.length ? "; यजमान का <b>चन्द्र-बल व तारा-बल</b> अनुकूल" : ""}।</p>
          <details class="all" open><summary>दिन शुद्धि वाले दिन (${dsOk.length})</summary><table><thead><tr><th>दिनांक</th><th>तिथि · नक्षत्र</th><th>शुभ समय</th>${pp.length ? "<th>व्यक्तिगत बल</th>" : ""}</tr></thead><tbody>${L.map((x) => { const b = bestSlot(DS_T, x); return `<tr class="${res.some((q) => q.n === x.n) ? "uttam" : "madhyam"}"><td><b>${x.d} ${MONTH[x.m - 1]} ${x.y}</b><br><small>${VAAR[x.r.di.wd]}</small></td><td><small>${hinduDate(x)}</small></td><td><b>${tm(b.s, zz)} – ${tmD(b.e, zz, x.r.di.rise)}</b>${b.ch ? `<br><small>${CH_HI[b.ch]} चौघड़िया</small>` : ""}</td>${pp.length ? `<td>${x.bal.map((q) => balaText(q.b, pp.length > 1 ? q.who : "")).join("")}</td>` : ""}</tr>`; }).join("")}</tbody></table>${dsOk.length > 40 ? `<p class="small">पहले 40 दिन दिखाए हैं।</p>` : ""}</details>`; };''')
    # 3. खाली परिणाम में भी दिन-शुद्धि दिखाएँ
    rep('या आचार्य से परामर्श करें।</p></div>`;', 'या आचार्य से परामर्श करें।</p>${dsHtml()}</div>`;')
    # 4. तालिका में “दिन शुद्धि” स्तम्भ
    rep('<td>${x.r.grade === "uttam" ? "उत्तम" : "मध्यम"}</td>${nP ?', '<td>${x.r.grade === "uttam" ? "उत्तम" : "मध्यम"}</td><td>${dsSet.has(x.n) ? "✅" : "—"}</td>${nP ?')
    rep('<th>श्रेणी</th>${nP ? "<th>व्यक्तिगत बल</th>" : ""}</tr></thead>', '<th>श्रेणी</th><th>दिन शुद्धि</th>${nP ? "<th>व्यक्तिगत बल</th>" : ""}</tr></thead>')
    # 5. सर्वश्रेष्ठ कार्ड पर संकेत
    rep('<span class="hd">${hinduDate(x)}</span></div>', '<span class="hd">${hinduDate(x)}</span>${dsSet.has(x.n) ? `<span class="tag uttam">✅ दिन शुद्धि भी</span>` : ""}</div>')
    # 6. परिणाम में दिन-शुद्धि खण्ड
    rep('      ${paddhati(T, false)}\n      <p class="note"><b>आधार:</b>', '      ${dsHtml()}\n      ${paddhati(T, false)}\n      <p class="note"><b>आधार:</b>')
    # 7. PDF में भी
    rep('        if (window.__PD) blocks.push(...window.__PD.blocks(', '''        /*ds*/ if (dsOk.length) { blocks.push(H.h2("🌙 दिन शुद्धि मुहूर्त", "#1f4e79")); const dr = dsOk.slice(0, 40).map((x) => { const b = bestSlot(DS_T, x); return [`<b>${x.d} ${MONTH[x.m - 1]} ${x.y}</b><br><small>${VAAR[x.r.di.wd]}</small>`, `<small>${hinduDate(x)}</small>`, `${tm(b.s, z)} – ${tmD(b.e, z, x.r.di.rise)}`]; }); for (let i = 0; i < dr.length; i += 8) blocks.push(H.table(["दिनांक", "तिथि · नक्षत्र", "शुभ समय"], dr.slice(i, i + 8))); }
            if (window.__PD) blocks.push(...window.__PD.blocks(''')

# v2: दिन-शुद्धि में केवल चन्द्र-बल व तारा-बल (गुरु/सूर्य-बल वर्ष भर एक-सा रहता है, उससे दिन-शुद्धि शून्य हो जाती थी);
# विवाह आदि में गुरु/सूर्य-बल 4/8/12 हो तो चन्द्र-तारा अनुकूल दिन “पूजा सहित” दिखाएँ
if '/*ds2*/' not in s:
    rep('const bg = pp.map((x) => ({ who: x.who, b: M.personBala(rg, x.p, x.role) })); DSR.push({ y, m, d, n: days[k], r: rg, bal: bg, ok: bg.every((x) => balaOk(x.b)) });',
        '/*ds2*/ const bg = pp.map((x) => ({ who: x.who, b: M.personBala(rg, x.p, null) })); DSR.push({ y, m, d, n: days[k], r: rg, bal: bg, ok: bg.every((x) => !x.b || (x.b.chandra === "ok" && x.b.tara !== "bad")) });')
    rep('const good = res.filter((x) => x.ok), weak = res.filter((x) => !x.ok);',
        '/*ds2*/ const good0 = res.filter((x) => x.ok), good2 = res.filter((x) => x.bal.every((q) => !q.b || (q.b.chandra === "ok" && q.b.tara !== "bad"))), gPuja = !good0.length && good2.length > 0;\n    const good = gPuja ? good2 : good0, weak = res.filter((x) => !good.includes(x));')
    rep('${nP && !good.length ? `<p class="alert">⚠️',
        '${gPuja ? `<p class="alert">🙏 इस अवधि में ${pp.some((q) => q.role === "kanya") ? "कन्या का गुरु-बल / वर का सूर्य-बल" : "गुरु / सूर्य-बल"} 4, 8 या 12वें भाव में है (गुरु एक राशि में लगभग वर्ष भर रहते हैं, इसलिए हर दिन यही रहता है)। परम्परा अनुसार गुरु / सूर्य-पूजा (शान्ति) करके कार्य किया जाता है — नीचे वे दिन हैं जिनमें <b>चन्द्र-बल अनुकूल</b> है। अन्तिम निर्णय आचार्य करें।</p>` : ""}${nP && !good.length ? `<p class="alert">⚠️')
if '/*ds3*/' not in s:
    rep('<small>${esc(names)} के लिए भी अनुकूल</small>', '<small>${/*ds3*/gPuja ? "चन्द्र-बल अनुकूल (गुरु/सूर्य-पूजा सहित)" : esc(names) + " के लिए भी अनुकूल"}</small>')
open(P, 'w', encoding='utf-8').write(s)
print('dinshuddhi: ok', DONE1)
