#!/usr/bin/env python3
"""granthalaya/ramcharitmanas/ — श्रीरामचरितमानस मूल पाठ: 7 काण्ड = 7 फ़ोल्डर, हर काण्ड प्रसंग-वार।
पाठ: manas_all.json (mk_data.py), प्रसंग: prasang.py। ताला, मेनू, फ़ुटर — nitya-tarpan-vidhi से।
Usage: build.py <gh-pages worktree>"""
import sys, os, re, json
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from prasang import P
from katha import S as KS
G = sys.argv[1]
src = open(f'{G}/granthalaya/nitya-tarpan-vidhi/index.html', encoding='utf-8').read()
out = f'{G}/granthalaya/ramcharitmanas'; os.makedirs(out, exist_ok=True)
head_top = src[:src.index('<style>\n:root')]
nb_to_head = src[src.index('<!--nb-->'):src.index('</head>')]
b0 = src.index('<body>'); lk = src.index('document.getElementById("nLockF")', b0)
body_lock = src[b0:src.index('</script>', lk) + 9]
tail = src[src.index('<!--nf-->'):]
head_top = re.sub(r'<title>[^<]*</title>\n?', '', head_top)
head_top = head_top.replace('<meta name="viewport" content="width=device-width, initial-scale=1">',
 '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n<title>श्रीरामचरितमानस · मूल पाठ · Niyati</title>\n'
 '<link rel="apple-touch-icon" href="../aaj-ka-panchang/icon-180.png">\n<meta name="theme-color" content="#7a1d12">')

K = json.load(open(f'{H}/manas_all.json', encoding='utf-8'))
KN = ['बालकाण्ड', 'अयोध्याकाण्ड', 'अरण्यकाण्ड', 'किष्किन्धाकाण्ड', 'सुन्दरकाण्ड', 'लंकाकाण्ड', 'उत्तरकाण्ड']
SOP = ['प्रथमः', 'द्वितीयः', 'तृतीयः', 'चतुर्थः', 'पञ्चमः', 'षष्ठः', 'सप्तमः']
def norm(s): return re.sub(r'[^\u0900-\u0963\u0966-\u097f]', '', s)
def clean(l):
    l = l.replace('।।', '॥').replace('||', '॥')
    l = re.sub(r'\s*॥\s*', '॥', l); l = re.sub(r'॥(?=\S)', '॥ ', l); l = re.sub(r'(?<=\S)॥', ' ॥', l)
    l = re.sub(r'\s*।\s*', '। ', l).strip()
    l = re.sub(r'॥ ([0-9]+)\s*(\(?[कखगघ]\)?)? ॥', lambda m: '॥' + m.group(1) + (('(' + m.group(2).strip('()') + ')') if m.group(2) else '') + '॥', l)
    return l.replace('  ', ' ')
TL = {'चौपाई': 'चौ', 'छंद': 'छं', 'दोहा/सोरठा': 'दो', 'श्लोक': 'श्लो'}
import importlib.util as _iu
_sp = _iu.spec_from_file_location('vkdata', __import__('os').path.dirname(__import__('os').path.abspath(__file__)) + '/vk/data.py'); _m = _iu.module_from_spec(_sp); _sp.loader.exec_module(_m); VT = _m.build()
D = {'N': KN, 'P': []}
total = 0
for k in range(1, 8):
    U = K[str(k)]
    L = [(ui, bi, li, l) for ui, u in enumerate(U) for bi, b in enumerate(u['b']) for li, l in enumerate(b[1])]
    starts = [0]; pos = 0
    for t, ph in P[k][1:]:
        hit = [i for i, x in enumerate(L) if i > pos and norm(ph) in norm(x[3])]
        assert hit, (k, t, ph); pos = hit[0]; starts.append(pos)
    starts.append(len(L)); KP = []
    for j, (t, ph) in enumerate(P[k]):
        seg = L[starts[j]:starts[j + 1]]; blocks = []
        for ui, bi, li, l in seg:
            ty = U[ui]['b'][bi][0]
            if ty == 'दोहा/सोरठा' and not re.search(r'॥\s*\d', clean(l)) and False: pass
            if blocks and blocks[-1]['u'] == ui and blocks[-1]['b'] == bi: blocks[-1]['l'].append(clean(l))
            else: blocks.append({'u': ui, 'b': bi, 't': TL[ty], 'l': [clean(l)]})
            tk = VT.get(str(k), {}).get(f'{ui},{bi},{li}')
            if tk: blocks[-1].setdefault('k', {})[len(blocks[-1]['l']) - 1] = tk
        nums = [U[ui]['n'] for ui, *_ in seg if U[ui]['n']]
        r = [min(nums), max(nums)] if nums else [0, 0]
        KP.append({'t': t, 'r': r, 'k': KS[k][len(KP)], 'b': [[b['t'], b['l'], U[b['u']]['n'] if b['t'] == 'दो' else 0] + ([b['k']] if b.get('k') else []) for b in blocks]})
        total += 1
    D['P'].append(KP)
D['S'] = SOP
CSS = open(f'{H}/style.css', encoding='utf-8').read()
JS = open(f'{H}/app.js', encoding='utf-8').read()
BODY = r"""
<main class="rm">
<header class="rmh"><div class="om">॥ श्री गणेशाय नमः ॥ श्री जानकीवल्लभो विजयते ॥</div><h1>श्रीरामचरितमानस</h1><p>गोस्वामी तुलसीदास कृत · सात काण्ड · प्रसंग-वार मूल पाठ</p></header>
<form id="rmf" class="sb" role="search"><input id="rmq" type="search" autocomplete="off" enterkeyhint="search" placeholder="चौपाई या शब्द खोजें — जैसे: मंगल भवन, केवट, शबरी"><button type="submit">खोजें</button></form>
<div class="fs"><button type="button" id="fsM" aria-label="अक्षर छोटे">अ−</button><button type="button" id="fsP" aria-label="अक्षर बड़े">अ+</button></div>
<div id="rmv"></div>
<p class="ft">मूल पाठ: गोस्वामी तुलसीदास कृत श्रीरामचरितमानस · पाठ-आधार: IIT कानपुर रामचरितमानस पाठ (DharmicData, ODbL), गीताप्रेस मूल-पाठ से मिलान · प्रसंग-विभाग इस पोथी हेतु<br>॥ सियावर रामचन्द्र की जय ॥<br>नियति — हिन्दू धार्मिक कार्य सेवा · आचार्य श्री हिनलभाई भोगायता · WhatsApp 07459088180</p>
</main>
"""
html = (head_top + '<style>' + CSS + '</style>\n' + nb_to_head + '</head>\n' + body_lock + '\n' + BODY +
        '<script>var RM=' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';</script>\n<script>' + JS + '</script>\n' + tail)
html = html.replace('<h1>ग्रंथालय · Granthalaya</h1>', '<h1>श्रीरामचरितमानस</h1>', 1)
html = re.sub(r'<!--sa-->.*?<!--/sa-->\n?', '', html, flags=re.S)
open(f'{out}/index.html', 'w', encoding='utf-8').write(html)
# ग्रंथालय सूची में कार्ड (सुन्दरकाण्ड कार्ड के बाद), idempotent
gi = f'{G}/granthalaya/index.html'; s = open(gi, encoding='utf-8').read()
s = re.sub(r'<a class="bk" href="ramcharitmanas/">.*?</a>', '', s, flags=re.S)
card = ('<a class="bk" href="ramcharitmanas/"><span class="i im"><img src="icons/hanuman.webp" alt="" width="256" height="256" loading="lazy"></span>'
        '<span><b>श्रीरामचरितमानस — सातों काण्ड</b><small>गोस्वामी तुलसीदास · 7 काण्ड = 7 फ़ोल्डर · %d प्रसंग · मूल चौपाई, दोहा, सोरठा, छन्द</small>'
        '<span class="tg app">ऐप</span><span class="tg">ऑफ़लाइन</span><span class="tg">7 काण्ड</span></span></a>') % total
m = re.search(r'<a class="bk" href="sundarkand-katha/">.*?</a>', s, flags=re.S)
if m: s = s[:m.end()] + card + s[m.end():]
open(gi, 'w', encoding='utf-8').write(s)
print('built', out, len(html) // 1024, 'KB · prasang', total, '· card', bool(m))
