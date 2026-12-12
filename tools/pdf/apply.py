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
print('pdf standard applied (muhurat)')
