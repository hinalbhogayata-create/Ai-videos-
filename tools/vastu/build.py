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
GURU = ('<style>.gvb{position:relative;overflow:hidden;text-align:center;padding:14px 12px;margin:0;border-radius:22px;background:radial-gradient(120% 95% at 50% 30%,#fffaf0 0%,#f6e3b8 48%,#d9a85a 82%,#8a4a1c 100%);color:#5c0a0a}'
        '.gvf{position:relative;display:inline-block;isolation:isolate}.gvs{margin:6px 0 0;font:600 clamp(13px,3vw,16px)/1.5 "Tiro Devanagari Sanskrit",serif;color:#6b2a10}.gvs b{display:block;font:400 clamp(19px,4.4vw,26px)/1.3 "Yatra One",serif;color:#7a1508}'
        '.gvk{margin:2px 0 0;font:400 clamp(16px,3.8vw,22px)/1.3 "Yatra One",serif;color:#7a1508}</style>'
        '<section class="gvb" aria-label="गुरु वंदना"><div class="gvf"><img src="guruji-cutout.webp" alt="परम पूज्य डॉ. नरेंद्र कुमार पंड्या जी" width="760" height="683"></div>'
        '<p class="gvs">॥ सद्गुरु कृपा से ॥<b>परम पूज्य डॉ. नरेंद्र कुमार पंड्या जी</b></p><p class="gvk">॥ गुरु कृपा ही केवलम् ॥</p></section>')
assert '<!--guru-->' in page
page = page.replace('<!--guru-->', GURU, 1)
out = f'{G}/granthalaya/vastu'; os.makedirs(out, exist_ok=True)
open(f'{out}/index.html', 'w', encoding='utf-8').write(page)
import shutil; shutil.copyfile(f'{G}/granthalaya/markandeya-pujan/guruji-cutout.webp', f'{out}/guruji-cutout.webp')
# Pandit-ji portal: a tile shown after the portal is unlocked (the link list itself is encrypted)
pp = f'{G}/portal.html'; pt = open(pp, encoding='utf-8').read()
TILE = "main.push({ icon: '🧭', title: 'वास्तु विचार', desc: 'Vastu Vichar · नक्शा · PDF', url: 'https://www.niyatiweddings.co.uk/granthalaya/vastu/' });"
if TILE not in pt:
    anc = "if (lib.length) main.push({ ...lib[0], icon: '📚', title: 'ग्रंथालय', desc: 'Granthalaya · पूजा पद्धति' });"
    assert anc in pt
    pt = pt.replace(anc, anc + '\n  ' + TILE, 1); open(pp, 'w', encoding='utf-8').write(pt); print('portal tile added')

gi = f'{G}/granthalaya/index.html'
t = open(gi, encoding='utf-8').read()
NEWC = ('<a class="bk" href="vastu/"><span class="i">वा</span><span><b>वास्तु विचार · Vastu Vichar</b>'
        '<small>घर का नक्शा / फ़ोटो दें — कमरों की दिशा, मुख्य द्वार के ३२ पद, ब्रह्मस्थान; संस्कृत श्लोक व ग्रंथ-प्रमाण सहित सही/गलत; उपाय · नक्शे सहित PDF रिपोर्ट · हिन्दी / English</small>'
        '<span class="tg app">ऐप</span><span class="tg">UK / India</span></span></a>')
if 'href="vastu/"' in t:
    i = t.index('<a class="bk" href="vastu/"'); j = t.index('</a>', i) + 4
    if t[i:j] != NEWC:
        t = t[:i] + NEWC + t[j:]; open(gi, 'w', encoding='utf-8').write(t); print('index card updated')
else:
    card = ('<a class="bk" href="vastu/"><span class="i">वा</span><span><b>वास्तु विश्लेषण</b>'
            '<small>घर का नक्शा / फ़ोटो दें — कमरों की दिशा, मुख्य द्वार के ३२ पद, ब्रह्मस्थान, आकार; दोष, गुण व उपाय · पता/पोस्टकोड से भवन का मुख व सैटेलाइट मैप</small>'
            '<span class="tg app">ऐप</span><span class="tg">UK / India</span></span></a>')
    i = t.index('href="markandeya-pujan/"'); j = t.index('</a>', i) + 4
    t = t[:j] + card + t[j:]
    open(gi, 'w', encoding='utf-8').write(t)
    print('index card added')
print('built', out, len(page))
