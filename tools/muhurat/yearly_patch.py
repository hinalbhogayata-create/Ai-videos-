#!/usr/bin/env python3
"""मुहूर्त पोर्टल में "📆 पंचांग 2026–2030" टैब — UK या भारत के अनुसार कई वर्ष एक साथ।
yearly_gen.js (node) से डेटा बनता है, yearly.js दिखाता है। Idempotent. Usage: yearly_patch.py <gh-pages worktree>"""
import os, re, shutil, subprocess, sys
G = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
FROM, TO = '2026', '2030'
dst = f'{G}/muhurat/yearly_data.js'
r = subprocess.run(['node', f'{HERE}/yearly_gen.js', os.path.abspath(G), FROM, TO], capture_output=True, text=True)
assert r.returncode == 0 and os.path.exists(dst), r.stderr[-500:]
shutil.copyfile(f'{HERE}/yearly.js', f'{G}/muhurat/yearly.js')
V = str(int(max(os.path.getmtime(f'{HERE}/{f}') for f in ('yearly.js', 'yearly_gen.js', 'yearly_patch.py'))))

p = f'{G}/muhurat/index.html'; t = open(p, encoding='utf-8').read()
BTN = '<button type="button" data-tab="tabYearly">📆 पंचांग ' + FROM + '–' + TO + '</button>'
t = re.sub(r'\s*<button type="button" data-tab="tabYearly">[^<]*</button>', '', t)
a = '<button type="button" data-tab="tabVivah">💍 विवाह मुहूर्त (पंचांग)</button>'
assert a in t; t = t.replace(a, a + '\n  ' + BTN, 1)
t = re.sub(r'\n?<main class="wrap" id="tabYearly" hidden></main>', '', t)
a = '<main class="wrap" id="tabVivah" hidden></main>'
assert a in t; t = t.replace(a, a + '\n<main class="wrap" id="tabYearly" hidden></main>', 1)
t = re.sub(r'<script src="yearly_(data|)\.?js[^"]*"></script>\n?', '', t)
t = re.sub(r'<script src="yearly(_data)?\.js[^"]*"></script>\n?', '', t)
a = re.search(r'<script src="panchang_p\.js\?v=[0-9a-z]+"></script>', t).group(0)
t = t.replace(a, a + f'\n<script src="yearly_data.js?v={V}"></script>\n<script src="yearly.js?v={V}"></script>', 1)
CSS = ('.mtabs{grid-template-columns:repeat(4,1fr)!important}'
       '@media(max-width:520px){.mtabs{grid-template-columns:1fr 1fr!important}.mtabs button[data-tab="tabVivah"]{grid-column:auto!important}}')
t = re.sub(r'<style id="yrTabs">.*?</style>\n?', '', t, flags=re.S)
t = t.replace('</head>', f'<style id="yrTabs">{CSS}</style>\n</head>', 1)
open(p, 'w', encoding='utf-8').write(t)

p = f'{G}/muhurat/muhurat.js'; s = open(p, encoding='utf-8').read()
a = '/*vt*/ if ($("tabVivah")) $("tabVivah").hidden = id !== "tabVivah";'
if '/*yr*/' not in s:
    assert s.count(a) == 1; s = s.replace(a, a + ' /*yr*/ if ($("tabYearly")) $("tabYearly").hidden = id !== "tabYearly";', 1)
open(p, 'w', encoding='utf-8').write(s)
print('yearly tab ok', os.path.getsize(dst))
