#!/usr/bin/env python3
"""One PDF standard (tools/pdf/npdf.js, same look as the Vastu PDF) for the muhurat portal. Idempotent.
Usage: apply.py <gh-pages worktree>"""
import sys, os, re, shutil
G = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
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
t = t.replace(END, 'www.niyatiweddings.co.uk/kundli · WhatsApp +44 7741 922710</p>${window.NPDF ? NPDF.sbar() : ""}`;')
assert 'NPDF.sbar()' in t, 'kundli tail'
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
open(p, 'w', encoding='utf-8').write(t)
p = f'{G}/kundli/index.html'; t = open(p, encoding='utf-8').read()
t = re.sub(r'muhurta-ui\.js\?v=[0-9a-z]+', 'muhurta-ui.js?v=' + V, t); open(p, 'w', encoding='utf-8').write(t)
print('pdf standard applied (muhurat)')
