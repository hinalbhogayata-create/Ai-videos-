#!/usr/bin/env python3
"""granthalaya/shrividya-rahasya/ — श्रीविद्या-रहस्य एवं उपासना-पद्धति (मूल ग्रन्थों से)।
स्रोत (src/, sa.wikisource.org — प्राचीन ग्रन्थ, सार्वजनिक): परशुरामकल्पसूत्रम्, त्रिपुरोपनिषत्, त्रिपुरातापिन्युपनिषत्।
मूल पाठ जैसा है वैसा; हिन्दी में केवल प्रत्येक खण्ड/उपनिषत् का संक्षिप्त सार (उपयोगकर्ता-नियम)।
ढाँचा: subhashit/build.py जैसा (shrimad-bhagavat टेम्पलेट)। Usage: build.py <gh-pages worktree>"""
import sys, os, re, json
H = os.path.dirname(os.path.abspath(__file__)); G = sys.argv[1]
D = '०१२३४५६७८९'; dv = lambda x: ''.join(D[int(c)] if c.isdigit() else c for c in str(x))
rd = lambda f: open(f'{H}/src/{f}', encoding='utf-8').read()
def clean(t):
    t = t.replace('{\\म्+}', 'ं')
    t = re.sub(r'##\[##\s*(.*?)\s*##\]##', r'[पाठान्तर: \1]', t, flags=re.S)
    t = re.sub(r'\{\{.*?\}\}', '', t, flags=re.S); t = re.sub(r'_{5,}', '', t)
    t = re.sub(r'<[^>]+>|\[\[[^\]]*\]\]', '', t)
    return t
DAYS = []; TU = {}; PKS = {}; BHV = {}
# ---- भाग १: उपनिषद्
up = {'n': 'श्रीविद्या-तत्त्व — उपनिषद्', 'd': 'त्रिपुरोपनिषत्, त्रिपुरातापिन्युपनिषत् — मूल पाठ', 'ps': []}
t = clean(rd('tripura_up.txt'))
body = t[t.index('ॐ तिस्रः'):]
ms = re.findall(r'(.*?)॥\s*([०-९]+)\s*॥', body, flags=re.S)
bl = [{'k': 'k', 't': 'सार (संक्षेप): ऋग्वेदीय परम्परा का यह उपनिषत् तीन पुरों (त्रिपुरा) के रूप में भगवती की महिमा, नवयोनि-नवचक्र (श्रीचक्र), कामकला-तत्त्व और त्रिपुरसुन्दरी-विद्या के उपासक को मिलने वाले फल का वर्णन करता है। मूल मन्त्र नीचे यथावत् हैं; [पाठान्तर] स्रोत में दिए गए हैं।'}]
pre = body  # शान्तिपाठ अलग
sp = t[t.index('ॐ वाण्मे'):t.index('ॐ तिस्रः')].strip()
bl.append({'k': 'lbl', 't': 'शान्तिपाठ'}); bl.append({'k': 'sh', 'g': 1, 't': re.sub(r'\n\s*', '\n', sp).strip(), 'r': 'त्रिपुरोपनिषत् · शान्तिपाठ'})
for x, n in ms:
    x = re.sub(r'\n\s*', '\n', x).strip()
    if x: bl.append({'k': 'sh', 'g': 1, 't': x + ' ॥' + n + '॥', 'r': 'त्रिपुरोपनिषत् · ' + n}); TU[n] = bl[-1]
up['ps'].append({'id': 'tripura', 't': 'त्रिपुरोपनिषत्', 'ref': f'ऋग्वेदीय उपनिषत् · {dv(len(ms))} मन्त्र', 'b': bl})
# भावनोपनिषत् — मूल + हिन्दी भाव + भास्करराय-भाष्य (मैसूर 1959 संस्करण, sa.wikisource)
BV = json.load(open(f'{H}/src/bhavanopanishad_bhaskara.json', encoding='utf-8'))
BH = {}
for ln in open(f'{H}/bhavana_bhav.txt', encoding='utf-8'):
    if ln.startswith('#') or not ln.strip(): continue
    n, m, h = ln.rstrip('\n').split('|', 2); BH[int(n)] = (m.strip(), h.strip())
bl = [{'k': 'k', 't': 'सार (भास्करराय-भाष्य के आरम्भ के अनुसार): भगवती की उपासना तीन प्रकार की है — कायिक (बाह्य पूजा), वाचिक (जप) और मानसिक (अन्तर्याग)। पहली दो त्रिपुरातापिनी आदि उपनिषदों में कही गई हैं; उससे भी रहस्यभूत तीसरी "भावना" — अपने शरीर को ही श्रीचक्र मानकर उसके प्रत्येक अंग, तत्त्व और वृत्ति को आवरण-देवता के रूप में भावना करना — यह अथर्ववेदीय भावनोपनिषत् बताता है। प्रत्येक सूत्र के नीचे संक्षिप्त हिन्दी भाव और भास्करराय का मूल संस्कृत भाष्य (खोलकर पढ़ें) दिया है।'}]
for o in BV:
    n = o['n']; m, h = BH[n]; mool = m or re.sub(r'^[।\s-]+', '', o['m'])
    sh = {'k': 'sh', 'g': 1, 't': mool + ' ॥' + dv(n) + '॥', 'r': 'भावनोपनिषत् · ' + dv(n)}
    bt = re.sub(r'\n\s*', ' ', o['bh']).strip()
    if len(bt) > 40: sh['tk'] = bt
    bl.append(sh); bl.append({'k': 'bh', 't': h})
    BHV[str(n)] = sh
up['ps'].append({'id': 'bhavana', 't': 'भावनोपनिषत् — भास्करराय-भाष्य सहित', 'ref': f'अथर्ववेदीय उपनिषत् · {dv(len(BV))} सूत्र · अन्तर्याग (श्रीचक्र-भावना)', 'b': bl})
t = clean(rd('tripuratapini_up.txt'))
body = t[t.index('हरिः ॐ'):]
body = body[:body.rfind('</poem>')] if '</poem>' in body else body
parts = re.split(r'(इति\s+\S+ोपनिषत्\s*॥\s*[०-९]+\s*॥)', body)
ORD = ['प्रथम', 'द्वितीय', 'तृतीय', 'चतुर्थ', 'पञ्चम']
SAR = ['भगवान् के विलय-कारण रूप से त्रिपुरा-शक्ति का प्राकट्य; गायत्री आदि वैदिक मन्त्रों के पदों से श्रीविद्या के कूटों का निरूपण; अन्त में भगवती का महाध्यान।',
       '"जातवेदसे सुनवाम" मन्त्र के आधार पर त्रैपुरी विद्या का प्रकाश, करशुद्धि आदि का निरूपण।',
       'देवताओं की प्रार्थना पर मुद्राओं की सृष्टि का वर्णन, साथ में यन्त्र एवं जप-सम्बन्धी निर्देश।',
       'देवताओं के प्रश्न पर आगे का रहस्य — व्यापक विष्णु के परम पद (परं व्योम) का निरूपण।',
       'जाग्रत्, स्वप्न, सुषुप्ति में एक ही आत्मा की भावना — परब्रह्म-भावना एवं मुक्ति।']
k = 0
for i in range(0, len(parts) - 1, 2):
    txt = (parts[i] + parts[i + 1]).strip()
    paras = [p.strip() for p in txt.split('\n') if re.search(r'[\u0900-\u097F]{2}', p)]
    bl = [{'k': 'k', 't': 'सार (संक्षेप): ' + (SAR[k] if k < len(SAR) else '')}]
    for j, p in enumerate(paras):
        bl.append({'k': 'sh', 'g': 1, 't': p, 'r': f'त्रिपुरातापिन्युपनिषत् · {ORD[k] if k < 5 else k + 1} उपनिषत् · {dv(j + 1)}'})
    up['ps'].append({'id': f'tapini-{k + 1}', 't': f'त्रिपुरातापिन्युपनिषत् — {ORD[k] if k < 5 else k + 1} उपनिषत्', 'ref': 'अथर्ववेदीय उपनिषत् · मूल पाठ', 'b': bl})
    k += 1
DAYS.append(up)
# ---- भाग २: परशुरामकल्पसूत्र
pk = {'n': 'उपासना-पद्धति — परशुरामकल्पसूत्रम्', 'd': 'दश खण्ड — दीक्षा से सर्वसाधारण क्रम तक, सूत्रशः मूल पाठ', 'ps': []}
t = clean(rd('parashurama_kalpasutra.txt'))
KH = [('दीक्षाविधिः', 'उपासना का सिद्धान्त (छत्तीस तत्त्व, शिव-जीव-भेद, मन्त्रों की अचिन्त्य शक्ति, सम्प्रदाय व विश्वास से सिद्धि) तथा गुरु द्वारा शिष्य की दीक्षा का विधान।'),
      ('गणनायकपद्धतिः', 'श्रीविद्या-उपासना से पूर्व विघ्न-निवारण हेतु महागणपति की पूजा-पद्धति।'),
      ('श्रीक्रमः', 'श्रीललिता (महात्रिपुरसुन्दरी) की उपासना का नित्य क्रम — ब्राह्म मुहूर्त में गुरु-स्मरण, मूलाधार से संविद्-ध्यान, स्नान, सन्ध्या, यागमन्दिर-प्रवेश, आसन, न्यास, श्रीचक्र-पूजा आदि।'),
      ('ललिताक्रमः', 'हृदय-चक्र में स्थित संवित् (परचिति) का बैन्दव-चक्र में आवाहन तथा श्रीललिता की पूजा का क्रम।'),
      ('ललितानवावरणपूजा', 'श्रीचक्र के नौ आवरणों में (प्रथम चतुरस्र — त्रैलोक्यमोहन चक्र से आरम्भ) प्रकट योगिनियों, सिद्धियों, मुद्राओं आदि की क्रमशः पूजा।'),
      ('श्यामाक्रमः', 'सिंहासनेश्वरी महाविद्या की प्रधान सचिव (मन्त्रिणी) श्यामा की उपासना-पद्धति — "प्रधान के द्वारा राजा को प्रसन्न करना उचित है" (६.२)।'),
      ('वाराहीक्रमः', 'वाराही (वार्ताली / दण्डनाथा) की उपासना-पद्धति — महारात्रि में हृदयाकाश में अनाहत-ध्वनि का ध्यान आदि।'),
      ('पराक्रमः', 'वाराही-उपासना के बाद अनुत्तर पद्धति — परा की उपासना।'),
      ('होमविधिः', 'अपने इष्ट मन्त्र का होम-विधान — चतुरस्र कुण्ड या स्थण्डिल, अर्घ्य-शोधन आदि।'),
      ('सर्वसाधारणक्रमः', 'सभी मन्त्रों के लिए सामान्य नियम — जप, पुरश्चरण, आचार तथा इस दशखण्डी उपनिषत् के अध्ययन का फल।')]
secs = re.split(r'==[^=]+खण्डः==', t)[1:]
for i, sec in enumerate(secs[:10]):
    ss = re.findall(r'(.*?)॥\s*([०-९]+)\.([०-९]+)\s*॥', sec, flags=re.S)
    bl = [{'k': 'k', 't': 'सार (संक्षेप): ' + KH[i][1]}]
    for x, a, b in ss:
        x = re.sub(r'^\s*[०-९]+\.\s*खण्ड:[^\n]*', '', x.strip()).strip()
        x = re.sub(r'\s*\n\s*', ' ', x)
        x = re.sub(r'^परशुरामकल्पसूत्रम्\s*', '', x)
        if x: bl.append({'k': 'sh', 'g': 1, 't': x + ' ॥' + a + '.' + b + '॥', 'r': f'परशुरामकल्पसूत्र {a}.{b}'}); PKS[a + '.' + b] = bl[-1]
    tail = sec[sec.rfind('॥') + 1:] if i == 9 else ''
    for p in [re.sub(r'\s+', ' ', y).strip() for y in re.split(r'\n\s*\n', clean(tail)) if y.strip()]:
        if re.search(r'[\u0900-\u097F]{3}', p): bl.append({'k': 'sh', 'g': 1, 't': p, 'r': 'परशुरामकल्पसूत्र · उपसंहार'})
    pk['ps'].append({'id': f'kh{i + 1}', 't': f'{dv(i + 1)}. {KH[i][0]}', 'ref': f'परशुरामकल्पसूत्र · खण्ड {dv(i + 1)} · {dv(len(ss))} सूत्र', 'b': bl})
DAYS.append(pk)
# ---- भाग १: श्रीविद्या-बोध — प्रत्येक बात के साथ मूल सूत्र/मन्त्र (यथावत्, ऊपर के पाठ से ही)
bd = {'n': 'श्रीविद्या-बोध — सूत्र-प्रमाण सहित सरल समझ', 'd': 'परिचय, सिद्धान्त, गुरु, दीक्षा, क्रम, नित्य-उपासना, श्रीचक्र, भावना, नियम, फल', 'ps': []}
dn = lambda s: ''.join(D[int(c)] if c.isdigit() else c for c in s)
for ln in open(f'{H}/bodh.txt', encoding='utf-8'):
    ln = ln.rstrip('\n')
    if not ln.strip() or ln.startswith('#'): continue
    tag, _, v = ln.partition('|')
    if tag == '@p':
        i, tt, r = v.split('|'); P = {'id': 'b-' + i, 't': tt, 'ref': r + ' · मूल प्रमाण सहित', 'b': []}; bd['ps'].append(P)
    elif tag == 'k': P['b'].append({'k': 'k', 't': v})
    elif tag == 'n': P['b'].append({'k': 'n', 't': v})
    elif tag == 'q': P['b'].append(dict(PKS[dn(v)]))
    elif tag == 'u': P['b'].append(dict(TU[dn(v)]))
    elif tag == 'b': x = dict(BHV[v]); x.pop('tk', None); P['b'].append(x)
    else: raise SystemExit('bad bodh line: ' + ln[:50])
DAYS.insert(0, bd)
src = open(f'{G}/granthalaya/shrimad-bhagavat/index.html', encoding='utf-8').read()
j = src.find('const DAYS='); _, end = json.JSONDecoder().raw_decode(src[j + 11:])
s = src[:j] + 'const DAYS=' + json.dumps(DAYS, ensure_ascii=False, separators=(',', ':')) + src[j + 11 + end:]
for tid in ('sdData', 'shData'): s = re.sub(r'<script id="%s">.*?</script>' % tid, '', s, flags=re.S)
for tid in ('sdCss', 'shCss'): s = re.sub(r'<style id="%s">.*?</style>' % tid, '', s, flags=re.S)
s = s.replace("function blk(b){return blk0(b)+((b.k==='sh'||b.k==='ad')&&b.r&&window.sdBox?(window.shBox?shBox(b.r):'')+sdBox(b.r):'')}", "function blk(b){return blk0(b)+(b.tk?tBox(b.tk):'')}")
assert 'tBox(b.tk)' in s
s = s.replace('</head>', '<style>.shlok{text-align:center}details.bsy{margin:-6px 0 16px 14px;padding:8px 14px;border-radius:0 12px 12px 0;background:light-dark(#f4f8ff,#16233a);border-left:5px solid #2c5aa0;text-align:left}details.bsy summary{cursor:pointer;font:700 14px/1.6 "Noto Serif Devanagari",serif;color:light-dark(#1d4580,#9cc0ff)}details.bsy p{font:17px/1.9 "Tiro Devanagari Sanskrit",serif;color:light-dark(#3a1d12,#ffe9c9);margin:8px 0 4px}</style>'
  '<script>function tBox(t){var e=String(t).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;"}[c]});return \'<details class="bsy"><summary>📜 श्रीभास्करराय-भाष्य (मूल संस्कृत) — खोलें</summary><p>\'+e+\'</p></details>\'}</script></head>', 1)
rep = [('<title>श्रीमद् भागवत सप्ताह अध्ययन', '<title>श्रीविद्या-रहस्य एवं उपासना-पद्धति'),
       ('<h1>श्रीमद् भागवत सप्ताह अध्ययन</h1>', '<h1>श्रीविद्या-रहस्य एवं उपासना-पद्धति</h1>'),
       ('<p>सप्ताह कथा — सात दिन, प्रसंगवार श्लोक और उदाहरण</p>', '<p>उपनिषद् एवं परशुरामकल्पसूत्र के मूल पाठ से — श्रीविद्या का तत्त्व और उपासना-क्रम</p>'),
       ('<p class="title">श्रीमद् भागवत महापुराण</p>', '<p class="title">श्रीविद्या-रहस्यम्</p>'),
       ('सप्ताह कथा — सात दिन</h2>', 'भाग एवं खण्ड</h2>'),
       ('पुस्तक के क्रम से — पहले मंगलाचरण एवं स्तोत्र, फिर सात दिवस।', 'भाग १ में सूत्र-प्रमाण सहित सरल समझ, भाग २ में उपनिषदों का मूल पाठ, भाग ३ में परशुरामकल्पसूत्र के दश खण्ड।'),
       ('>सप्ताह</button>', '>भाग</button>'),
       ("/^day-(\\d)(?:-([a-z-]+))?$/", "/^day-(\\d+)(?:-([a-z0-9-]+))?$/"),
       ("unit=i=>DAYS[i].tab?'स्तोत्र':'प्रसंग'", "unit=i=>'खण्ड'"),
       ("ORDER=DAYS[L].tab?[L,...DAYS.slice(0,L).map((_,i)=>i)]:DAYS.map((_,i)=>i)", "ORDER=DAYS.map((_,i)=>i)"),
       ("tabOf=(d,i)=>d.tab||('दिन '+(i+1))", "tabOf=(d,i)=>d.tab||('भाग '+(i+1))"),
       
       ('॥ श्री गणेशाय नमः ॥</div>\n  <h1>', '॥ श्री गणेशाय नमः ॥ श्रीललितायै नमः ॥</div>\n  <h1>')]
for a, b in rep:
    if a in s: s = s.replace(a, b)
    else: print('WARN not found:', a[:50])
s = re.sub(r'<div class="note">.*?</div>', '<div class="note">मूल पाठ: परशुरामकल्पसूत्रम् (दशखण्डी), त्रिपुरोपनिषत्, त्रिपुरातापिन्युपनिषत् — संस्कृत विकिस्रोत (sa.wikisource.org) के पाठ से, जैसा है वैसा; [पाठान्तर] स्रोत के अनुसार। हिन्दी में केवल मूल सूत्रों का भाव (संक्षेप) दिया है — प्रत्येक बात के साथ वह सूत्र/मन्त्र यथावत् है जिससे वह प्रमाणित है; जो मूल पाठ से प्रमाणित नहीं, वह नहीं जोड़ा। मन्त्र-दीक्षा एवं उपासना सद्गुरु के मार्गदर्शन में ही करें। सम्बद्ध: इसी पोर्टल में श्रीललितासहस्रनाम (फलश्रुति सहित) एवं श्रीचक्र नित्यार्चन।</div>', s, count=1, flags=re.S)
s = re.sub(r'<footer class="band">॥ नामसङ्कीर्तनं.*?</footer>', '<footer class="band">॥ संप्रदायविश्वासाभ्यां सर्वसिद्धिः ॥<br><small>— परशुरामकल्पसूत्र १.९</small></footer>', s, count=1, flags=re.S)
s = re.sub(r'<figure class="poster">.*?</figure>', '', s, count=1, flags=re.S)
s = re.sub(r'const C=\[[^\]]*\];', 'const C=["#7a1f3d","#5c2a6b","#8a3b12","#2f4f6b","#6e1d1d","#4a3466","#7a5a12","#24425f","#6a2440"];', s, count=1)
out = f'{G}/granthalaya/shrividya-rahasya'; os.makedirs(out, exist_ok=True)
for fn in ('app.webmanifest', 'guruji-cutout.webp'):
    p = f'{G}/granthalaya/shrimad-bhagavat/{fn}'
    if os.path.exists(p): open(f'{out}/{fn}', 'wb').write(open(p, 'rb').read())
open(f'{out}/index.html', 'w', encoding='utf-8').write(s)
nsh = sum(1 for d in DAYS for p in d['ps'] for b in p['b'] if b['k'] == 'sh'); nps = sum(len(d['ps']) for d in DAYS)
gi = f'{G}/granthalaya/index.html'; g = open(gi, encoding='utf-8').read()
g = re.sub(r'<a class="bk" href="shrividya-rahasya/">.*?</a>', '', g, flags=re.S)
m = re.search(r'<a class="bk" href="subhashit-ratna-bhandagar/">(.*?)</a>', g, flags=re.S)
if m:
    card = (f'<a class="bk" href="shrividya-rahasya/"><span class="i">श्री</span><span><b>श्रीविद्या-रहस्य एवं उपासना-पद्धति</b><small>त्रिपुरोपनिषत् · त्रिपुरातापिनी · परशुरामकल्पसूत्र (१० खण्ड) · {nsh} सूत्र/मन्त्र</small>'
            '<span class="tg app">ऐप</span><span class="tg">ऑफ़लाइन</span><span class="tg">श्रीविद्या</span></span></a>')
    g = g[:m.end()] + card + g[m.end():]
open(gi, 'w', encoding='utf-8').write(g)
print('built shrividya', len(s) // 1024, 'KB · parts', len(DAYS), '· prasang', nps, '· blocks', nsh, '· card', bool(m))
for d in DAYS:
    for p in d['ps']: print('  ', p['t'], sum(1 for b in p['b'] if b['k'] == 'sh'))
