#!/usr/bin/env python3
"""मुहूर्त पोर्टल — सरल रूप + छपे पंचांग की तारीखें (गृहप्रवेश, खात, देव प्रतिष्ठा) + कुंडली PDF की भाषा।
Idempotent. Run after tools/pdf/apply.py.  Usage: portal_patch.py <gh-pages worktree>"""
import os, re, shutil, sys
G = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
for f in ('panchang_dates.js', 'panchang_p.js'): shutil.copyfile(f'{HERE}/{f}', f'{G}/muhurat/{f}')
V = str(int(max(os.path.getmtime(f'{HERE}/{f}') for f in ('panchang_dates.js', 'panchang_p.js', 'portal_patch.py'))))

# ---------- index.html ----------
p = f'{G}/muhurat/index.html'; t = open(p, encoding='utf-8').read()
t = re.sub(r'<script src="panchang_(dates|p)\.js[^"]*"></script>\n?', '', t)
t = re.sub(r'(<script src="vivah_p\.js\?v=[0-9a-z]+"></script>\n?)', lambda m: m.group(1).rstrip('\n') + f'\n<script src="panchang_dates.js?v={V}"></script>\n<script src="panchang_p.js?v={V}"></script>\n', t, count=1)
assert 'panchang_p.js' in t, 'pd scripts'
CSS = ('main.wrap[hidden]{display:none!important}#flow{display:none!important}'
       '.mtabs{display:grid!important;grid-template-columns:repeat(3,1fr);gap:8px}.mtabs button{padding:12px 6px!important;font-size:15px!important;line-height:1.25;text-align:center;border-radius:14px!important}'
       '@media(max-width:520px){.mtabs{grid-template-columns:1fr 1fr}.mtabs button[data-tab="tabVivah"]{grid-column:1/-1}}'
       '.hero .sub b{color:#7a1520}'
       'details.optp{margin:6px 0;border:1.5px dashed #d9ad3c;border-radius:14px;padding:4px 12px;background:#fffdf6}details.optp>summary{cursor:pointer;padding:10px 0;font-weight:700;color:#7a1520;font-size:15.5px}details.optp>summary small{display:block;font-weight:400;color:#8a6a4a;font-size:13px}'
       '.res-act{flex-wrap:wrap}.res-act .btn{font-size:15px}'
       '.btn.pdfb[data-dual=en]{background:#1f4e79!important;border-color:#1f4e79!important;color:#fff!important}')
t = re.sub(r'<style id="mSimple">.*?</style>\n?', '', t, flags=re.S)
t = t.replace('</head>', f'<style id="mSimple">{CSS}</style>\n</head>', 1)
SUB0 = re.search(r'<p class="sub">.*?</p>', t).group(0)
t = t.replace(SUB0, '<p class="sub"><b>१.</b> कार्य चुनें &nbsp;→&nbsp; <b>२.</b> स्थान व तारीख़ &nbsp;→&nbsp; <b>३.</b> शुभ मुहूर्त व PDF (हिंदी / English)</p>', 1)
open(p, 'w', encoding='utf-8').write(t)

# ---------- muhurat.js ----------
p = f'{G}/muhurat/muhurat.js'; s = open(p, encoding='utf-8').read()
def once(a, b, tag):
    global s
    if tag in s: return
    assert s.count(a) == 1, ('anchor', tag, s.count(a)); s = s.replace(a, b, 1)
# पद्धति बॉक्स पहले बन्द (सरल) — खोलकर पढ़ सकते हैं
s = s.replace('$("howBox").innerHTML = paddhati(T, true);', '$("howBox").innerHTML = paddhati(T, false);')
# "अन्य शुभ दिन" पहले बन्द
s = s.replace('`<details class="all" open><summary>अन्य शुभ दिन', '`<details class="all"><summary>अन्य शुभ दिन')
# गृह / व्यापार / वाहन: जन्म विवरण वैकल्पिक — एक खुलने वाले डिब्बे में
once('    buildPersons(T);\n    $("howBox").innerHTML',
     '    buildPersons(T);\n    /*optp*/ if (T.grp === "o") { const pb = $("personsBox"), dt = document.createElement("details"); dt.className = "optp"; dt.innerHTML = "<summary>👤 जिनका कार्य है, उनका जन्म विवरण <small>वैकल्पिक — भरेंगे तो चन्द्र-बल व तारा-बल भी जाँचा जाएगा</small></summary>"; while (pb.firstChild) dt.appendChild(pb.firstChild); pb.appendChild(dt); }\n    $("howBox").innerHTML', '/*optp*/')
# परिणाम के बाद पंचांग की तारीखें
s = re.sub(r'    /\*pd-h\*/.*\n', '', s)
A = '    $("waBtn").addEventListener("click", () => {\n'
assert s.count(A) == 1, 'wa anchor'
s = s.replace(A, '    /*pd-h*/ if (window.__PD) window.__PD.after(T, out, res.map((x) => iso([x.y, x.m, x.d])), best.map((x) => iso([x.y, x.m, x.d])), plan.ranges.map((r) => [iso(ymd(r.from)), iso(ymd(r.to))]));\n' + A, 1)
E0 = 'कोई शुद्ध मुहूर्त नहीं मिला'
m = re.search(r'(if \(!res\.length\) \{ out\.innerHTML = `[^\n]*?' + E0 + r'[^\n]*?`;)( /\*pd-e\*/[^\n]*?;)?( return; \})', s)
assert m, 'empty branch'
s = s[:m.start()] + m.group(1) + ' /*pd-e*/ if (window.__PD) window.__PD.after(T, out, [], [], plan.ranges.map((r) => [iso(ymd(r.from)), iso(ymd(r.to))]));' + m.group(3) + s[m.end():]
open(p, 'w', encoding='utf-8').write(s)

# ---------- मुहूर्त का समय नहीं दिखाना (केवल तारीख, तिथि, नक्षत्र, मास) — आचार्य जी का निर्देश ----------
p = f'{G}/muhurat/muhurat.js'; s = open(p, encoding='utf-8').read()
def sub(pat, rep, tag, flags=0):
    global s
    n = len(re.findall(pat, s, flags))
    if n == 0: assert tag in s, ('notime', tag); return
    s = re.sub(pat, rep, s, count=1, flags=flags)
sub(r'\n        <p class="mc-best">⭐ सर्वोत्तम समय: \$\{bestLine\(x\)\}</p>\n        <p class="mc-all">[^\n]*\n        \$\{timeline\(T, x, x\.b, z\)\}', '${/*nt-c*/""}', '/*nt-c*/')
sub(r'<details class="mc-det"><summary>[^<]*</summary>\n\s*\$\{x\.r\.wins\.map\(\(w\) => winHtml\(T, w, z, x\.r\.di\.rise, x\.r\.di\)\)\.join\(""\)\}\n',
    '<details class="mc-det"><summary>शास्त्रीय जाँच देखें</summary>${/*nt-d*/""}\n', '/*nt-d*/')
sub(r'<td>⭐ \$\{bestLine\(x\)\}<br><small>पूर्ण: [^<]*</small></td>', '${/*nt-r*/""}', '/*nt-r*/')
sub(r'<th>सर्वोत्तम समय</th>', '<!--nt-h-->', '<!--nt-h-->')
sub(r'\n      <p class="legend">[^\n]*</p>', ' <!--nt-l-->', '<!--nt-l-->')
sub(r'\\n⭐ \$\{tm\(x\.b\.s, z\)\} – \$\{tm\(x\.b\.e, z\)\}\$\{x\.b\.sign != null \? " · " \+ RASHI\[x\.b\.sign\] \+ " लग्न" : ""\}\$\{x\.b\.ch \? " · " \+ CH_HI\[x\.b\.ch\] \+ " चौघड़िया" : ""\}', '${/*nt-w*/""}', '/*nt-w*/')
open(p, 'w', encoding='utf-8').write(s)

# कुंडली मुहूर्त: समय नहीं, केवल दिन (स्क्रीन व कॉपी)
p = f'{G}/kundli/js/muhurta-ui.js'; s = open(p, encoding='utf-8').read()
A1 = '    const wins = r.wins.map((w) => `<li><b>${fmtT(w.start, di)} – ${fmtT(w.end, di)}</b> · ${J.NAKSHATRA[w.nk]} · ${tName(w.t)}\n      <div class="mu-lag">${w.lag.filter((l) => (l.end - l.start) * 1440 >= 10).map((l) => `<span class="${T.lg && T.lg.includes(l.sign) ? "g" : T.lm && T.lm.includes(l.sign) ? "m" : ""}">${J.RASHI[l.sign]} ${fmtT(l.start, di)}–${fmtT(l.end, di)}</span>`).join("")}</div></li>`).join("");'
B1 = '    const wins = /*nt-k*/ r.wins.slice(0, 1).map((w) => `<li>${J.NAKSHATRA[w.nk]} · ${tName(w.t)}</li>`).join("");'
if '/*nt-k*/' not in s:
    assert s.count(A1) == 1, 'kundli dayCard'; s = s.replace(A1, B1, 1)
A2 = '      const w = r.wins.map((x) => `${strip(fmtT(x.start, r.di))}–${strip(fmtT(x.end, r.di))}`).join(", ");\n      lines.push(`${r.grade === "uttam" ? "⭐" : "•"} ${r.di.d} ${L2(GM[m - 1])} (${L2(VAAR[r.di.wd])}) — ${w} · '
B2 = '      /*nt-kc*/ lines.push(`${r.grade === "uttam" ? "⭐" : "•"} ${r.di.d} ${L2(GM[m - 1])} (${L2(VAAR[r.di.wd])}) — '
if '/*nt-kc*/' not in s:
    assert s.count(A2) == 1, 'kundli copy'; s = s.replace(A2, B2, 1)
s = s.replace('नीचे तिथि, समय व लग्न खुलेंगे।', 'नीचे शुभ तिथियाँ खुलेंगी।')
s = s.replace('click a number to open the dates, times and Lagna below.', 'click a number to open the auspicious dates below.')
open(p, 'w', encoding='utf-8').write(s)

# ---------- कुंडली: PDF की भाषा चुनें ----------
p = f'{G}/kundli/js/app.js'; s = open(p, encoding='utf-8').read()
s = re.sub(r'\s*/\*plang\*/.*?/\*/plang\*/', '', s, flags=re.S)
A = '    m.querySelector(".pm-x").onclick = close;\n'
assert s.count(A) == 1, 'printMenu'
s = s.replace(A, A + '''    /*plang*/ { const cur = window.I18N && window.I18N.lang === "en" ? "en" : "hi", row = document.createElement("div"); row.className = "pm-lang"; row.style.cssText = "display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:0 0 12px;font-weight:600";
      row.innerHTML = `<span>${tt("PDF की भाषा:", "PDF language:")}</span><button type="button" data-l="hi" style="padding:7px 16px;border-radius:999px;border:1.5px solid #7a1520;cursor:pointer;font-weight:700">हिंदी</button><button type="button" data-l="en" style="padding:7px 16px;border-radius:999px;border:1.5px solid #1f4e79;cursor:pointer;font-weight:700">English</button>`;
      row.querySelectorAll("button").forEach((b) => { const on = b.dataset.l === cur; b.style.background = on ? (b.dataset.l === "en" ? "#1f4e79" : "#7a1520") : "#fff"; b.style.color = on ? "#fff" : (b.dataset.l === "en" ? "#1f4e79" : "#7a1520");
        b.onclick = () => { if (b.dataset.l === cur) return; const sw = document.querySelector(`[data-setlang="${b.dataset.l}"]`); close(); if (sw) sw.click(); setTimeout(printMenu, 400); }; });
      const h3 = m.querySelector(".pm-box h3"); if (h3) h3.after(row); } /*/plang*/
''', 1)
open(p, 'w', encoding='utf-8').write(s)
print('portal patch ok', V)
