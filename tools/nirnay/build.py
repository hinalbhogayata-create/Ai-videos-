#!/usr/bin/env python3
"""granthalaya/nirnay-sindhu/ — निर्णय-सिन्धु खोज: निर्णयसिन्धु, धर्मसिन्धु, मुहूर्तचिन्तामणि, वीरमित्रोदय (समयप्रकाश, आह्निकप्रकाश)
का पूरा पाठ (पन्ना-दर-पन्ना) + प्रकरण-सूची + निर्णय-कार्ड (शुद्ध प्रमाण सहित) + पर्व-काल गणना। पूरी तरह ऑफ़लाइन।
ताला, मेनू, फ़ुटर — nitya-tarpan-vidhi से (दिवस मुहूर्त की तरह)। हर ग्रंथालय-पेज के ⋯ मेनू में और ग्रंथालय के ऐप-फ़ोल्डर में लिंक।
Usage: build.py <gh-pages worktree>"""
import sys, os, re, json, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from clean import clean
G = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__))
src = open(f'{G}/granthalaya/nitya-tarpan-vidhi/index.html', encoding='utf-8').read()
out = f'{G}/granthalaya/nirnay-sindhu'; os.makedirs(out + '/data', exist_ok=True)
head_top = src[:src.index('<style>\n:root')]
nb_to_head = src[src.index('<!--nb-->'):src.index('</head>')]
b0 = src.index('<body>'); lk = src.index('document.getElementById("nLockF")', b0)
body_lock = src[b0:src.index('</script>', lk) + 9]
tail = src[src.index('<!--nf-->'):]
head_top = re.sub(r'<title>[^<]*</title>\n?', '', head_top)
head_top = head_top.replace('<meta name="viewport" content="width=device-width, initial-scale=1">',
 '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n<title>निर्णय-सिन्धु खोज · Nirnay Sindhu · Niyati</title>\n'
 '<link rel="apple-touch-icon" href="../aaj-ka-panchang/icon-180.png">\n<meta name="theme-color" content="#5c0f12">')
pk = open(os.path.join(H, '..', 'panchang', 'pk.js'), encoding='utf-8').read().replace(
 'window.PK={', 'window.PKX={sunLon:sunLon,moonLon:moonLon,ayan:ayan,sunTimes:sunTimes};window.PK={', 1)
assert 'window.PKX' in pk
# ---- ग्रंथ, पृष्ठ-क्रमांक, प्रकरण-सूची ----
BOOKS = []; NPG = {}; NTOC = {}
SHORT = {'nh': 'निर्णयसिन्धु हिन्दी टीका', 'ns': 'निर्णयसिन्धु', 'ds': 'धर्मसिन्धु', 'mc': 'मुहूर्तचिन्तामणि', 'sp': 'समयप्रकाश', 'ap': 'आह्निकप्रकाश'}
NHMAP = {}
for bid in ['ns', 'nh', 'ds', 'mc', 'sp', 'ap']:
    d = json.load(open(f'{H}/data/{bid}.json', encoding='utf-8'))
    if 'map' in d: NHMAP = d.pop('map')
    for pg in d['pg']: pg[2] = clean(pg[2], dig=d['src'].startswith('ia:'))
    json.dump(d, open(f'{out}/data/{bid}.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    b = {'id': bid, 'n': d['n'], 's': SHORT[bid], 'a': d['a'], 'ed': d['ed']}
    if d['src'].startswith('ia:'): b['ia'] = d['src'][3:]
    else: b['ws'] = d['src'][3:]
    BOOKS.append(b)
    NPG[bid] = {str(p[0]): p[1] for p in d['pg']}
    tf = f'{H}/toc_{bid}.txt'
    if os.path.exists(tf):
        T = []
        for ln in open(tf, encoding='utf-8'):
            ln = ln.rstrip('\n')
            if not ln.strip(): continue
            if ln.startswith('#'): T.append(['#', ln[1:].strip()])
            else:
                l, t = ln.split(' ', 1); T.append([int(l), t])
        NTOC[bid] = T
    else:  # आह्निकप्रकाश: प्रकरण = पन्ने
        NTOC[bid] = [[p[0], p[1]] for p in d['pg']]
os.makedirs(out + '/covers', exist_ok=True)
for cf in os.listdir(f'{H}/covers'): shutil.copy(f'{H}/covers/{cf}', f'{out}/covers/{cf}')
CARDS = open(f'{H}/cards.js', encoding='utf-8').read()
# प्रमाण जाँच: हर कार्ड-प्रमाण का leaf ग्रंथ में मौजूद हो
for m in re.finditer(r"\['((?:[^'\\]|\\.)*)','(ns|ds|mc|sp|ap)',(\d+),", CARDS):
    assert m.group(3) in NPG[m.group(2)], ('leaf missing', m.group(2), m.group(3))
DATA_JS = ('window.NBOOKS=' + json.dumps(BOOKS, ensure_ascii=False) + ';window.NTOC=' + json.dumps(NTOC, ensure_ascii=False) +
           ';window.NHMAP=' + json.dumps(NHMAP, separators=(',', ':')) + ';window.NPG=' + json.dumps(NPG, ensure_ascii=False, separators=(',', ':')) + ';')
CSS = open(f'{H}/style.css', encoding='utf-8').read()
BODY = r"""
<main class="nz">
<header class="nhd"><small>ग्रंथालय · धर्म-निर्णय</small><h1>निर्णय-सिन्धु खोज</h1><p>निर्णयसिन्धु (हिन्दी टीका सहित) · धर्मसिन्धु · मुहूर्तचिन्तामणि · वीरमित्रोदय — मूल ग्रंथ, प्रमाण सहित</p></header>
<form id="nf" class="sb" role="search"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.2-4.2"/></svg><input id="nq" type="search" placeholder="जैसे: रक्षाबंधन में भद्रा, एकादशी पारणा…" autocomplete="off" enterkeyhint="search" aria-label="खोजें"><button type="submit">खोजें</button></form>
<nav class="ntb"><button type="button" id="ntk" class="on">🔍 निर्णय</button><button type="button" id="ntg">📚 ग्रंथ</button><button type="button" id="ntc">📅 पर्व-काल</button></nav>
<section id="nvk"><div id="nch" class="ch"></div><div id="nres"></div></section>
<section id="nvg" hidden></section>
<section id="nvc" hidden></section>
<p class="ft">सभी ग्रंथ सार्वजनिक (public-domain) मुद्रित संस्करणों से — Internet Archive / Digital Library of India / संस्कृत विकिस्रोत। पूरा टूल फ़ोन में ही चलता है — बिना नेट के भी।</p>
</main>
<div id="nsh" class="sh2" hidden></div>
"""
html = (head_top + '<style>' + CSS + '</style>\n' + nb_to_head + '</head>\n' + body_lock + '\n' + BODY +
        '<script src="../../kundli/js/npdf.js"></script>\n<script>' + pk + '</script>\n<script>' + DATA_JS + '</script>\n<script>' + CARDS + '</script>\n<script>' +
        open(f'{H}/lang.js', encoding='utf-8').read() + '\n' + open(f'{H}/app.js', encoding='utf-8').read().replace('/*@CAL@*/', open(f'{H}/cal.js', encoding='utf-8').read()) + '</script>\n' + tail)
html = html.replace('<h1>ग्रंथालय · Granthalaya</h1>', '<h1>निर्णय-सिन्धु खोज</h1>', 1)
# नित्य-तर्पण पेज के अपने अंश हटाएँ: हिंदी/संस्कृत पट्टी (sa) और मन्त्र-रंग/फ़ॉन्ट (typo) — यह टूल अपना फ़ॉन्ट/रंग रखता है
html = re.sub(r'<!--sa-->.*?<!--/sa-->\n?', '', html, flags=re.S)
html = re.sub(r'<link rel="stylesheet" id="tyF"[^>]*>', '', html)
for tid in ('tyCss',): html = re.sub(r'<style id="%s">.*?</style>' % tid, '', html, flags=re.S)
for tid in ('tyJs', 'tyDk'): html = re.sub(r'<script id="%s">.*?</script>' % tid, '', html, flags=re.S)
if 'family=Mukta' not in html:
    html = html.replace('</head>', '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Mukta:wght@400;500;600;700&family=Tiro+Devanagari+Sanskrit&family=Yatra+One&display=swap"></head>', 1)
open(f'{out}/index.html', 'w', encoding='utf-8').write(html)
# ---- हर ग्रंथालय-पेज के ⋯ मेनू में लिंक ----
ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.2-4.2"/><path d="M8.5 11h5M11 8.5v5"/></svg>'
n = 0
for f in [f'{G}/granthalaya/index.html'] + sorted(__import__('glob').glob(f'{G}/granthalaya/*/index.html')):
    s = open(f, encoding='utf-8').read()
    s = re.sub(r'<!--nzm-->.*?<!--/nzm-->', '', s, flags=re.S)
    i = s.find('<div class="nb-m">')
    if i < 0: continue
    href = 'nirnay-sindhu/' if f.endswith('granthalaya/index.html') else '../nirnay-sindhu/'
    j = s.index('</div>', i)
    s = s[:j] + f'<!--nzm--><a href="{href}">{ICON}<span>निर्णय-सिन्धु</span></a><!--/nzm-->' + s[j:]
    open(f, 'w', encoding='utf-8').write(s); n += 1
# ---- ग्रंथालय: ऐप-फ़ोल्डर में टाइल ----
p = f'{G}/granthalaya/index.html'; s = open(p, encoding='utf-8').read()
s = re.sub(r'<!--nzt-->.*?<!--/nzt-->', '', s, flags=re.S)
a = s.index('<a class="tool" href="vastu/"')
if '<a class="tool" href="nirnay-sindhu/"' not in s: s = s[:a] + '<!--nzt--><a class="tool" href="nirnay-sindhu/" style="--c:#8e1d29"><em>📜</em><b>निर्णय-सिन्धु</b><small>व्रत · मुहूर्त · प्रमाण</small></a><!--/nzt-->' + s[a:]
open(p, 'w', encoding='utf-8').write(s)
print('built', out, len(html), 'menus', n)
