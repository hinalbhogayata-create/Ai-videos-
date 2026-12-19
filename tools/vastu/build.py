#!/usr/bin/env python3
"""Build granthalaya/vastu/ (website, password-locked) from tools/vastu/index.html.
The same index.html is also published as a private Claude artifact (AI reads the plan there).
Usage: build.py <gh-pages worktree>"""
import sys, os, re
G = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
page = open(os.path.join(here, 'index.html'), encoding='utf-8').read()
src = open(f'{G}/granthalaya/nitya-tarpan-vidhi/index.html', encoding='utf-8').read()
hlock = re.search(r'<script>try\{if\(localStorage\.getItem\("niyati-acharya"\).*?</script>', src, re.S).group(0)
hstyle = re.search(r'<style>html\.nlock.*?</style>', src, re.S).group(0) + re.search(r'<!--nb-->.*?<!--/nb-->', src, re.S).group(0)
b0 = src.index('<body>') + 6; lk = src.index('document.getElementById("nLockF")', b0)
block = src[b0:src.index('</script>', lk) + 9]
block = block.replace('<h1>ग्रंथालय · Granthalaya</h1>', '<h1>वास्तु विचार · Vastu Vichar</h1>', 1)
page = page.replace('<head>\n', '<head>\n<meta name="robots" content="noindex, nofollow">\n' + hlock + '\n' + hstyle + '\n', 1)
page = page.replace('<link rel="preconnect"', '<link rel="icon" href="../../images/favicon.png" type="image/png">\n<link rel="preconnect"', 1)
page = page.replace('<body>\n', '<body>\n' + block + '\n', 1)
page = page.replace('<header class="top"><div class="in">', '<header class="top"><div class="in"><a href="../" aria-label="ग्रंथालय" style="color:#f1cf73;font-size:24px;text-decoration:none;padding:6px 4px;line-height:1">←</a>', 1)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'build'))
import gurucard
GURU = '<style>' + gurucard.css() + '</style>' + gurucard.html('guruji-cutout.webp')
assert '<!--guru-->' in page
page = page.replace('<!--guru-->', GURU, 1)
out = f'{G}/granthalaya/vastu'; os.makedirs(out, exist_ok=True)
open(f'{out}/index.html', 'w', encoding='utf-8').write(page)
import shutil; shutil.copyfile(f'{G}/granthalaya/markandeya-pujan/guruji-cutout.webp', f'{out}/guruji-cutout.webp')
# नक्शे की लिखावट पढ़ने हेतु (OCR, Tesseract.js — Apache-2.0) — फ़ोन में ही, बिना key
shutil.copytree(os.path.join(here, 'ocr'), f'{out}/ocr', dirs_exist_ok=True)
# नक्शे (Leaflet, BSD-2) — अपनी वेबसाइट से, किसी बाहरी CDN पर निर्भर नहीं
shutil.copytree(os.path.join(here, 'leaflet'), f'{out}/leaflet', dirs_exist_ok=True)
# Pandit-ji portal: a tile shown after the portal is unlocked (the link list itself is encrypted)
pp = f'{G}/portal.html'; pt = open(pp, encoding='utf-8').read()
TILE = "main.push({ icon: '🧭', title: 'वास्तु विचार', desc: 'Vastu Vichar · नक्शा · PDF', url: 'https://www.niyatiweddings.co.uk/granthalaya/vastu/' });"
if TILE not in pt:
    anc = "if (lib.length) main.push({ ...lib[0], icon: '📚', title: 'ग्रंथालय', desc: 'Granthalaya · पूजा पद्धति' });"
    assert anc in pt
    pt = pt.replace(anc, anc + '\n  ' + TILE, 1); open(pp, 'w', encoding='utf-8').write(pt); print('portal tile added')

# the granthalaya index card/tile is owned by tools/build/gindex2.py
print('built', out, len(page))
