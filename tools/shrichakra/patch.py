#!/usr/bin/env python3
"""श्रीचक्र नित्यार्चन: (१) गुरुपादुका मन्त्र — षोडशी जप, ललितासहस्रनाम व त्रिशती से पहले पूरे लिखे हुए;
(२) बनाए गए चित्र (.fig में SVG) हटाएँ। Idempotent. Usage: patch.py <gh-pages worktree>"""
import re, sys
G = sys.argv[1]; P = f'{G}/granthalaya/shrichakra-nityarchan/index.html'
s = open(P, encoding='utf-8').read()

# ---- १. चित्र हटाएँ: जिन .fig डिब्बों में SVG है ----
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
    if '<svg' in s[i:j]: s = s[:i] + s[j:]; n += 1
s = s.replace('(अँगुलियों के नाम करन्यास के चित्र में देखें)', '(अँगुलियाँ: अङ्गुष्ठ, तर्जनी, मध्यमा, अनामिका, कनिष्ठिका)')

# ---- २. गुरुपादुका मन्त्र ----
h = s.find('id="saparya-5"'); assert h > 0
blk = s[h:s.find('<h3', h + 10)]
MT = [x for x in re.findall(r'<p class="mt">.*?</p>', blk, re.S) if 'श्रीपादुकां पूजयामि' in x]
assert len(MT) == 3 and all('श्रीपादुकां पूजयामि' in x for x in MT), 'paduka'
VB = lambda t: f'<div class="box" style="background:#FFF6DC;border:1.5pt solid #E5A43B"><p style="font-size:15.5pt;line-height:1.55;color:#4A2E05;margin:0"><b><span style="color:#C0430A">❖ विधि:</span></b> {t}</p></div>'
def pblock(hid, title):
    return (f'<!--gp:{hid}--><h3 class="band" id="{hid}">✿ {title}</h3> ' + ' '.join(MT) + ' ' +
            VB('पहले श्रीगुरु का स्मरण करके ये तीनों गुरुपादुका-मन्त्र पढ़ें — मृगी मुद्रा से सिर पर पादुका-पूजन की भावना करें, फिर आगे का पाठ आरम्भ करें।') + f'<!--/gp:{hid}--> ')
s = re.sub(r'<!--gp:[a-z-]+-->.*?<!--/gp:[a-z-]+--> ', '', s, flags=re.S)

# (क) षोडशी जप — पहला चरण "गुरुपादुका स्मरण": "फिर से पढ़ें" की जगह पूरे मन्त्र
OLD = 'सपर्याक्रम (भाग ६) के तीनों पादुका-मन्त्र फिर से पढ़ें।'
j0 = s.find('id="jap-0"'); assert j0 > 0
j1 = s.find('<h3', j0 + 10)
if OLD in s[j0:j1]:
    seg = s[j0:j1]
    hs = seg.find('</h3>') + 5
    seg = seg[:hs] + ' ' + ' '.join(MT) + ' ' + VB('जप से पहले श्रीगुरु का स्मरण करके ये तीनों गुरुपादुका-मन्त्र पढ़ें (मृगी मुद्रा से सिर पर पादुका-पूजन की भावना)।') + ' '
    s = s[:j0] + seg + s[j1:]
# (ख) ललितासहस्रनाम व (ग) त्रिशती — विनियोग से पहले
for v, hid in (('sahasranam', 'sahasranam-gp'), ('trishati', 'trishati-gp')):
    a = s.find(f'id="{v}-0"'); assert a > 0
    a = s.rfind('<h3', 0, a)
    s = s[:a] + pblock(hid, 'गुरुपादुका मन्त्रः') + s[a:]
    c = f'<a class="chip" href="#{v}" data-go="{hid}">गुरुपादुका मन्त्रः</a>'
    if c not in s:
        f = f'<a class="chip" href="#{v}" data-go="{v}-0">'; assert s.count(f) == 1, f; s = s.replace(f, c + f)
open(P, 'w', encoding='utf-8').write(s)
print('shrichakra ok, figs removed:', n)
