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
page = page.replace('<header class="top"><div class="in">', '<header class="top"><div class="in"><p style="margin:0 0 6px"><a href="../" style="color:#f1cf73">← ग्रंथालय</a></p>', 1)
out = f'{G}/granthalaya/vastu'; os.makedirs(out, exist_ok=True)
open(f'{out}/index.html', 'w', encoding='utf-8').write(page)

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
