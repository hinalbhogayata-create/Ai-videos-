#!/usr/bin/env python3
"""यजमान विवरण फ़ॉर्म: /yajman/ पेज + kundli/js/yf.js, और कुंडली / मुहूर्त / संस्कार पेजों में स्क्रिप्ट।
Idempotent. Usage: patch.py <gh-pages worktree>"""
import hashlib, os, re, shutil, sys
G = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(f'{G}/yajman', exist_ok=True)
shutil.copyfile(f'{HERE}/index.html', f'{G}/yajman/index.html')
shutil.copyfile(f'{HERE}/yf.js', f'{G}/kundli/js/yf.js')
for f in ('acharya.webp', 'acharya-og.jpg', 'gotra.js'): shutil.copyfile(f'{HERE}/{f}', f'{G}/yajman/{f}')
os.makedirs(f'{G}/places', exist_ok=True); shutil.copyfile(f'{HERE}/../places/world-cities2.js', f'{G}/places/world-cities2.js')
_t = open(f'{G}/yajman/index.html', encoding='utf-8').read().replace('src="gotra.js"', 'src="gotra.js?v=' + hashlib.sha1(open(f'{HERE}/gotra.js', 'rb').read()).hexdigest()[:8] + '"'); open(f'{G}/yajman/index.html', 'w', encoding='utf-8').write(_t)
V = hashlib.sha1(open(f'{HERE}/yf.js', 'rb').read()).hexdigest()[:8]
RX = re.compile(r'<script src="[^"]*kundli/js/yf\.js[^"]*"></script>\n?|<script src="js/yf\.js[^"]*"></script>\n?')

def put(path, anchor_rx, tag, before):
    p = f'{G}/{path}'; t = open(p, encoding='utf-8').read(); t = RX.sub('', t)
    m = re.search(anchor_rx, t); assert m, f'anchor {path}'
    t = t[:m.start()] + tag + '\n' + t[m.start():] if before else t[:m.end()] + '\n' + tag + t[m.end():]
    open(p, 'w', encoding='utf-8').write(t)

put('kundli/index.html', r'<script src="js/place-search\.js[^"]*"></script>', f'<script src="js/yf.js?v={V}"></script>', False)
put('muhurat/index.html', r'<script src="cities\.js[^"]*"></script>', f'<script src="/kundli/js/yf.js?v={V}"></script>', True)
put('granthalaya/sanskar-paddhati/index.html', r'<script src="\.\./\.\./namkaran/lib/astro\.js[^"]*"></script>', f'<script src="../../kundli/js/yf.js?v={V}"></script>', True)
put('namkaran/index.html', r'<script src="\.\./namkaran/lib/astro\.js[^"]*"></script>', f'<script src="../kundli/js/yf.js?v={V}"></script>', True)
# नामकरण लेखन-फ़ॉर्म (IIFE के भीतर) तक yf.js की पहुँच
_p = f'{G}/namkaran/index.html'; _t = open(_p, encoding='utf-8').read()
if 'window.__LKP=' not in _t:
    assert _t.count('function lkReset(') == 1
    _t = _t.replace('function lkReset(', "window.__LKP=function(p){LK.p=p||null;LK.gs=1;LK.noFill=1;lkRun()};\nfunction lkReset(", 1)
    open(_p, 'w', encoding='utf-8').write(_t)
print('yajman ok', V)

# पंडित पोर्टल: यजमान का लौटा फ़ॉर्म पोर्टल-ऐप में ही खोलने का बटन
shutil.copyfile(f'{HERE}/yfin.js', f'{G}/kundli/js/yfin.js')
VI = hashlib.sha1(open(f'{HERE}/yfin.js', 'rb').read()).hexdigest()[:8]
for _f in ('portal.html', 'muhurat/index.html', 'namkaran/index.html'):
    _p = f'{G}/{_f}'; _t = open(_p, encoding='utf-8').read()
    _t = re.sub(r'<script src="/kundli/js/yfin\.js[^"]*"></script>\n?', '', _t)
    if not _f.startswith('portal'): _t = _t.replace('</body>', f'<script src="/kundli/js/yfin.js?v={VI}"></script>\n</body>', 1)
    open(_p, 'w', encoding='utf-8').write(_t)
