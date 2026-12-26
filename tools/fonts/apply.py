# -*- coding: utf-8 -*-
"""परम्परागत फ़ॉन्ट — पूरे पोर्टल व ग्रंथालय में (ऑफ़लाइन भी)
संस्कृत/श्लोक: Tiro Devanagari Sanskrit · हिन्दी पाठ: Tiro Devanagari Hindi · गुजराती: Rasa · शीर्षक: Yatra One
फ़ॉन्ट-फ़ाइलें tools/fonts/ में रखी हैं (SIL OFL) और /granthalaya/fonts/ पर प्रकाशित होती हैं।
usage: python3 tools/fonts/apply.py <site-dir>"""
import os, re, sys, glob, shutil
G = sys.argv[1]
SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(G, 'granthalaya', 'fonts'); os.makedirs(OUT, exist_ok=True)
for f in os.listdir(SRC):
    if f.endswith(('.woff2', '.css')):
        shutil.copyfile(os.path.join(SRC, f), os.path.join(OUT, f))

HI, SA, GU = "'Tiro Devanagari Hindi'", "'Tiro Devanagari Sanskrit'", "'Rasa'"
# आधुनिक sans फ़ॉन्ट → परम्परागत
REPL = [(r"""(?<!family=)(['"]?)(Mukta|Poppins|Noto Sans Devanagari|Noto Serif Devanagari|Hind|Sahitya)\1(?=\s*[,;'"}\)!])""", HI),
        (r"""(?<!family=)(['"]?)(Noto Sans Gujarati|Noto Serif Gujarati|Hind Vadodara|Mukta Vaani)\1(?=\s*[,;'"}\)!])""", GU)]
STYLE = ('<!--tf--><link rel="stylesheet" href="/granthalaya/fonts/trad.css"><style>'
         ':lang(gu),[lang=gu]{font-family:' + GU + ',' + HI + ',serif}'
         '</style><!--/tf-->')

def fix(t):
    t = re.sub(r'<!--tf-->.*?<!--/tf-->', '', t, flags=re.S)
    for a, b in REPL:
        t = re.sub(a, b, t)
    # Tiro के बाद गुजराती लिपि हेतु Rasa (Tiro में गुजराती अक्षर नहीं)
    t = re.sub(r"('Tiro Devanagari (?:Hindi|Sanskrit)')(?!\s*,\s*'Rasa')", r"\1,'Rasa'", t)
    t = re.sub(r"('Rasa')(\s*,\s*'Rasa')+", r"\1", t)
    i = t.find('</head>')
    return t[:i] + STYLE + t[i:] if i > 0 else t

files = glob.glob(f'{G}/granthalaya/index.html') + glob.glob(f'{G}/granthalaya/*/index.html') + \
        [f'{G}/{p}' for p in ('portal.html', 'kundli/index.html', 'muhurat/index.html', 'namkaran/index.html', 'yajman/index.html')]
n = 0
for f in files:
    if not os.path.isfile(f):
        continue
    t = open(f, encoding='utf-8').read()
    u = fix(t)
    if u != t:
        open(f, 'w', encoding='utf-8').write(u); n += 1
print('traditional fonts', n, 'pages')
