#!/usr/bin/env python3
"""granthalaya/puja-paddhati/ — पूजा-पद्धति › सुगम याग विधान (अनुक्रमणिका-क्रम से फ़ोल्डर)।
विषय-क्रम: "सुगम याग विधानम्" (सं. डॉ. राजेन्द्रप्रसाद शुक्ल, 2014) की अनुक्रमणिका — पुस्तक का पाठ कॉपीराइट में है, इसलिए उसका पाठ नहीं लिया।
पाठ केवल प्रमाणित मूल स्रोतों से: sanskar/content.py (श्रीनैमित्तिककर्मप्रकाश · पारस्कर गृह्यसूत्र), dakshin/vsn.txt (sa.wikisource)।
जिस विषय का प्रमाणित पाठ अभी नहीं — वहाँ स्पष्ट "पाठ जुड़ना बाकी"। Usage: build.py <gh-pages worktree>"""
import sys, os, re, json
H = os.path.dirname(os.path.abspath(__file__)); T = os.path.dirname(H); G = sys.argv[1]
sys.path.insert(0, f'{T}/sanskar'); import content as C
D = '०१२३४५६७८९'; dv = lambda x: ''.join(D[int(c)] if c.isdigit() else c for c in str(x))
NK = 'श्रीनैमित्तिककर्मप्रकाश · पारस्कर गृह्यसूत्र'
def steps(lst):
    b = []
    for t in lst:
        b.append({'k': 'lbl', 't': t[0]}); b.append({'k': 'k', 't': t[1]})
        for m in t[2]: b.append({'k': 'sh', 'g': 1, 't': m, 'r': NK})
    return b
sys.path.insert(0, H)
try:
    import pp_content as CT; CF = CT.FILL; json.dump(CF, open(f'{H}/pp_cache.json', 'w', encoding='utf-8'), ensure_ascii=False)
except FileNotFoundError:   # sanskrit/raw_etexts क्लोन न हो तो सहेजा हुआ पाठ
    CF = json.load(open(f'{H}/pp_cache.json', encoding='utf-8'))
FILL0 = {
 'आयुष्य मन्त्र': [{'k': 'k', 't': 'आयुष्य-मन्त्र (आयु-वृद्धि हेतु), फिर “त्र्यायुषम्”।'}] + [{'k': 'sh', 'g': 1, 't': m, 'r': NK} for m in C.AYUSHYA + [C.TRYAYUSH]],
}
vs = open(f'{T}/dakshin/vsn.txt', encoding='utf-8').read().strip()
FILL0['श्रीविष्णुसहस्रनाम स्तोत्रम्'] = [{'k': 'sh', 'g': 1, 't': x.strip(), 'r': 'श्रीविष्णुसहस्रनाम · संस्कृत विकिस्रोत'} for x in re.split(r'\n\s*\n', vs) if x.strip()]
FILL = dict(FILL0); FILL.update(CF)
FILL['श्रीगणपतिपूजन'] = steps([C.PURVANG[0], C.PURVANG[2]]) + CF['श्रीगणपतिपूजन']
FILL['पूर्णाहुति'] = CF['पूर्णाहुति'] + steps(C.UTTARANG)
LINK = {'तुलसी विवाह': 'ग्रंथालय में “तुलसी विवाह पूजन” पेज पर पूरी विधि है।',
        'संक्षिप्त यज्ञोपवीत धारण': 'यज्ञोपवीत (उपनयन) की विधि ग्रंथालय के “संस्कार पद्धति” पेज पर है।',
        'जन्मोत्सव': 'वर्धापन (जन्मदिन) विधि ग्रंथालय के “संस्कार पद्धति” पेज के उपसंस्कार भाग में है।',
        'वास्तु पूजन': 'वास्तु सम्बन्धी जानकारी ग्रंथालय के “वास्तु” पेज पर है।',
        'देवी सहस्रनाम पूजन': 'श्रीललितासहस्रनाम (फलश्रुति सहित) ग्रंथालय के “देवी भागवत” पोर्टल में है।'}
PEND = 'इस विषय का पाठ अभी नहीं जोड़ा है। प्रमाणित मूल स्रोत (प्राचीन ग्रन्थ/संहिता) से पाठ मिलने और मिलान होने पर ही जोड़ा जाएगा — बिना प्रमाण कुछ नहीं लिखा जाएगा।'
DAYS = []; cur = None; i = 0; filled = 0
for ln in open(f'{H}/anukram.txt', encoding='utf-8'):
    ln = ln.strip()
    if not ln or ln.startswith('#'): continue
    if ln.startswith('@'):
        n, d = ln[1:].split('|'); cur = {'n': n, 'd': d, 'ps': []}; DAYS.append(cur); continue
    i += 1
    b = FILL.get(ln)
    if b: filled += 1
    else: b = [{'k': 'n', 't': LINK.get(ln, PEND)}]
    cur['ps'].append({'id': f'v{i}', 't': f'{dv(i)}. {ln}', 'ref': 'सुगम याग विधान · अनुक्रमणिका ' + dv(i) + (' · पाठ उपलब्ध' if ln in FILL else ''), 'b': b})
src = open(f'{G}/granthalaya/shrimad-bhagavat/index.html', encoding='utf-8').read()
j = src.find('const DAYS='); _, end = json.JSONDecoder().raw_decode(src[j + 11:])
s = src[:j] + 'const DAYS=' + json.dumps(DAYS, ensure_ascii=False, separators=(',', ':')) + src[j + 11 + end:]
for tid in ('sdData', 'shData'): s = re.sub(r'<script id="%s">.*?</script>' % tid, '', s, flags=re.S)
for tid in ('sdCss', 'shCss'): s = re.sub(r'<style id="%s">.*?</style>' % tid, '', s, flags=re.S)
s = s.replace("function blk(b){return blk0(b)+((b.k==='sh'||b.k==='ad')&&b.r&&window.sdBox?(window.shBox?shBox(b.r):'')+sdBox(b.r):'')}", "function blk(b){return blk0(b)+(b.tk?tBox(b.tk,b.tl):'')}")
assert 'tBox(b.tk' in s
s = s.replace('</head>', '<style>.shlok{text-align:center}details.bsy{margin:-6px 0 16px 14px;padding:8px 14px;border-radius:0 12px 12px 0;background:light-dark(#fff8ee,#2a1f12);border-left:5px solid #8a4b0f;text-align:left}details.bsy summary{cursor:pointer;font:700 14px/1.6 "Noto Serif Devanagari",serif;color:light-dark(#6b3a08,#f0c48a)}details.bsy p{font:17px/1.9 "Tiro Devanagari Sanskrit",serif;margin:8px 0 2px}</style>'
  '<script>function tBox(t,l){var e=function(x){return String(x).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;"}[c]})};return \'<details class="bsy"><summary>📜 \'+e(l||"टीका")+\' — खोलें</summary><p>\'+e(t)+\'</p></details>\'}</script></head>', 1)
rep = [('<title>श्रीमद् भागवत सप्ताह अध्ययन', '<title>पूजा-पद्धति — सुगम याग विधान'),
       ('<h1>श्रीमद् भागवत सप्ताह अध्ययन</h1>', '<h1>पूजा-पद्धति — सुगम याग विधान</h1>'),
       ('<p>सप्ताह कथा — सात दिन, प्रसंगवार श्लोक और उदाहरण</p>', '<p>कर्मकाण्ड · शान्ति · स्तोत्र · सप्तशती · आरती — अनुक्रमणिका के क्रम से</p>'),
       ('<p class="title">श्रीमद् भागवत महापुराण</p>', '<p class="title">सुगम याग विधान</p>'),
       ('सप्ताह कथा — सात दिन</h2>', 'प्रकरण एवं विषय</h2>'),
       ('पुस्तक के क्रम से — पहले मंगलाचरण एवं स्तोत्र, फिर सात दिवस।', 'अनुक्रमणिका के क्रम से प्रकरण और विषय। पाठ केवल प्रमाणित मूल स्रोतों से।'),
       ('>सप्ताह</button>', '>प्रकरण</button>'),
       ("/^day-(\\d)(?:-([a-z-]+))?$/", "/^day-(\\d+)(?:-([a-z0-9-]+))?$/"),
       ("unit=i=>DAYS[i].tab?'स्तोत्र':'प्रसंग'", "unit=i=>'विषय'"),
       ("ORDER=[L,...DAYS.slice(0,L).map((_,i)=>i)]", "ORDER=DAYS.map((_,i)=>i)"),
       ("tabOf=(d,i)=>d.tab||('दिन '+(i+1))", "tabOf=(d,i)=>d.tab||('प्रकरण '+(i+1))")]
for a, b in rep:
    if a in s: s = s.replace(a, b)
    else: print('WARN not found:', a[:50])
s = re.sub(r'<div class="note">.*?</div>', '<div class="note">विषय-क्रम “सुगम याग विधानम्” (सं. डॉ. राजेन्द्रप्रसाद शुक्ल) की अनुक्रमणिका के अनुसार है। उस पुस्तक का पाठ कॉपीराइट में है, इसलिए यहाँ मन्त्र और विधि केवल प्रमाणित प्राचीन स्रोतों से दिए हैं (हर मन्त्र के नीचे स्रोत)। मुख्य स्रोत: शुक्लयजुर्वेद माध्यन्दिन संहिता (महीधर-भाष्य सहित), याज्ञवल्क्यस्मृति (मिताक्षरा सहित), नवरत्नविवाहपद्धति (1892), श्रीमद्वाल्मीकीय रामायण। जिन विषयों का प्रमाणित पाठ अभी नहीं मिला, वहाँ “पाठ जुड़ना बाकी” लिखा है।</div>', s, count=1, flags=re.S)
s = re.sub(r'<footer class="band">॥ नामसङ्कीर्तनं.*?</footer>', '<footer class="band">॥ मन्त्रहीनं क्रियाहीनं भक्तिहीनं सुरेश्वर। यत्पूजितं मया देव परिपूर्णं तदस्तु मे ॥</footer>', s, count=1, flags=re.S)
s = re.sub(r'<figure class="poster">.*?</figure>', '', s, count=1, flags=re.S)
out = f'{G}/granthalaya/puja-paddhati'; os.makedirs(out, exist_ok=True)
for fn in ('app.webmanifest', 'guruji-cutout.webp'):
    p = f'{G}/granthalaya/shrimad-bhagavat/{fn}'
    if os.path.exists(p): open(f'{out}/{fn}', 'wb').write(open(p, 'rb').read())
open(f'{out}/index.html', 'w', encoding='utf-8').write(s)
gi = f'{G}/granthalaya/index.html'; g = open(gi, encoding='utf-8').read()
g = re.sub(r'<a class="bk" href="puja-paddhati/">.*?</a>', '', g, flags=re.S)
m = re.search(r'<a class="bk" href="shrividya-rahasya/">(.*?)</a>', g, flags=re.S)
if m:
    card = (f'<a class="bk" href="puja-paddhati/"><span class="i">पू</span><span><b>पूजा-पद्धति — सुगम याग विधान</b><small>अनुक्रमणिका-क्रम · {dv(i)} विषय · कर्मकाण्ड, शान्ति, स्तोत्र, सप्तशती, आरती</small>'
            '<span class="tg app">ऐप</span><span class="tg">ऑफ़लाइन</span><span class="tg">कर्मकाण्ड</span></span></a>')
    g = g[:m.end()] + card + g[m.end():]
open(gi, 'w', encoding='utf-8').write(g)
print('built puja-paddhati', len(s) // 1024, 'KB · prakaran', len(DAYS), '· vishay', i, '· filled', filled, '· card', bool(m))
