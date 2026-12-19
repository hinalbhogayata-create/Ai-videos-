#!/usr/bin/env python3
"""Claude पर बने बाकी पेज/लेख/फ़्लायर को वेबसाइट के ग्रंथालय में (पासवर्ड-लॉकर में) लाना —
ताकि Claude का खाता बंद होने पर भी सब कुछ niyatiweddings.co.uk पर चलता रहे।
स्रोत: tools/claude_export/src/ (Claude artifacts व Docs से उतारी गई प्रतियाँ)।
Usage: build.py <gh-pages worktree>"""
import sys, os, re, shutil, html, json
import markdown

G = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
S = os.path.join(here, 'src')
WA = '447459088180'

# ---- ग्रंथालय का लॉक (वास्तु विचार की तरह, नित्य तर्पण पेज से लिया गया) ----
src = open(f'{G}/granthalaya/nitya-tarpan-vidhi/index.html', encoding='utf-8').read()
HLOCK = re.search(r'<script>try\{if\(localStorage\.getItem\("niyati-acharya"\).*?</script>', src, re.S).group(0)
HSTYLE = re.search(r'<style>html\.nlock.*?</style>', src, re.S).group(0) + re.search(r'<!--nb-->.*?<!--/nb-->', src, re.S).group(0)
b0 = src.index('<body>') + 6; lk = src.index('document.getElementById("nLockF")', b0)
BLOCK = src[b0:src.index('</script>', lk) + 9]
_au = re.search(r'<!--au-->.*?<!--/au-->', src, re.S)
AU = _au.group(0) if _au else ''  # नया संस्करण आने पर अपने-आप ताज़ा (au.py)
BACK = ('<a href="../" aria-label="ग्रंथालय" style="position:fixed;left:10px;bottom:calc(12px + env(safe-area-inset-bottom));z-index:50;'
        'background:#5c0f12;color:#f1cf73;border:1px solid #d9ad3c;border-radius:999px;padding:8px 14px;font:600 15px/1 sans-serif;'
        'text-decoration:none;box-shadow:0 4px 12px rgba(0,0,0,.3)">← ग्रंथालय</a>')

def lock(page, title):
    page = re.sub(r'<head(\s[^>]*)?>', lambda m: m.group(0) + AU + '\n<meta name="robots" content="noindex, nofollow">\n'
                  '<link rel="icon" href="/images/favicon.png" type="image/png">\n' + HLOCK + '\n' + HSTYLE + '\n', page, count=1)
    blk = BLOCK.replace('<h1>ग्रंथालय · Granthalaya</h1>', f'<h1>{title}</h1>', 1)
    page = re.sub(r'<body(\s[^>]*)?>', lambda m: m.group(0) + '\n' + blk + '\n' + BACK + '\n', page, count=1)
    assert HLOCK in page and BACK in page, title
    return page

def out(slug, page, title):
    d = f'{G}/granthalaya/{slug}'; os.makedirs(d, exist_ok=True)
    open(f'{d}/index.html', 'w', encoding='utf-8').write(lock(page, title))
    print('built', slug, len(page))

def rd(n): return open(os.path.join(S, n), encoding='utf-8').read()

# ---- Claude की "टिप्पणी" सुविधा की जगह WhatsApp सुझाव (बिना Claude) ----
def no_claude_comments(p):
    a = '(async()=>{try{cm=await window.claude?.use?.("comments")}catch(e){cm=null}})();'
    if a not in p: return p
    p = p.replace(a, 'cm={wa:1};', 1)
    rep = ("const tx=(el.innerText||'').trim().slice(0,600);window.open('https://wa.me/" + WA + "?text='+encodeURIComponent('सुधार-सुझाव · '+document.title+'\\n\\n“'+tx+'”\\n\\nसुधार: '),'_blank');emsg.textContent='WhatsApp में सुझाव लिखें।';")
    p = re.sub(r"if\(!cm\)\{emsg\.textContent='[^']*';return;\}\s*try\{const r=await cm\.openComposer\(\{element:el\}\);[^\n]*", lambda m: rep, p, count=1)
    assert 'window.claude' not in p
    return p

# 1) पूरे HTML पेज (artifacts)
PAGES = [('school-visit-guide', 'school-visit-guide.html', 'Mandir School Visit Guide'),
         ('shrichakra-anukramanika', 'shrichakra-anukramanika.html', 'श्रीचक्र नित्यार्चन — चरण अनुक्रमणिका'),
         ('tulsi-vivah-video-script', 'tulsi-vivah-video-script.html', 'तुलसी विवाह — वीडियो स्क्रिप्ट'),
         ('gujarati-font-demo', 'gujarati-font-demo.html', 'Gujarati Font Demo')]
for slug, fn, title in PAGES:
    out(slug, no_claude_comments(rd(fn)), title)
shutil.copyfile(os.path.join(S, 'shrichakra-anukramanika-thumb.jpg'), f'{G}/granthalaya/shrichakra-anukramanika/thumb.jpg')

# वेबसाइट के श्रीचक्र पेज में भी यही बदलाव
_f = f'{G}/granthalaya/shrichakra-nityarchan/index.html'
_t = no_claude_comments(open(_f, encoding='utf-8').read())
open(_f, 'w', encoding='utf-8').write(_t)

# 2) Claude Docs (लेख) — एक सादा, पढ़ने योग्य पेज
DOC = '''<!DOCTYPE html>
<html lang="hi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · Niyati ग्रंथालय</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Tiro+Devanagari+Sanskrit&family=Mukta:wght@400;600;700&family=Yatra+One&display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#f8eedb;color:#2b1a12;font:18px/1.75 Mukta,"Noto Sans Devanagari",sans-serif}}
main{{max-width:820px;margin:0 auto;padding:22px 16px 90px}}
.top{{background:linear-gradient(120deg,#4a0a10,#7a1520);color:#ffe08a;border-radius:20px;padding:16px 18px;margin-bottom:18px;text-align:center}}
.top small{{display:block;color:#f8d9a0;letter-spacing:.1em;font-weight:700}}
h1{{font:400 clamp(26px,6vw,38px)/1.25 "Yatra One",serif;color:#7a1520;margin:.2em 0 .4em}}
.top h1{{color:#ffe08a;margin:0}}
h2{{font:400 clamp(21px,4.6vw,27px)/1.3 "Yatra One",serif;color:#7a1520;border-bottom:1px dashed #d9ad3c;padding-bottom:4px;margin:1.6em 0 .5em}}
h3{{color:#c43e00;margin:1.3em 0 .3em}}
blockquote{{margin:.8em 0;padding:10px 16px;background:#fffaf0;border-left:4px solid #c9861f;border-radius:10px;font-family:"Tiro Devanagari Sanskrit",serif;font-size:1.08em;color:#5c0a0a}}
table{{border-collapse:collapse;width:100%;display:block;overflow-x:auto;background:#fffdf8}}
th,td{{border:1px solid #e3c88f;padding:6px 8px;vertical-align:top}} th{{background:#f6e3b8}}
a{{color:#7a1520}} em{{color:#6b3a1a}} hr{{border:0;border-top:1px dashed #d9ad3c}}
.doc>p:first-of-type time{{color:#6e5a4c}}
@media print{{body{{background:#fff}} a[aria-label]{{display:none}}}}
</style>
</head>
<body>
<main><div class="top"><small>NIYATI GRANTHALAYA</small><h1>{title}</h1></div>
<article class="doc">
{body}
</article></main>
</body>
</html>
'''
def clean_doc(b):
    b = re.sub(r'\s*·\s*<span data-atom="mention"[^>]*>.*?</span>', '', b)
    b = re.sub(r'<span data-atom="mention"[^>]*>.*?</span>', '', b)
    b = re.sub(r'^\s*<h1[^>]*>.*?</h1>\s*', '', b, count=1, flags=re.S)  # शीर्षक ऊपर पट्टी में है
    return b

DOCS = [('saptapadi', 'saptapadi.frag.html', 'सप्तपदी — सात फेरे / Saptapadi'),
        ('tulsi-vivah-pujan', 'tulsi-vivah-pujan.frag.html', 'तुलसी विवाह पूजन पद्धति (संस्कृत)'),
        ('kharmas-video-script', 'kharmas-script.frag.html', 'खरमास (धनारक) — यूट्यूब वीडियो स्क्रिप्ट')]
for slug, fn, title in DOCS:
    out(slug, DOC.format(title=html.escape(title), body=clean_doc(rd(fn))), title)
md = rd('gita-pravachan-note.md')
md = re.sub(r'^\s*#\s.*\n', '', md, count=1)
md = re.sub(r'\s*·\s*@Hinal Bhogayata', '', md)
out('gita-pravachan-note', DOC.format(title='श्रीमद्भगवद्गीता प्रवचन-नोट (विस्तृत)',
    body=markdown.markdown(md, extensions=['tables', 'sane_lists'])), 'श्रीमद्भगवद्गीता प्रवचन-नोट')

# 3) फ़्लायर — Claude Design की फ़ाइलें सादे HTML में, फिर PNG चित्र
FL = [('good-morning', 'सुप्रभात — Good Morning (EHMCC)'), ('gopashtami-a4', 'गोपाष्टमी फ्लायर — A4'),
      ('gopashtami-greeting', 'गोपाष्टमी शुभकामनाएँ')]
fd = f'{G}/granthalaya/flyers'; os.makedirs(fd, exist_ok=True)
def dc_to_html(t):
    helm = re.search(r'<helmet>(.*?)</helmet>', t, re.S); helm = helm.group(1) if helm else ''
    body = re.search(r'<x-dc>(.*?)</x-dc>', t, re.S).group(1)
    body = re.sub(r'<helmet>.*?</helmet>', '', body, flags=re.S)
    pm = re.search(r"data-props='([^']*)'", t); props = json.loads(pm.group(1)) if pm else {}
    w, h = props.get('$preview', {}).get('width', 1080), props.get('$preview', {}).get('height', 1350)
    for k, v in props.items():
        if isinstance(v, dict) and 'default' in v: body = body.replace('{{%s}}' % k, str(v['default']))
    assert '{{' not in body
    ttl = re.search(r'<title>(.*?)</title>', t).group(1)
    return f'<!DOCTYPE html>\n<html lang="hi"><head><meta charset="utf-8"><title>{ttl}</title>\n{helm}\n</head><body style="margin:0">\n{body}\n</body></html>\n', w, h
sizes = {}
for n, _ in FL:
    page, w, h = dc_to_html(rd(f'flyers/{n}.dc.html'))
    open(f'{fd}/{n}.html', 'w', encoding='utf-8').write(page); sizes[n] = (w, h)
import subprocess
r = subprocess.run(['node', os.path.join(here, 'png.js'), fd] + [f'{n}:{w}:{h}' for n, (w, h) in sizes.items()], capture_output=True, text=True)
print('png', r.returncode, r.stderr[-300:])
for n in sizes: os.remove(f'{fd}/{n}.html')  # केवल चित्र रखें (बिना ताले के HTML नहीं)
cards = ''.join(f'<figure><a href="{n}.png" download><img src="{n}.png" alt="{t}" loading="lazy"></a><figcaption><b>{t}</b> · '
                f'<a href="{n}.png" download>⬇ PNG</a></figcaption></figure>' for n, t in FL)
FPAGE = f'''<!DOCTYPE html>
<html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>फ़्लायर संग्रह · Niyati ग्रंथालय</title>
<style>body{{margin:0;background:#f8eedb;font:17px/1.6 Mukta,sans-serif;color:#2b1a12}}main{{max-width:900px;margin:auto;padding:18px 14px 90px}}
h1{{text-align:center;color:#7a1520}}figure{{margin:0 0 22px;background:#fffdf8;border:1px solid #e3c88f;border-radius:16px;padding:10px;text-align:center}}
img{{max-width:100%;height:auto;border-radius:10px;box-shadow:0 4px 14px rgba(0,0,0,.15)}}a{{color:#7a1520}}</style></head>
<body><main><h1>🎨 फ़्लायर संग्रह</h1><p style="text-align:center">चित्र को छूकर डाउनलोड करें और WhatsApp पर भेजें।</p>{cards}</main></body></html>
'''
out('flyers', FPAGE, 'फ़्लायर संग्रह')

# 4) पुराने Claude-लिंक → वेबसाइट के पेज (पोर्टल की सूची एन्क्रिप्टेड है, इसलिए खुलते समय बदले जाते हैं)
MAP = {  # Claude artifact की छोटी ID और slug → वेबसाइट पथ
 'DyJraZ84HZqQQGaDTxa5C9': 'granthalaya/vastu/', '690a5186-1ae9-4f31-9f6f-ca050012bd6e': 'granthalaya/vastu/',
 'TBXcKDFbHiEchsbHdLm82b': 'granthalaya/nitya-tarpan-vidhi/', 'd405e7ff-69f1-4952-9585-97715126cce8': 'granthalaya/nitya-tarpan-vidhi/',
 'TK87zREjzgkCv4QPNwmUwM': 'granthalaya/school-visit-guide/', 'd5156195-edf2-435e-b739-10222b18e97c': 'granthalaya/school-visit-guide/',
 'DJrxrkYF3oYbYR8ALSvYLr': 'granthalaya/shrimad-bhagavat/', '63ac194d-c138-4c2f-a16c-e1e61672e753': 'granthalaya/shrimad-bhagavat/',
 'TSeU3fW7Ejm5WdPYwcnu5v': 'granthalaya/dakshin-puja-paddhati/', 'd62249f1-9ecb-4f2e-b7bf-7faedb528d25': 'granthalaya/dakshin-puja-paddhati/',
 'WnW1i4XgFGdE867SQAnaem': 'granthalaya/shrimad-bhagavad-gita/', 'f1335ec5-38d0-4d42-940b-0155354b346a': 'granthalaya/shrimad-bhagavad-gita/',
 'LkXZvZvpRLw1AMFFFDPyQJ': 'granthalaya/gita-pravachan-note/', '9ff17462-c60b-4457-a3d0-ed0829fd9897': 'granthalaya/gita-pravachan-note/',
 'A8mVxLxmqKRG3igysuxzSw': 'kundli/', '49f7e0c0-db4f-48af-adb3-6302c536627c': 'kundli/',
 '49nAP6TqtjrSqoJqgBh9n9': 'granthalaya/shrichakra-anukramanika/', '198532b3-7d15-4d0f-aeeb-4737ef18f01a': 'granthalaya/shrichakra-anukramanika/',
 'BSCxmyJjC2c9sZXx1XBybi': 'granthalaya/shrichakra-nityarchan/', '54805a3b-cd07-44b4-9ee2-269148d4a3ed': 'granthalaya/shrichakra-nityarchan/',
 '1nFfhKuH3GqgVeRvKfs9YV': 'granthalaya/flyers/', '06518234-299a-4bfa-99c8-f8ee34cff1f2': 'granthalaya/flyers/',
 'BUUQNAKzmy2VGcRYYRCByd': 'granthalaya/flyers/', '54d15b22-3fe8-4316-b285-aad013d72694': 'granthalaya/flyers/',
 'Q9s46GYChVwtc24oADEQ4x': 'granthalaya/saptapadi/', 'bb7efc5b-cd00-4204-a909-627ac0232c89': 'granthalaya/saptapadi/',
 'U6mQ5FUcXrgvzVTaZmSL1W': 'granthalaya/tulsi-vivah-pujan/', 'db74d2e4-407b-4d46-a805-27437b83fbb1': 'granthalaya/tulsi-vivah-pujan/',
 '7Kq6VFYZfedS7K3LSNYoFR': 'granthalaya/tulsi-vivah-video-script/', '3337dbf2-c7c9-48d3-8431-65354e90a744': 'granthalaya/tulsi-vivah-video-script/',
 'S8e6hvXQ8LwEAr3vQevfZo': 'granthalaya/kharmas-video-script/', 'cb85891b-5b8e-464f-98cc-ec2531de08fe': 'granthalaya/kharmas-video-script/',
 '4vvLD7nM8BAMQuu7Nh47J7': 'granthalaya/gujarati-font-demo/', '1fd2b3ca-1771-4584-8922-a269086d9b50': 'granthalaya/gujarati-font-demo/',
}
pp = f'{G}/portal.html'; pt = open(pp, encoding='utf-8').read()
JS = ('const CLMAP = ' + json.dumps(MAP) + ';\n'
      "const unClaude = u => { if (!/claude\\.(ai|site)|claudeusercontent/.test(u)) return u; for (const k in CLMAP) if (u.includes(k)) return 'https://www.niyatiweddings.co.uk/' + CLMAP[k]; return u; };\n")
A1 = "const local = u => u.replace(/^https:\\/\\/www\\.niyatiweddings\\.co\\.uk\\//, '');"
A1n = "const local = u => unClaude(u).replace(/^https:\\/\\/www\\.niyatiweddings\\.co\\.uk\\//, '');"
A2 = "const isLocal = u => u.startsWith('https://www.niyatiweddings.co.uk/');"
A2n = "const isLocal = u => unClaude(u).startsWith('https://www.niyatiweddings.co.uk/');"
pt = re.sub(r'const CLMAP = .*?\n(const unClaude = .*?\n)?', '', pt, count=1)
if A1n not in pt:
    assert A1 in pt and A2 in pt
    pt = pt.replace(A1, A1n, 1).replace(A2, A2n, 1)
pt = pt.replace(A1n, JS + A1n, 1)
open(pp, 'w', encoding='utf-8').write(pt); print('portal: Claude links remapped', len(MAP))
