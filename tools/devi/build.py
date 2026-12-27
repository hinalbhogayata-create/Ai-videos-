#!/usr/bin/env python3
"""granthalaya/devi-bhagavat/ — श्रीमद्देवीभागवत नवाह कथा: श्लोक (मध्य में, बड़े, रंगीन) + शब्दार्थ + टीका + भावार्थ + कथा।
ढाँचा: granthalaya/shrimad-bhagavat/index.html (ताला, मेनू, रेंडरर) से; डेटा: data/d*.txt
डेटा-प्रारूप (हर पंक्ति):  @day|नाम|विवरण[|tab]   @p|id|शीर्षक|सन्दर्भ   k|कथा   h|शीर्षक   l|वक्ता
  s|स्क.अ.श्लो|पाठ (अर्धाली ' / ' से)   w|पद=अर्थ; पद=अर्थ   b|भावार्थ   t|टीका (नीलकण्ठ)   n|नोट
Usage: build.py <gh-pages worktree>"""
import sys, os, re, json, glob
H = os.path.dirname(os.path.abspath(__file__)); G = sys.argv[1]
D = '०१२३४५६७८९'; dv = lambda x: ''.join(D[int(c)] if c.isdigit() else c for c in x)
DAYS = []; P = None; last = None
for f in sorted(glob.glob(f'{H}/data/d*.txt'), key=lambda x: int(re.search(r'd(\d+)', os.path.basename(x)).group(1))):
    for ln in open(f, encoding='utf-8'):
        ln = ln.rstrip('\n')
        if not ln.strip() or ln.startswith('#'): continue
        tag, _, v = ln.partition('|')
        if tag == '@day':
            x = v.split('|'); d = {'n': x[0], 'd': x[1], 'ps': []}
            if len(x) > 2 and x[2]: d['tab'] = x[2]
            DAYS.append(d)
        elif tag == '@p':
            i, t, r = v.split('|'); P = {'id': i, 't': t, 'ref': r, 'b': []}; DAYS[-1]['ps'].append(P)
        elif tag == 's':
            r, t = v.split('|', 1)
            last = {'k': 'sh', 't': t.replace(' / ', '\n').strip(), 'g': 1, 'r': 'श्रीमद्देवीभागवत ' + dv(r) if r[0].isdigit() else r}
            P['b'].append(last)
        elif tag == 'w': last['w'] = [p.split('=', 1) for p in v.split('; ') if '=' in p]
        elif tag == 't': last['tk'] = v
        elif tag == 'b': P['b'].append({'k': 'bh', 't': v})
        elif tag == 'k': P['b'].append({'k': 'k', 't': v})
        elif tag == 'h': P['b'].append({'k': 'h', 't': v})
        elif tag == 'l':  # वक्ता — डेटा में श्लोक के बाद लिखा, पर दिखे श्लोक से पहले
            if P['b'] and P['b'][-1] is last: P['b'].insert(len(P['b']) - 1, {'k': 'lbl', 't': v})
            else: P['b'].append({'k': 'lbl', 't': v})
        elif tag == 'n': P['b'].append({'k': 'n', 't': v})
        else: raise SystemExit(f'bad line in {f}: {ln[:60]}')
# स्तोत्र-टैब अन्त में (रेंडरर का नियम: अन्तिम = टैब)
DAYS.sort(key=lambda d: 2 if d.get('tab') == 'माहात्म्य' else (1 if d.get('tab') else 0))  # माहात्म्य सबसे अन्त (रेंडरर उसे पहले दिखाता है)
src = open(f'{G}/granthalaya/shrimad-bhagavat/index.html', encoding='utf-8').read()
j = src.find('const DAYS='); _, end = json.JSONDecoder().raw_decode(src[j + 11:])
s = src[:j] + 'const DAYS=' + json.dumps(DAYS, ensure_ascii=False, separators=(',', ':')) + src[j + 11 + end:]
for tid in ('sdData', 'shData'): s = re.sub(r'<script id="%s">.*?</script>' % tid, '', s, flags=re.S)
for tid in ('sdCss', 'shCss'): s = re.sub(r'<style id="%s">.*?</style>' % tid, '', s, flags=re.S)
s = s.replace("function blk(b){return blk0(b)+((b.k==='sh'||b.k==='ad')&&b.r&&window.sdBox?(window.shBox?shBox(b.r):'')+sdBox(b.r):'')}",
  "function blk(b){return blk0(b)+(b.w?wBox(b.w):'')+(b.tk?tBox(b.tk):'')}")
assert 'wBox(b.w)' in s
CSS = ('<style id="dvCss">.shb{margin:-6px 0 14px 14px;padding:10px 14px;border-radius:0 12px 12px 0;background:light-dark(#fff8ec,#2a2014);border-left:5px solid #c77700;text-align:left}'
       '.shb .tg,.sdt .tg{display:block;font:700 13px/1.4 "Noto Serif Devanagari",serif;color:light-dark(#8a4b00,#ffc870);margin-bottom:6px}'
       '.shb .pw{display:inline-block;margin:0 14px 6px 0;font:17px/1.7 "Noto Serif Devanagari",serif;color:var(--ink)}'
       '.shb .pw b{font-family:"Tiro Devanagari Sanskrit",serif;color:light-dark(#8e1d12,#ffb38a);font-weight:600}'
       '.shb .cr,.sdt .cr{display:block;font-size:11.5px;color:light-dark(#6b7280,#9aa3b2)}'
       '.sdt{margin:-8px 0 18px 14px;padding:12px 16px 10px;border-radius:0 12px 12px 0;background:light-dark(#f4f8ff,#16233a);border-left:5px solid #2c5aa0;text-align:left}'
       '.sdt .tg{color:light-dark(#1d4580,#9cc0ff)}.sdt .sk{font:18px/1.9 "Tiro Devanagari Sanskrit",serif;color:light-dark(#3a1d12,#ffe9c9);margin:0 0 8px}'
       '.shlok{text-align:center}</style>'
       '<script>function _e(t){return String(t).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;"}[c]})}'
       'function wBox(w){return \'<div class="shb"><span class="tg">📖 शब्दार्थ (संस्कृत पद — हिन्दी अर्थ)</span>\'+w.map(function(p){return \'<span class="pw"><b>\'+_e(p[0])+\'</b> = \'+_e(p[1])+\'</span>\'}).join("")+\'<span class="cr">— पदच्छेद मूल पाठ के अनुसार; अर्थ संस्कृत कोश व टीका के प्रमाण से (देवीभागवत — नीलकण्ठी; ललिता सहस्रनाम — भास्करराय कृत सौभाग्यभास्कर)</span></div>\'}'
       'function tBox(t){return \'<div class="sdt"><span class="tg">📜 नीलकण्ठी टीका (तिलक) — मूल संस्कृत</span><p class="sk">\'+_e(t)+\'</p><span class="cr">— श्री नीलकण्ठ चतुर्धर · पाठ: वेङ्कटेश्वर प्रेस, बम्बई संस्करण · अपठित अंश “…”</span></div>\'}</script>')
s = s.replace('</head>', CSS + '</head>', 1)
# पाठ-परिवर्तन
rep = [('<title>श्रीमद् भागवत सप्ताह अध्ययन', '<title>श्रीमद्देवीभागवत नवाह कथा'),
       ('<h1>श्रीमद् भागवत सप्ताह अध्ययन</h1>', '<h1>श्रीमद्देवीभागवत महापुराण</h1>'),
       ('<p>सप्ताह कथा — सात दिन, प्रसंगवार श्लोक और उदाहरण</p>', '<p>नवाह कथा — नौ दिन, बारह स्कन्ध · प्रसंगवार मूल श्लोक, शब्दार्थ, टीका, भावार्थ एवं कथा</p>'),
       ('<p class="title">श्रीमद् भागवत महापुराण</p>', '<p class="title">श्रीमद्देवीभागवत महापुराण</p>'),
       ('सप्ताह कथा — सात दिन</h2>', 'नवाह कथा — नौ दिन</h2>'),
       ('पुस्तक के क्रम से — पहले मंगलाचरण एवं स्तोत्र, फिर सात दिवस।', 'माहात्म्य के अनुसार नवाह-यज्ञ के क्रम से — पहले माहात्म्य एवं विधि, फिर नौ दिवस (बारहों स्कन्ध)।'),
       ('>सप्ताह</button>', '>नवाह</button>'),
       ("/^day-(\\d)(?:-([a-z-]+))?$/", "/^day-(\\d+)(?:-([a-z0-9-]+))?$/"),
       ("unit=i=>DAYS[i].tab?'स्तोत्र':'प्रसंग'", "unit=i=>'प्रसंग'"),
       ('जैसे अजामिल, ध्रुव, सुदामा', 'जैसे महिषासुर, शताक्षी, मणिद्वीप, नवरात्र'),
       ('॥ श्री गणेशाय नमः ॥</div>\n  <h1>', '॥ श्री गणेशाय नमः ॥ श्री जगदम्बायै नमः ॥</div>\n  <h1>')]
for a, b in rep:
    if a in s: s = s.replace(a, b)
    else: print('WARN not found:', a[:50])
s = re.sub(r'<div class="note">.*?</div>', '<div class="note">मूल पाठ: श्रीमद्देवीभागवत महापुराण (वेदव्यास) — दो मुद्रित संस्करणों (मूल संस्कृत संस्करण एवं नीलकण्ठी टीका सहित वेङ्कटेश्वर प्रेस संस्करण) का परस्पर मिलान कर। भावार्थ: स्वामी विज्ञानानन्द (हरिप्रसन्न चट्टोपाध्याय) के अनुवाद (1921–22) के आधार पर हिन्दी में। शब्दार्थ संस्कृत कोश व टीका के अनुसार। कथा-सार मूल अध्यायों का संक्षेप है।</div>', s, count=1, flags=re.S)
s = re.sub(r'<footer class="band">॥ नामसङ्कीर्तनं.*?</footer>', '<footer class="band">॥ सर्वचैतन्यरूपां तामाद्यां विद्यां च धीमहि । बुद्धिं या नः प्रचोदयात् ॥<br>॥ जय जगदम्बे ॥</footer>', s, count=1, flags=re.S)
s = re.sub(r'<figure class="poster">.*?</figure>', '', s, count=1, flags=re.S)
C9 = '["#7a1d2c","#7a3b1e","#6e5418","#2f5240","#24425f","#4a3466","#6a2440","#5c4a2a","#7a2a10","#5a1f4e"]'
s = re.sub(r'const C=\[[^\]]*\];', 'const C=' + C9 + ';', s, count=1)
out = f'{G}/granthalaya/devi-bhagavat'; os.makedirs(out, exist_ok=True)
for fn in ('app.webmanifest', 'guruji-cutout.webp'):
    p = f'{G}/granthalaya/shrimad-bhagavat/{fn}'
    if os.path.exists(p): open(f'{out}/{fn}', 'wb').write(open(p, 'rb').read())
open(f'{out}/index.html', 'w', encoding='utf-8').write(s)
nsh = sum(1 for d in DAYS for p in d['ps'] for b in p['b'] if b['k'] == 'sh')
nps = sum(len(d['ps']) for d in DAYS)
gi = f'{G}/granthalaya/index.html'; g = open(gi, encoding='utf-8').read()
g = re.sub(r'<a class="bk" href="devi-bhagavat/">.*?</a>', '', g, flags=re.S)
m = re.search(r'<a class="bk" href="shrimad-bhagavat/">(.*?)</a>', g, flags=re.S)
if m:
    icon = '<span class="i">दे</span>'  # चिह्न build/granth_badges.py लगाता है
    card = (f'<a class="bk" href="devi-bhagavat/">{icon}<span><b>श्रीमद्देवीभागवत — नवाह कथा</b><small>वेदव्यास कृत · 12 स्कन्ध · 9 दिवस · {nps} प्रसंग · {nsh} मूल श्लोक — शब्दार्थ, नीलकण्ठी टीका, भावार्थ एवं कथा</small>'
            '<span class="tg app">ऐप</span><span class="tg">ऑफ़लाइन</span><span class="tg">9 दिन</span></span></a>')
    g = g[:m.end()] + card + g[m.end():]
open(gi, 'w', encoding='utf-8').write(g)
print('built devi-bhagavat', len(s) // 1024, 'KB · days', len(DAYS), '· prasang', nps, '· shlok', nsh, '· card', bool(m))
