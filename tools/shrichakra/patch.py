#!/usr/bin/env python3
"""श्रीचक्र नित्यार्चन: (१) गुरुपादुका मन्त्र — षोडशी जप, ललितासहस्रनाम व त्रिशती से पहले पूरे लिखे हुए;
(२) न्यास के सभी चित्र हटाए; द्वार, प्राणायाम, दीप व पुष्पाञ्जलि के चित्र नए सरल रूप में (figs.py)।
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
n = d = 0
for i, j in reversed(figs(s)):
    if '<svg' not in s[i:j]: continue
    h = s.rfind('<h3', 0, i); title = re.sub(r'<[^>]+>', '', s[h:s.find('</h3>', h)])
    if any(k in title for k in F.DROP):          # न्यास के चित्र: पूरा .fig हटाएँ
        s = s[:i] + s[j:]; d += 1; continue
    key = next((k for k in F.FIGS if k in title), None)
    assert key, title
    blk = s[i:j]
    lg = re.search(r'<table style="(?:margin:0 auto;)?border-collapse:collapse">.*?</table>', blk, re.S)
    cap = re.search(r'<p class="cap">.*?</p>', blk, re.S)
    # एक-स्तम्भ: ऊपर बड़ा चित्र, नीचे क्रम-सूची (यदि हो), फिर विवरण
    new = ('<div class="fig"><table style="width:100%;border-collapse:collapse"><tr><td style="text-align:center">' + F.FIGS[key]() + '</td></tr>'
           + ('<tr><td style="text-align:center">' + lg.group(0).replace('<table style="border-collapse:collapse">', '<table style="margin:0 auto;border-collapse:collapse">') + '</td></tr>' if lg else '')
           + '</table>' + (cap.group(0) if cap else '') + '</div>')
    s = s[:i] + new + s[j:]; n += 1
assert n == 4, f'figs {n}'
s = s.replace(' (अँगुलियों के नाम करन्यास के चित्र में देखें)', '')
assert not any(k in s for k in ('रेखाचित्र देखें', 'चित्र में देखें')), 'चित्र-संदर्भ'


# ---- २. गुरुपादुका मन्त्र ----
h = s.find('id="saparya-5"'); assert h > 0
blk = s[h:s.find('<h3', h + 10)]
MT = [x for x in re.findall(r'<p class="mt">.*?</p>', blk, re.S) if 'श्रीपादुकां पूजयामि' in x]
assert len(MT) == 3, 'paduka'
VB = lambda t: f'<div class="box" style="background:#FFF6DC;border:1.5pt solid #E5A43B"><p style="font-size:15.5pt;line-height:1.55;color:#4A2E05;margin:0"><b><span style="color:#C0430A">❖ विधि:</span></b> {t}</p></div>'
TXT = 'ये तीनों गुरुपादुका-मन्त्र पढ़ें — मृगी मुद्रा से सिर पर पादुका-पूजन की भावना करें, फिर आगे का पाठ आरम्भ करें।'
def pblock(hid, title):
    return f'<!--gp:{hid}--><h3 class="band" id="{hid}">✿ {title}</h3> ' + ' '.join(MT) + ' ' + VB(TXT) + f'<!--/gp:{hid}--> '
s = re.sub(r'<!--mdr-->.*?<!--/mdr-->', '', s, flags=re.S)  # मुद्रा-बॉक्स (mudra_patch बाद में फिर जोड़ता है)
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

# ---- ३. लगातार दोहराए गए अक्षर (जैसे "र र र …") के बाद गिनती ----
DNUM = lambda n: ''.join('०१२३४५६७८९'[int(c)] for c in str(n))
s = re.sub(r' <span class="rpt">\([^)]*\)</span>', '', s)
def _cnt(m):
    w, n = m.group(1), len(m.group(0).split())
    return m.group(0) + f' <span class="rpt">({w} — {DNUM(n)} बार)</span>'
def _mt(m):
    return re.sub(r'(?<![^\s>])([^\s<>]+)(?:\s+\1){2,}(?![^\s<])', _cnt, m.group(0))
s = re.sub(r'<p class="(?:mt|sl)">.*?</p>', _mt, s, flags=re.S)
if '.rpt{' not in s:
    s = s.replace('</style>', '.rpt{font-size:.72em;color:#a0522d;font-weight:600;white-space:nowrap}</style>', 1)
# दीप-चित्र का विवरण छोटा
s = s.replace('दीप-स्थापना (ऊपर से देखा गया चित्र): घी का दीपक देवी के दाहिने यानी आपके बाएँ, और तेल का दीपक देवी के बाएँ यानी आपके दाहिने रखें।', 'घी का दीपक आपके बाएँ, तेल का दीपक आपके दाहिने।')
open(P, 'w', encoding='utf-8').write(s)
print('shrichakra ok, figs:', n, 'nyasa removed:', d)
