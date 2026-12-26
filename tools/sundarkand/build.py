#!/usr/bin/env python3
"""granthalaya/sundarkand-katha/ — श्री सुन्दरकाण्ड कथा (किष्किन्धा पूर्व-कथा सहित)
मानस का पूरा मूल पाठ (चौपाई, छन्द, दोहा) + स्वतंत्र भावार्थ + प्रसंग-कथा + वाल्मीकि-प्रमाण + वक्ता-नोट + शिक्षा।
हिन्दी / English / ગુજરાતી। ताला, मेनू, फ़ुटर — nitya-tarpan-vidhi से (निर्णय-सिन्धु की तरह)।
Usage: build.py <gh-pages worktree>"""
import sys, os, re, json
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from c0 import P0
from c1 import P as P1, FOLDERS as F1
from c2 import P2
from c3 import P3
import tr_en, tr_gu
from vk0 import VK

G = sys.argv[1]
src = open(f'{G}/granthalaya/nitya-tarpan-vidhi/index.html', encoding='utf-8').read()
out = f'{G}/granthalaya/sundarkand-katha'; os.makedirs(out, exist_ok=True)
head_top = src[:src.index('<style>\n:root')]
nb_to_head = src[src.index('<!--nb-->'):src.index('</head>')]
b0 = src.index('<body>'); lk = src.index('document.getElementById("nLockF")', b0)
body_lock = src[b0:src.index('</script>', lk) + 9]
tail = src[src.index('<!--nf-->'):]
head_top = re.sub(r'<title>[^<]*</title>\n?', '', head_top)
head_top = head_top.replace('<meta name="viewport" content="width=device-width, initial-scale=1">',
 '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n<title>श्री सुन्दरकाण्ड कथा · Sundarkand Katha · Niyati</title>\n'
 '<link rel="apple-touch-icon" href="../aaj-ka-panchang/icon-180.png">\n<meta name="theme-color" content="#7a1d12">')

FOLDERS = [('पूर्व-कथा: किष्किन्धाकाण्ड', 'राम-हनुमान मिलन · सुग्रीव-मैत्री · हनुमान जी को ही क्यों चुना · मुद्रिका · सम्पाति · जामवंत')] + F1
for p in P1 + P2 + P3: p['f'] += 1
ALL = P0 + P1 + P2 + P3
ids = [p['id'] for p in ALL]; assert len(ids) == len(set(ids))
V = json.load(open(f'{H}/valmiki.json', encoding='utf-8'))
V['4.3.28'] = 'नानृग्वेदविनीतस्य नायजुर्वेदधारिणः ।\nनासामवेदविदुषः शक्यमेवं विभाषितुम् ॥४-३-२८॥'
M = json.load(open(f'{H}/manas.json', encoding='utf-8'))
EKN = {4: 'Kishkindha Kanda', 5: 'Sundara Kanda', 6: 'Yuddha Kanda', 7: 'Uttara Kanda'}
def esrc(h):
    for a, b in [('दोहा 33 के बाद, चौपाई 1', 'after doha 33, chaupai 1'), ('परम्परागत श्लोक (कथावाचकों में प्रचलित)', 'Traditional shloka (current among katha speakers)'),
                 ('(गीताप्रेस संस्करण का क्रम)', '(Gita Press numbering)'), ('वाल्मीकि रामायण, युद्धकाण्ड', 'Valmiki Ramayana, Yuddha Kanda'),
                 ('श्री हनुमान चालीसा (गोस्वामी तुलसीदास)', 'Shri Hanuman Chalisa (Goswami Tulsidas)'), ('श्री हनुमान चालीसा', 'Shri Hanuman Chalisa'),
                 ('श्रीमद्भगवद्गीता', 'Shrimad Bhagavad Gita'), ('श्रीमद्भागवत महापुराण', 'Shrimad Bhagavata Mahapurana'),
                 ('श्रीरामचरितमानस, सुन्दरकाण्ड, दोहा', 'Shri Ramcharitmanas, Sundarkand, doha'), ('श्रीरामचरितमानस, सुन्दरकाण्ड', 'Shri Ramcharitmanas, Sundarkand'), ('(फलश्रुति)', '(phalashruti)')]:
        h = h.replace(a, b)
    assert not re.search('[\u0900-\u097f]', h), h
    return h
KN = {4: 'किष्किन्धाकाण्ड', 5: 'सुन्दरकाण्ड', 6: 'युद्धकाण्ड', 7: 'उत्तरकाण्ड'}

def vtext(k, s, n):
    t = V[f'{k}.{s}.{n}'].replace('\\-', '').strip()
    t = re.sub(r'\s*॥[०-९\-]+॥\s*$', ' ॥', t)
    t = re.sub(r'\s+', ' ', t)
    # दो-दो पादों में तोड़ें
    t = t.replace(' । ', ' ।\n')
    return t

data = {'F': FOLDERS, 'P': [], 'mang': M['mang']}
for p in ALL:
    q = {k: p[k] for k in ('f', 'id', 't', 'k', 'n', 's') if k in p}
    q['b'] = {str(k): v for k, v in p.get('b', {}).items()}
    q['ma'] = p.get('ma', [])
    q['u'] = []
    for n in p.get('kd', []): q['u'].append(['kk', n])
    for n in p.get('d', []): q['u'].append(['sk', n])
    q['p'] = []
    for x in p['p']:
        if x[0] == 'v':
            q['p'].append({'t': vtext(x[1], x[2], x[3]), 's': f'वाल्मीकि रामायण, {KN[x[1]]} {x[2]}.{x[3]}', 'se': f'Valmiki Ramayana, {EKN[x[1]]} {x[2]}.{x[3]}', 'a': x[4]})
        else:
            q['p'].append({'t': x[1], 's': x[2], 'se': esrc(x[2]), 'a': x[3]})
    data['P'].append(q)
data['U'] = {'sk': M['u'], 'kk': M['kk']}
data['TR'] = {'en': tr_en.T, 'gu': tr_gu.T}
data['FT'] = {'en': tr_en.F, 'gu': tr_gu.F}
# श्री विनायकी टीका (मूल, OCR से शुद्ध) — इकाई-वार
data['VK'] = {'mang': VK['mang']}
# चौपाई ↔ टीका का क्रमिक मिलान (vk_align.json — हाथ से जाँचा हुआ); हर ब्लॉक = [पहली पंक्ति, अन्तिम पंक्ति, टीका-पाठ, सूचना आदि]
from align import items as _items
from pram_place import PLACE
AL = json.load(open(f'{H}/vk_align.json', encoding='utf-8'))
data['AL'] = {'kk': {}, 'sk': {}}
UU = {'sk': {u['n']: u for u in M['u']}, 'kk': {u['n']: u for u in M['kk']}}
for p in data['P']:
    for kd, n in p['u']:
        it = _items(UU[kd][n])
        bl = AL[kd].get(str(n))
        if bl is None:
            print('WARN tika missing', p['id'], kd, n); bl = [[i, i, '', []] for i in range(len(it))]
        data['AL'][kd][str(n)] = bl
for p in data['P']:
    pl = PLACE.get(p['id'], {})
    for j, x in enumerate(p['p']):
        if j not in pl: continue
        u, lab = pl[j].split(':'); kd, n = u[:2], int(u[2:])
        assert [kd, n] in [list(v) for v in p['u']], (p['id'], j, u)
        it = _items(UU[kd][n]); k = [i for i, y in enumerate(it) if f'{y[0]}{y[1]+1}' == lab][0]
        bi = [b for b, (a, z, *_r) in enumerate(data['AL'][kd][str(n)]) if a <= k <= z][0]
        x['at'] = [kd, n, bi]
# अनुवाद-जाँच: हर प्रसंग के लिए
for L, T in data['TR'].items():
    miss = [i for i in ids if i not in T]
    if miss: print('WARN', L, 'missing', miss)

CSS = open(f'{H}/style.css', encoding='utf-8').read()
JS = open(f'{H}/app.js', encoding='utf-8').read()
BODY = r"""
<main class="sk">
<header class="skh"><img class="skic" src="../icons/hanuman.webp" alt="" width="96" height="96"><div class="om">॥ श्री हनुमते नमः ॥</div><h1 id="skT">श्री सुन्दरकाण्ड कथा</h1><p id="skS">श्रीरामचरितमानस · किष्किन्धा पूर्व-कथा सहित · चौपाई, भावार्थ, कथा, वाल्मीकि-प्रमाण</p>
<div class="lng" role="group" aria-label="Language"><button type="button" data-lang="hi">हिंदी</button><button type="button" data-lang="en">English</button><button type="button" data-lang="gu">ગુજરાતી</button></div></header>
<form id="skf" class="sb" role="search"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.2-4.2"/></svg><input id="skq" type="search" autocomplete="off" enterkeyhint="search"><button type="submit" id="skb">खोजें</button></form>
<div id="skv"></div>
<p class="ft" id="skft"></p>
</main>
"""
html = (head_top + '<style>' + CSS + '</style>\n' + nb_to_head + '</head>\n' + body_lock + '\n' + BODY +
        '<script src="../../kundli/js/npdf.js"></script>\n<script>var SK=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';</script>\n<script>' + JS + '</script>\n' + tail)
html = html.replace('<h1>ग्रंथालय · Granthalaya</h1>', '<h1>श्री सुन्दरकाण्ड कथा</h1>', 1)
html = re.sub(r'<!--sa-->.*?<!--/sa-->\n?', '', html, flags=re.S)
html = re.sub(r'<link rel="stylesheet" id="tyF"[^>]*>', '', html)
html = re.sub(r'<style id="tyCss">.*?</style>', '', html, flags=re.S)
for tid in ('tyJs', 'tyDk'): html = re.sub(r'<script id="%s">.*?</script>' % tid, '', html, flags=re.S)
if 'family=Mukta' not in html:
    html = html.replace('</head>', '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Mukta:wght@400;500;600;700&family=Tiro+Devanagari+Sanskrit&family=Yatra+One&display=swap"></head>', 1)
open(f'{out}/index.html', 'w', encoding='utf-8').write(html)
print('built', out, len(html), 'prasang', len(ALL))
