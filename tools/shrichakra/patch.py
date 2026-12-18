#!/usr/bin/env python3
"""श्रीचक्र नित्यार्चन: (१) गुरुपादुका मन्त्र — षोडशी जप, ललितासहस्रनाम व त्रिशती से पहले पूरे लिखे हुए;
(२) न्यास के चित्र (देहरक्षा, ऋष्यादिन्यास, करन्यास, षडङ्गन्यास) नए रूप में (figs.py); बाकी चित्र जैसे हैं।
Idempotent. Usage: patch.py <gh-pages worktree>"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figs as F
G = sys.argv[1]; P = f'{G}/granthalaya/shrichakra-nityarchan/index.html'
s = open(P, encoding='utf-8').read()

# ---- १. न्यास के चित्र: उसी .fig के SVG की जगह नया SVG ----
def figs(s):
    out = []
    for m in re.finditer(r'<div class="fig">', s):
        i, d = m.start(), 0
        for t in re.finditer(r'<div\b|</div>', s[i:]):
            d += 1 if t.group(0).startswith('<div') else -1
            if d == 0: out.append((i, i + t.end())); break
    return out
n = 0
for i, j in reversed(figs(s)):
    if '<svg' not in s[i:j]: continue
    h = s.rfind('<h3', 0, i); title = re.sub(r'<[^>]+>', '', s[h:s.find('</h3>', h)])
    key = next((k for k in F.FIGS if k in title), None)
    if not key: continue
    blk = s[i:j]; a = blk.find('<svg'); b = blk.find('</svg>', a) + 6
    blk = blk[:a] + F.FIGS[key]() + blk[b:]
    s = s[:i] + blk + s[j:]; n += 1
assert n == 4, f'figs {n}'

# ---- २. गुरुपादुका मन्त्र ----
h = s.find('id="saparya-5"'); assert h > 0
blk = s[h:s.find('<h3', h + 10)]
MT = [x for x in re.findall(r'<p class="mt">.*?</p>', blk, re.S) if 'श्रीपादुकां पूजयामि' in x]
assert len(MT) == 3, 'paduka'
VB = lambda t: f'<div class="box" style="background:#FFF6DC;border:1.5pt solid #E5A43B"><p style="font-size:15.5pt;line-height:1.55;color:#4A2E05;margin:0"><b><span style="color:#C0430A">❖ विधि:</span></b> {t}</p></div>'
TXT = 'ये तीनों गुरुपादुका-मन्त्र पढ़ें — मृगी मुद्रा से सिर पर पादुका-पूजन की भावना करें, फिर आगे का पाठ आरम्भ करें।'
def pblock(hid, title):
    return f'<!--gp:{hid}--><h3 class="band" id="{hid}">✿ {title}</h3> ' + ' '.join(MT) + ' ' + VB(TXT) + f'<!--/gp:{hid}--> '
s = re.sub(r'<!--gp:([a-z0-9-]+)-->.*?<!--/gp:[a-z0-9-]+--> ', lambda m: '<h3 class="band" id="jap-0">-</h3> ' if m.group(1) == 'jap-0' else '', s, flags=re.S)

# (क) षोडशी जप — पहला चरण: शीर्षक "गुरुपादुका मन्त्रः", पूरे मन्त्र
j0 = s.find('id="jap-0"'); assert j0 > 0
hs = s.rfind('<h3', 0, j0); j1 = s.find('<h3', j0 + 10)
s = s[:hs] + pblock('jap-0', '१. गुरुपादुका मन्त्रः') + s[j1:]
s = s.replace('data-go="jap-0">१. गुरुपादुका स्मरण</a>', 'data-go="jap-0">१. गुरुपादुका मन्त्रः</a>')
# (ख) ललितासहस्रनाम व (ग) त्रिशती — विनियोग से पहले
for v, hid in (('sahasranam', 'sahasranam-gp'), ('trishati', 'trishati-gp')):
    a = s.find(f'id="{v}-0"'); assert a > 0
    a = s.rfind('<h3', 0, a)
    s = s[:a] + pblock(hid, 'गुरुपादुका मन्त्रः') + s[a:]
    c = f'<a class="chip" href="#{v}" data-go="{hid}">गुरुपादुका मन्त्रः</a>'
    if c not in s:
        f = f'<a class="chip" href="#{v}" data-go="{v}-0">'; assert s.count(f) == 1, f; s = s.replace(f, c + f)
assert 'गुरुपादुका स्मरण' not in s
open(P, 'w', encoding='utf-8').write(s)
print('shrichakra ok, new figs:', n)
