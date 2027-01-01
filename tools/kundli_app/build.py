"""ऐप-मोड फ़ाइलें → <site>/kundli   उपयोग: build.py <site-dir>"""
import sys, os, shutil, json
D = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(sys.argv[1], 'kundli')
shutil.copy(os.path.join(D, 'appmode.js'), os.path.join(S, 'js/appmode.js'))
css = os.path.join(S, 'css/style.css'); c = open(css, encoding='utf-8').read()
M = '/* ==== ऐप-मोड ==== */'; add = open(os.path.join(D, 'appmode.css'), encoding='utf-8').read()
i = c.find(M)
if i >= 0:
    j = c.find('/* ==== ', i + len(M)); c = c[:i] + add + (c[j:] if j > 0 else '')
else:
    c = c.rstrip() + '\n' + add
open(css, 'w', encoding='utf-8').write(c)
m = os.path.join(S, 'app.webmanifest'); j = json.load(open(m, encoding='utf-8'))
j['start_url'] = '/kundli/?app=1'; j['theme_color'] = '#3d0809'
json.dump(j, open(m, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('ok')
