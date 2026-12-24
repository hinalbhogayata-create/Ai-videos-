#!/usr/bin/env python3
"""One PDF standard (tools/pdf/npdf.js, same look as the Vastu PDF) for the muhurat portal. Idempotent.
Usage: apply.py <gh-pages worktree>"""
import json, sys, os, re, shutil
G = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
# English PDF dictionary (en_dict.txt) → embedded in npdf.js
_d = {}
for _l in open(f'{HERE}/en_dict.txt', encoding='utf-8'):
    for _kv in _l.strip().split('|'):
        if '=' in _kv: _k, _v = _kv.split('=', 1); _d[_k.strip()] = _v.strip()
_n = open(f'{HERE}/npdf.js', encoding='utf-8').read()
_n2 = re.sub(r'var EN_D = ".*?", EN_M', lambda m: 'var EN_D = ' + json.dumps('|'.join(k + '=' + v for k, v in _d.items()), ensure_ascii=False) + ', EN_M', _n, count=1)
assert 'var EN_D = ' in _n2
if _n2 != _n: open(f'{HERE}/npdf.js', 'w', encoding='utf-8').write(_n2)
shutil.copyfile(f'{HERE}/npdf.js', f'{G}/kundli/js/npdf.js')
V = str(int(os.path.getmtime(f'{HERE}/npdf.js')))
# muhurat page: load the library
p = f'{G}/muhurat/index.html'; t = open(p, encoding='utf-8').read()
t = re.sub(r'<script src="/kundli/js/npdf.js[^"]*"></script>\n?', '', t)
t = t.replace('<script src="cities.js"', f'<script src="/kundli/js/npdf.js?v={V}"></script>\n<script src="cities.js"', 1)
t = re.sub(r'muhurat\.js\?v=[0-9a-z]+', 'muhurat.js?v=' + V, t)
if '.pdfb' not in t:
    t = t.replace('</head>', '<style>.pdfb{background:#7a1520!important;color:#fff!important;border-color:#7a1520!important}.pdfrow{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:0 0 10px}.pmsg{margin:6px 0 0;font-size:14px}.pmsg:empty{display:none}.pmsg a{color:#c43e00;font-weight:700}</style>\n</head>', 1)
open(p, 'w', encoding='utf-8').write(t)
# muhurat page: a clear "from date – to date" choice
OWN0 = '<label class="check"><input type="checkbox" id="ownRange" /> अपनी अवधि स्वयं चुनें <small>Choose my own dates</small></label>'
OWN1 = '<label class="check own"><input type="checkbox" id="ownRange" /> <span>📅 <b>तारीख़ से तारीख़ तक</b> मुहूर्त देखें <small>Choose dates · From – To</small></span></label>'
t = re.sub(r'<label class="check[^"]*"><input type="checkbox" id="ownRange" />.*?</label>', lambda m: OWN1, t, count=1, flags=re.S)
Q0 = '<label>कब तक <small>To</small><input type="date" id="mTo" /></label>\n    </div>'
if 'class="qk"' not in t and Q0 in t:
    t = t.replace(Q0, Q0 + '\n    <div class="qk" id="ownQk"><span>झट से चुनें:</span><button type="button" data-mo="1">1 मास</button><button type="button" data-mo="2">2 मास</button><button type="button" data-mo="3">3 मास</button><button type="button" data-mo="6">6 मास</button></div>', 1)
t = t.replace('Poppins:wght@300;400;500&', 'Poppins:wght@300;400;500;600;700&')
t = re.sub(r'<style>label\.check\.own.*?</style>\n?', '', t, flags=re.S)
t = re.sub(r'<style id="npdfx">.*?</style>\n?', '', t, flags=re.S)
t = t.replace('</head>', '<style id="npdfx">label.check.own{display:flex;align-items:center;gap:10px;margin:12px 0 4px;padding:12px 14px;border-radius:14px;border:1.5px solid #d9ad3c;background:linear-gradient(110deg,#fff8e7,#fdeec8);font-size:15.5px;line-height:1.4;color:#3a2414}label.check.own input{flex:none;width:20px;height:20px;accent-color:#7a1520}label.check.own small{display:block;color:#8a6a4a}.qk{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:4px 0 10px;font-size:13px;color:#6a4a32}.qk button{all:unset;cursor:pointer;padding:5px 12px;border-radius:999px;background:#7a1520;color:#fff;font-weight:600;font-size:13px;touch-action:manipulation}#ownBox[hidden]+.qk{display:none}.mc-date b{font-family:Poppins,sans-serif!important;font-weight:700!important;font-size:2.1rem!important;letter-spacing:-.02em;font-variant-numeric:lining-nums}.mc-date span{font-size:.92rem!important;font-weight:600}.mc-date em{font-size:.85rem!important}.mc-date small{font-family:Poppins,sans-serif;font-size:.68rem!important}.tile .skl{display:block;margin-top:4px;font-size:.72rem;color:#7a1520;font-weight:600}</style>\n</head>', 1)
open(f'{G}/muhurat/index.html', 'w', encoding='utf-8').write(t)
# muhurat.js: PDF in results and in the day panchang
p = f'{G}/muhurat/muhurat.js'; s = open(p, encoding='utf-8').read()
s = re.sub(r'\n?\s*/\*npdf-r\*/.*?/\*/npdf-r\*/', '', s, flags=re.S)
s = re.sub(r'\n?\s*/\*npdf-p\*/.*?/\*/npdf-p\*/', '', s, flags=re.S)
# Hindu month on every muhurat: amant and purnimant
HD0 = 'const hinduDate = (x) => { const w = x.r.wins[0], f = x.r.di.flags; return `${MASA[f.month]}${f.adhika ? " (अधिक)" : ""} ${tithiName(w.t)} · ${NAK[w.nk]} नक्षत्र`; };'
HD1 = 'const hinduDate = (x) => { const w = x.r.wins[0], f = x.r.di.flags, pu = w.t > 15 ? (f.month + 1) % 12 : f.month; return `${tithiName(w.t)} · ${NAK[w.nk]} नक्षत्र · ${MASA[f.month]}${f.adhika ? " (अधिक)" : ""} मास (अमान्त) / ${MASA[pu]} मास (पूर्णिमान्त)`; };'
if HD0 in s: s = s.replace(HD0, HD1, 1)
assert HD1 in s, 'hinduDate'
R = open(f'{HERE}/muhurat_js_render.js', encoding='utf-8').read().rstrip()
A = '    $("waBtn").addEventListener("click", () => {\n      const txt = `🕉️ ${tileName(T)} — शुभ मुहूर्त'
assert s.count(A) == 1, 'render anchor'
s = s.replace(A, R + '\n' + A, 1)
Pn = open(f'{HERE}/muhurat_js_panchang.js', encoding='utf-8').read().rstrip()
B = '    box.querySelectorAll(".chip").forEach((b) => b.addEventListener("click", () => { showTab("tabMuhurat"); choose(b.dataset.t); }));'
assert s.count(B) == 1, 'panchang anchor'
s = s.replace(B, B + '\n' + Pn, 1)
J0 = '    CUR = T;\n'
J1 = '    CUR = T;\n    /*own*/ $("ownRange").checked = !["child", "preg"].includes(WHO[T.id]); $("ownBox").hidden = !$("ownRange").checked;\n'
if '/*own*/' not in s: s = s.replace(J0, J1, 1)
T0 = '$("mTo").value = iso(ymd(jdOf(...todayArr()) + 180));'
s = s.replace(T0, '$("mTo").value = iso(ymd(jdOf(...todayArr()) + 60));')
Q1 = '    ["mFrom", "mTo"].forEach((id) => $(id).addEventListener("change", refresh));\n'
if '/*qk*/' not in s:
    s = s.replace(Q1, Q1 + '    /*qk*/ document.querySelectorAll("#ownQk button").forEach((b) => b.addEventListener("click", () => { const f = $("mFrom").value || iso(todayArr()); $("mFrom").value = f; const [y, m, d] = f.split("-").map(Number), dt = new Date(Date.UTC(y, m - 1 + +b.dataset.mo, d)); $("mTo").value = dt.toISOString().slice(0, 10); refresh(); }));\n', 1)
assert '/*own*/' in s and '/*qk*/' in s, 'own range js'
# 16 sanskars: one calculation only, per Naimittik Karma Prakash, in the sanskar paddhati
SKL = '["garbhadhan", "pumsavan", "simant", "jatakarma", "namkaran", "nishkraman", "annaprashan", "mundan", "karnavedh", "vidyarambh", "upanayan", "keshant", "samavartan", "antyeshti"]'
s = re.sub(r'    /\*sk\*/.*\n', '', s)
s = re.sub(r'  /\*skt\*/.*\n', '', s)
SK0 = '  function choose(id) {\n    const T = M.byId[id]; if (!T) return;\n'
assert SK0 in s, 'choose anchor'
s = s.replace(SK0, '  function choose(id) {\n    /*sk*/ if (' + SKL + '.includes(id)) return;\n    const T = M.byId[id]; if (!T) return;\n', 1)
TG = '  $("typeGrid").querySelectorAll(".tile").forEach((b) => b.addEventListener("click", () => choose(b.dataset.t)));\n'
assert TG in s, 'tile anchor'
s = s.replace(TG, TG + '  /*skt*/ $("typeGrid").querySelectorAll(".tile").forEach((b) => { if (' + SKL + '.includes(b.dataset.t)) b.remove(); }); { const tl = $("typeGrid").querySelector(".tiles"); if (tl) tl.insertAdjacentHTML("beforeend", \'<a class="tile info" href="/granthalaya/sanskar-paddhati/"><span class="ti">📜</span><b>अन्य सभी संस्कार</b><small>मुहूर्त व पूजा-विधि — संस्कार पद्धति में (श्रीनैमित्तिककर्मप्रकाश)</small></a>\'); }\n', 1)
assert s.count('/*sk*/') == 1 and s.count('/*skt*/') == 1, 'sanskar tiles'
open(p, 'w', encoding='utf-8').write(s)
# sanskar-paddhati page (built by tools/sanskar/build.py) also uses npdf.js: refresh its version
p = f'{G}/granthalaya/sanskar-paddhati/index.html'
if os.path.exists(p):
    t = open(p, encoding='utf-8').read(); t2 = re.sub(r'npdf\.js\?v=[0-9a-z]+', 'npdf.js?v=' + V, t)
    if t2 != t: open(p, 'w', encoding='utf-8').write(t2)
# kundli: load npdf.js, standard social block on the last page of both kundli PDFs, no email in the PDF
p = f'{G}/kundli/index.html'; t = open(p, encoding='utf-8').read()
t = re.sub(r'<script src="js/npdf.js[^"]*"></script>\n?', '', t)
t = t.replace('</body>', f'<script src="js/npdf.js?v={V}"></script>\n</body>', 1)
t = re.sub(r'book\.js\?v=[0-9a-z]+', 'book.js?v=' + V, t)
open(p, 'w', encoding='utf-8').write(t)
p = f'{G}/kundli/js/book.js'; t = open(p, encoding='utf-8').read()
t = re.sub(r'(📧 )?[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,} · ', '', t)
END = 'www.niyatiweddings.co.uk/kundli</p>`;'
t = t.replace(END, 'www.niyatiweddings.co.uk/kundli · WhatsApp 07459088180</p>${window.NPDF ? NPDF.sbar() : ""}`;')
t = t.replace('WhatsApp +44 7741 922710', 'WhatsApp 07459088180')
t = t.replace('NPDF.sbar()', 'NPDF.sbar(window.I18N && window.I18N.lang === "en")')
assert 'NPDF.sbar(window.I18N' in t, 'kundli tail'
open(p, 'w', encoding='utf-8').write(t)
# kundli muhurta: PDF button + amant / purnimant month on every day card
p = f'{G}/kundli/js/muhurta-ui.js'; t = open(p, encoding='utf-8').read()
t = re.sub(r'\n?\s*/\*npdf-k\*/.*?/\*/npdf-k\*/', '', t, flags=re.S)
K = open(f'{HERE}/kundli_mu.js', encoding='utf-8').read().rstrip()
KA = '    const cp = $("muCopy");'
assert t.count(KA) == 1, 'kundli anchor'
t = t.replace(KA, K + '\n' + KA, 1)
D0 = '${L2(MASA[masa.idx])}${masa.adhika ? tt(" (अधिक)", " (adhika)") : ""} · ${tName(w0.t)}</span>'
D1 = '${tName(w0.t)} · ${L2(MASA[masa.idx])}${masa.adhika ? tt(" (अधिक)", " (adhika)") : ""} ${tt("मास (अमान्त)", "(amanta)")} / ${L2(MASA[w0.t > 15 ? (masa.idx + 1) % 12 : masa.idx])} ${tt("मास (पूर्णिमान्त)", "(purnimanta)")}</span>'
if D0 in t: t = t.replace(D0, D1, 1)
assert D1 in t, 'kundli masa'
KS = '["garbhadhan", "pumsavan", "simant", "namkaran", "nishkraman", "annaprashan", "mundan", "karnavedh", "vidyarambh", "upanayan", "keshant"]'
F0 = '  $("muForm").addEventListener("submit", async (e) => {\n    e.preventDefault();\n'
t = re.sub(r'    /\*sk\*/.*\n', '', t)
O0 = '${M.TYPES.filter((t) => t.grp === "s").map(opt).join("")}</optgroup>'
O1 = '${M.TYPES.filter((t) => t.id === "vivah").map(opt).join("")}</optgroup>'
t = t.replace(O0, O1)
assert O1 in t, 'kundli options'
R0 = '    const rows = T0 && T0.calc ? [T0] : M.CALC;\n'
if '/*skr*/' not in t: t = t.replace(R0, '    const rows = (T0 && T0.calc ? [T0] : M.CALC).filter((T) => !' + KS + '.includes(T.id)); /*skr*/\n', 1)
assert '/*sk*/' not in t and '/*skr*/' in t, 'kundli sanskar'
open(p, 'w', encoding='utf-8').write(t)
p = f'{G}/kundli/index.html'; t = open(p, encoding='utf-8').read()
t = re.sub(r'muhurta-ui\.js\?v=[0-9a-z]+', 'muhurta-ui.js?v=' + V, t); open(p, 'w', encoding='utf-8').write(t)
print('pdf standard applied (muhurat)')
# 💍 विवाह मुहूर्त — पंचांग आधारित (third tab of the muhurat portal; source in tools/muhurat/)
MU = os.path.join(os.path.dirname(HERE), 'muhurat')
for f in ('vivah_p.js', 'vivah_panchang.js'): shutil.copyfile(f'{MU}/{f}', f'{G}/muhurat/{f}')
VV = str(int(max(os.path.getmtime(f'{MU}/vivah_p.js'), os.path.getmtime(f'{MU}/vivah_panchang.js'))))
p = f'{G}/muhurat/index.html'; t = open(p, encoding='utf-8').read()
t = re.sub(r'\s*<button type="button" data-tab="tabVivah">.*?</button>', '', t)
TB = '<button type="button" data-tab="tabPanchang">📅 दैनिक पंचांग</button>'
assert TB in t, 'vivah tab anchor'
t = t.replace(TB, TB + '\n  <button type="button" data-tab="tabVivah">💍 विवाह मुहूर्त (पंचांग)</button>', 1)
t = re.sub(r'<main class="wrap" id="tabVivah" hidden></main>\n?', '', t)
t = t.replace('<datalist id="cityList">', '<main class="wrap" id="tabVivah" hidden></main>\n<datalist id="cityList">', 1)
t = re.sub(r'<script src="vivah_(panchang|p)\.js[^"]*"></script>\n?', '', t)
t = re.sub(r'(<script src="muhurat\.js\?v=[0-9a-z]+"></script>\n?)', lambda m: m.group(1).rstrip('\n') + f'\n<script src="vivah_panchang.js?v={VV}"></script>\n<script src="vivah_p.js?v={VV}"></script>\n', t, count=1)
t = t.replace('<nav class="mtabs" role="tablist">', '<nav class="mtabs" role="tablist" style="flex-wrap:wrap">', 1)
assert 'vivah_p.js' in t and 'id="tabVivah"' in t, 'vivah page'
open(p, 'w', encoding='utf-8').write(t)
p = f'{G}/muhurat/muhurat.js'; s = open(p, encoding='utf-8').read()
S0 = '$("tabMuhurat").hidden = id !== "tabMuhurat"; $("tabPanchang").hidden = id !== "tabPanchang";'
if '/*vt*/' not in s:
    assert S0 in s, 'showTab anchor'
    s = s.replace(S0, S0 + ' /*vt*/ if ($("tabVivah")) $("tabVivah").hidden = id !== "tabVivah";', 1)
    s = s.replace('  // ---------- tabs ----------\n', '  // ---------- tabs ----------\n  /*mh*/ window.__MH = { placeBox, placeOf };\n', 1)
assert '/*vt*/' in s and '/*mh*/' in s, 'vivah js'
open(p, 'w', encoding='utf-8').write(s)
# 💍 विवाह: वर-कन्या का बल — आचार्य जी की विधि (दोनों का चन्द्र, वर का सूर्य, कन्या का गुरु — केवल 4, 8, 12 वर्ज्य; तारा नहीं)
V48 = ('    /*v48*/ if (role === "var" || role === "kanya") { const c4 = house(mid.moonSign), o = { chandra: [4, 8, 12].includes(c4) ? "bad" : "ok", chH: c4 };'
       ' const g = house(role === "kanya" ? res.di.flags.jupSign : res.di.flags.sunSignNow); if (role === "kanya") { o.guru = [4, 8, 12].includes(g) ? "bad" : "ok"; o.guruH = g; } else { o.surya = [4, 8, 12].includes(g) ? "bad" : "ok"; o.suryaH = g; } return o; }\n')
HL = '    const house = (sign) => ((sign - person.rashi + 12) % 12) + 1;\n'
for p in (f'{G}/namkaran/lib/muhurta.js', f'{G}/kundli/js/muhurta.js'):
    t = open(p, encoding='utf-8').read()
    t = re.sub(r'    /\*v48\*/.*\n', '', t)
    assert t.count(HL) == 1, 'personBala ' + p
    t = t.replace(HL, HL + V48, 1)
    open(p, 'w', encoding='utf-8').write(t)
p = f'{G}/muhurat/muhurat.js'; s = open(p, encoding='utf-8').read()
s = s.replace('vivah: "मुहूर्त चिन्तामणि — विवाह प्रकरण (वर का सूर्य-बल, कन्या का गुरु-बल, दोनों का चन्द्र-बल व तारा-बल)"',
              'vivah: "मुहूर्त चिन्तामणि — विवाह प्रकरण; वर-कन्या का बल: दोनों की राशि से चन्द्र, वर की राशि से सूर्य, कन्या की राशि से गुरु — 4, 8, 12वें स्थान में न हो"')
open(p, 'w', encoding='utf-8').write(s)
for p in (f'{G}/muhurat/index.html', f'{G}/kundli/index.html', f'{G}/granthalaya/sanskar-paddhati/index.html'):
    if os.path.exists(p):
        t = open(p, encoding='utf-8').read(); t = re.sub(r'muhurta\.js\?v=[0-9a-z]+', 'muhurta.js?v=' + VV, t); open(p, 'w', encoding='utf-8').write(t)

# WhatsApp button in the kundli book PDF message (idempotent)
p = f'{G}/kundli/js/book.js'; t = open(p, encoding='utf-8').read()
t = re.sub(r'\n?\s*/\*wa-k\*/.*?/\*/wa-k\*/', '', t, flags=re.S)
A = '    if (sb) sb.onclick = () => navigator.share({ files: [file], title: fname }).catch(() => {});\n'
assert t.count(A) == 1
t = t.replace(A, A + '    /*wa-k*/ if (window.NPDF && NPDF.wa) NPDF.wa(blob, fname, box.querySelector(".bkv-msg-acts") || box, tt("h", "e") === "e"); /*/wa-k*/\n')
open(p, 'w', encoding='utf-8').write(t)
print('wa: kundli book')

# iPhone/iPad: kundli PDF अपने-आप अलग Safari पेज (blob: पता) में न खुले — WhatsApp में केवल PDF जाए (idempotent)
p = f'{G}/kundli/js/book.js'; t = open(p, encoding='utf-8').read()
A = '    document.body.appendChild(a); a.click(); a.remove();\n    setTimeout(() => URL.revokeObjectURL(url), 60000);'
B = '    if (!(/iPhone|iPad|iPod/.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1))) { document.body.appendChild(a); a.click(); a.remove(); } /*ios-nb*/\n    setTimeout(() => URL.revokeObjectURL(url), 60000);'
if '/*ios-nb*/' not in t:
    assert t.count(A) == 1, 'book saveBlob'
    t = t.replace(A, B)
open(p, 'w', encoding='utf-8').write(t)
