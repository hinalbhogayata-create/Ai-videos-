#!/usr/bin/env python3
"""granthalaya/vishnu-puran/ — श्रीविष्णुमहापुराण: संस्कृत मूल, अंश → अध्याय → श्लोक (वक्ता सहित)
मूल पाठ: The Critical Edition of the Viṣṇupurāṇam, ed. M. M. Pathak, Oriental Institute, Vadodara 1997-99
(GRETIL e-text, input Peter Schreiner) → parse.py → data/vp.json (देवनागरी)।
ढाँचा: granthalaya/shrimad-bhagavat/index.html (ताला, मेनू, रेंडरर)। Usage: build.py <gh-pages worktree>"""
import sys, os, re, json
H = os.path.dirname(os.path.abspath(__file__)); G = sys.argv[1]
D = '०१२३४५६७८९'; dv = lambda x: ''.join(D[int(c)] if c.isdigit() else c for c in str(x))
ORD = ['प्रथम', 'द्वितीय', 'तृतीय', 'चतुर्थ', 'पञ्चम', 'षष्ठ']
A = json.load(open(f'{H}/data/vp.json', encoding='utf-8'))
DAYS = []
for a in A:
    day = {'n': ORD[a['n'] - 1] + ' अंश', 'd': dv(len(a['ch'])) + ' अध्याय', 'ps': []}
    for c in a['ch']:
        nv = len({b['n'] for b in c['b']})
        P = {'id': f"a{a['n']}-c{c['n']}", 't': f"{ORD[a['n'] - 1]} अंश · अध्याय {dv(c['n'])}",
             'ref': f"श्रीविष्णुपुराण {dv(a['n'])}.{dv(c['n'])} · {dv(nv)} श्लोक/खण्ड", 'b': []}
        for b in c['b']:
            if b.get('sp'): P['b'].append({'k': 'lbl', 't': b['sp']})
            P['b'].append({'k': 'sh', 't': '\n'.join(b['t']), 'g': 1, 'r': f"श्रीविष्णुपुराण {dv(a['n'])}.{dv(c['n'])}.{dv(b['n'])}"})
        if c.get('end'): P['b'].append({'k': 'h', 't': '॥ ' + c['end'] + ' ॥'})
        day['ps'].append(P)
    DAYS.append(day)
src = open(f'{G}/granthalaya/shrimad-bhagavat/index.html', encoding='utf-8').read()
j = src.find('const DAYS='); _, end = json.JSONDecoder().raw_decode(src[j + 11:])
s = src[:j] + 'const DAYS=' + json.dumps(DAYS, ensure_ascii=False, separators=(',', ':')) + src[j + 11 + end:]
for tid in ('sdData', 'shData'): s = re.sub(r'<script id="%s">.*?</script>' % tid, '', s, flags=re.S)
for tid in ('sdCss', 'shCss'): s = re.sub(r'<style id="%s">.*?</style>' % tid, '', s, flags=re.S)
s = s.replace("function blk(b){return blk0(b)+((b.k==='sh'||b.k==='ad')&&b.r&&window.sdBox?(window.shBox?shBox(b.r):'')+sdBox(b.r):'')}",
  "function blk(b){return blk0(b)}")
assert 'function blk(b){return blk0(b)}' in s
CSS = '<style id="vpCss">.shlok{text-align:center}</style>'
s = s.replace('</head>', CSS + '</head>', 1)
# पाठ-परिवर्तन
rep = [('<title>श्रीमद् भागवत सप्ताह अध्ययन', '<title>श्रीविष्णुमहापुराण'),
       ('<h1>श्रीमद् भागवत सप्ताह अध्ययन</h1>', '<h1>श्रीविष्णुमहापुराण</h1>'),
       ('<p>सप्ताह कथा — सात दिन, प्रसंगवार श्लोक और उदाहरण</p>', '<p>छह अंश · १२६ अध्याय · संस्कृत मूल (पराशर–मैत्रेय संवाद)</p>'),
       ('<p class="title">श्रीमद् भागवत महापुराण</p>', '<p class="title">श्रीविष्णुमहापुराण</p>'),
       ('सप्ताह कथा — सात दिन</h2>', 'छह अंश</h2>'),
       ('पुस्तक के क्रम से — पहले मंगलाचरण एवं स्तोत्र, फिर सात दिवस।', 'अंश चुनें, फिर अध्याय — हर अध्याय के सभी श्लोक क्रम से।'),
       ('>सप्ताह</button>', '>अंश</button>'),
       ("/^day-(\\d)(?:-([a-z-]+))?$/", "/^day-(\\d+)(?:-([a-z0-9-]+))?$/"),
       ("unit=i=>DAYS[i].tab?'स्तोत्र':'प्रसंग'", "unit=i=>'अध्याय'"),
       ('जैसे अजामिल, ध्रुव, सुदामा', 'जैसे ध्रुव, प्रह्लाद, पृथु, अध्याय'),
       ("tabOf=(d,i)=>d.tab||('दिन '+(i+1))", "tabOf=(d,i)=>d.tab||('अंश '+(i+1))"),
       ('उसके अंदर प्रसंगों के फ़ोल्डर मिलेंगे', 'उसके अंदर अध्यायों के फ़ोल्डर मिलेंगे'),
       ('placeholder="प्रसंग खोजें', 'placeholder="श्लोक/अध्याय खोजें'), ('aria-label="प्रसंग खोजें"', 'aria-label="खोजें"'),
       ("<p>कोई प्रसंग नहीं मिला।</p>", "<p>कुछ नहीं मिला।</p>"),
       ('ORDER=DAYS[L].tab?[L,...DAYS.slice(0,L).map((_,i)=>i)]:DAYS.map((_,i)=>i)', 'ORDER=DAYS.map((_,i)=>i)'),
       ('॥ श्री गणेशाय नमः ॥</div>\n  <h1>', '॥ ॐ नमो भगवते वासुदेवाय ॥</div>\n  <h1>')]
for a, b in rep:
    if a in s: s = s.replace(a, b)
    else: print('WARN not found:', a[:50])
s = re.sub(r'<div class="note">.*?</div>', '<div class="note">मूल पाठ: श्रीविष्णुपुराण का आलोचनात्मक संस्करण — सं. एम. एम. पाठक, ओरिएण्टल इंस्टिट्यूट, वडोदरा (१९९७–९९); ई-पाठ GRETIL (गोएटिंगेन), टंकण पीटर श्राइनर। केवल मुख्य पाठ; प्रक्षिप्त पाठान्तर छोड़े गए। वक्ता-नाम मूल संस्करण के अनुसार। अर्थ/टीका अपनी ओर से नहीं जोड़ी गई।</div>', s, count=1, flags=re.S)
s = re.sub(r'<footer class="band">॥ नामसङ्कीर्तनं.*?</footer>', '<footer class="band">॥ विष्णोः सकाशादुद्भूतं जगत्तत्रैव च स्थितम् । स्थितिसंयमकर्तासौ जगतोऽस्य जगच्च सः ॥ (१.१.३१)</footer>', s, count=1, flags=re.S)
s = re.sub(r'<figure class="poster">.*?</figure>', '', s, count=1, flags=re.S)
C9 = '["#1f4fa3","#24425f","#2f5240","#4a3466","#6e5418","#7a1d2c"]'
s = re.sub(r'const C=\[[^\]]*\];', 'const C=' + C9 + ';', s, count=1)
out = f'{G}/granthalaya/vishnu-puran'; os.makedirs(out, exist_ok=True)
for fn in ('app.webmanifest', 'guruji-cutout.webp'):
    p = f'{G}/granthalaya/shrimad-bhagavat/{fn}'
    if os.path.exists(p): b = open(p, 'rb').read(); open(f'{out}/{fn}', 'wb').write(b.replace('श्रीमद् भागवत'.encode(), 'श्रीविष्णुपुराण'.encode()) if fn.endswith('manifest') else b)
open(f'{out}/index.html', 'w', encoding='utf-8').write(s)
nsh = sum(1 for d in DAYS for p in d['ps'] for b in p['b'] if b['k'] == 'sh')
gi = f'{G}/granthalaya/index.html'; g = open(gi, encoding='utf-8').read()
g = re.sub(r'<a class="bk" href="vishnu-puran/">.*?</a>', '', g, flags=re.S)
m = re.search(r'<a class="bk" href="shrimad-bhagavat/">(.*?)</a>', g, flags=re.S)
if m:
    card = ('<a class="bk" href="vishnu-puran/"><span class="i">वि</span><span><b>श्रीविष्णुमहापुराण — संस्कृत मूल</b><small>पराशर कृत · 6 अंश · 126 अध्याय · '
            f'{nsh} श्लोक/खण्ड · आलोचनात्मक संस्करण (वडोदरा)</small><span class="tg app">ऐप</span><span class="tg">ऑफ़लाइन</span><span class="tg">6 अंश</span></span></a>')
    g = g[:m.end()] + card + g[m.end():]
open(gi, 'w', encoding='utf-8').write(g)
print('built vishnu-puran', len(s) // 1024, 'KB · ansh', len(DAYS), '· adhyay', sum(len(d['ps']) for d in DAYS), '· shlok', nsh, '· card', bool(m))
