"""rules.js + bphs24.json → <site>/kundli/js/pramana.js   उपयोग: build.py <site-dir>"""
import sys, json, os
D = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(D, 'rules.js'), encoding='utf-8').read()
data = json.load(open(os.path.join(D, 'bphs24.json'), encoding='utf-8'))
assert src.count('/*BPHS24*/null') == 1
out = src.replace('/*BPHS24*/null', json.dumps(data, ensure_ascii=False, separators=(',', ':')))
open(os.path.join(sys.argv[1], 'kundli/js/pramana.js'), 'w', encoding='utf-8').write(out)
print('pramana.js', len(out))
import shutil
shutil.copy(os.path.join(D, 'pramana-ui.js'), os.path.join(sys.argv[1], 'kundli/js/pramana-ui.js'))
shutil.copy(os.path.join(D, 'prashna-pramana.js'), os.path.join(sys.argv[1], 'kundli/js/prashna-pramana.js'))
css = os.path.join(sys.argv[1], 'kundli/css/style.css'); c = open(css, encoding='utf-8').read()
add = open(os.path.join(D, 'pramana.css'), encoding='utf-8').read()
M = '/* ==== प्रमाण-फलादेश ==== */'; i = c.find(M)
if i >= 0:
    j = c.find('/* ==== ', i + len(M)); c = c[:i] + add + (c[j:] if j > 0 else '')
else:
    c = c.rstrip() + '\n' + add
open(css, 'w', encoding='utf-8').write(c); print('css ok')
# दशा-प्रमाण (BPHS अ.४७)
dp = open(os.path.join(D, 'dasha-pramana.src.js'), encoding='utf-8').read()
v47 = json.load(open(os.path.join(D, 'bphs47.json'), encoding='utf-8'))
assert dp.count('/*V47*/null') == 1
vad = json.load(open(os.path.join(D, 'bphs_ad.json'), encoding='utf-8'))
open(os.path.join(sys.argv[1], 'kundli/js/dasha-pramana.js'), 'w', encoding='utf-8').write(dp.replace('/*V47*/null', json.dumps(v47, ensure_ascii=False, separators=(',', ':'))).replace('/*VAD*/null', json.dumps(vad, ensure_ascii=False, separators=(',', ':'))))
print('dasha-pramana.js ok')
