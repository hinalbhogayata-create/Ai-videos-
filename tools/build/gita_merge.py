#!/usr/bin/env python3
"""गीता प्रवचन-नोट को गीता पोथी के फ़ोल्डर में: granthalaya/shrimad-bhagavad-gita/pravachan-note/ (idempotent)।
पुराना पता redirect बनता है; पोथी के मुख-पृष्ठ पर फ़ोल्डर; ग्रंथालय सूची से अलग कार्ड हटता है।"""
import sys, os, re
G = sys.argv[1] + '/granthalaya'
old = f'{G}/gita-pravachan-note/index.html'; new_d = f'{G}/shrimad-bhagavad-gita/pravachan-note'
t = open(old, encoding='utf-8').read()
if 'http-equiv="refresh"' not in t:  # claude_export ने अभी-अभी नया पेज लिखा
    t = t.replace('<a href="../" aria-label="ग्रंथालय"', '<a href="../" aria-label="गीता पोथी"', 1).replace('← ग्रंथालय</a>', '← गीता पोथी</a>', 1)
    t = (t.replace('"../../', '"../../../').replace('href="../nirnay-sindhu/"', 'href="../../nirnay-sindhu/"'))  # एक स्तर गहरा
    os.makedirs(new_d, exist_ok=True); open(f'{new_d}/index.html', 'w', encoding='utf-8').write(t)
    open(old, 'w', encoding='utf-8').write('<!DOCTYPE html><html lang="hi"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=../shrimad-bhagavad-gita/pravachan-note/">'
        '<link rel="canonical" href="../shrimad-bhagavad-gita/pravachan-note/"><title>गीता प्रवचन-नोट</title></head><body>'
        '<a href="../shrimad-bhagavad-gita/pravachan-note/">गीता पोथी › प्रवचन-नोट</a></body></html>')
# पोथी मुख-पृष्ठ: अठारह अध्याय के बाद "प्रवचन-नोट (विस्तृत)" फ़ोल्डर
P = f'{G}/shrimad-bhagavad-gita/index.html'; s = open(P, encoding='utf-8').read()
A = "return folder('',C[i],tabOf(d,i),d.n,d.d,d.ps.length+' '+unit(i),k,`data-go=\"day-${i+1}\"`)}).join('')}"
B = A + "${folder('','#2c6e8f','प्रवचन-नोट','श्रीमद्भगवद्गीता प्रवचन-नोट (विस्तृत)','प्रवचन हेतु विस्तृत टिप्पणियाँ · भूमिका, अध्याय-सार, कथा-दृष्टान्त','लेख',ORDER.length,`onclick=\"location.href='pravachan-note/'\"`)}"
if B not in s:
    assert A in s, 'gita home grid not found'; s = s.replace(A, B, 1)
    open(P, 'w', encoding='utf-8').write(s)
# ग्रंथालय सूची: अलग कार्ड हटाएँ, गीता कार्ड में उल्लेख
I = f'{G}/index.html'; s = open(I, encoding='utf-8').read()
s = re.sub(r'<a class="bk" href="gita-pravachan-note/">.*?</a>(?=<a class="bk"|</div>)', '', s, count=1, flags=re.S)
s = s.replace('<b>श्रीमद्भगवद्गीता प्रवचन पोथी</b><small>', '<b>श्रीमद्भगवद्गीता प्रवचन पोथी</b><small>प्रवचन-नोट (विस्तृत) सहित · ', 1) if 'प्रवचन-नोट (विस्तृत) सहित' not in s else s
open(I, 'w', encoding='utf-8').write(s)
print('gita merged')
