#!/usr/bin/env python3
"""Pandit portal: replace the old Edinburgh 'आज का पंचांग' box with the UK / India sankalp-panchang widget.
Usage: portal.py <gh-pages worktree>   (idempotent)"""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skp
p = os.path.join(sys.argv[1], 'portal.html')
t = open(p, encoding='utf-8').read()
# 1) old panchang box out
t = re.sub(r'\n?\s*<div class="glass pan">\s*<h3>📿 आज का पंचांग.*?</div>\s*</div>', '', t, count=1, flags=re.S)
# 2) old panchang JS out (script loader + function)
t = re.sub(r"\n\s*const s = document\.createElement\('script'\); s\.src = 'namkaran/lib/astro\.js[^\n]*", '', t, count=1)
t = re.sub(r'\nfunction panchang\(\) \{.*?\n\}\n', '\n', t, count=1, flags=re.S)
# 3) new widget after the greeting card
t = re.sub(r'<!--pskp-->.*?<!--/pskp-->', '', t, flags=re.S)
box = ('<!--pskp--><style>.hero{grid-template-columns:1fr!important}.pskp{padding:1rem 1rem .6rem}'
       '.pskp h3{font-family:"Tiro Devanagari Hindi",serif;font-weight:400;color:var(--gl);font-size:1.1rem;margin:0 0 .5rem;text-align:center}'
       '.pskp .skw{margin:0 auto}</style>'
       '<div class="glass pskp"><h3>📿 सङ्कल्प पञ्चाङ्ग · UK / India</h3>' + skp.block() + '</div><!--/pskp-->')
i = t.index('<div class="hero">')
j = t.index('<p class="india" id="india"></p>', i)
j = t.index('</div>', j) + len('</div>')
t = t[:j] + '\n    ' + box + t[j:]
open(p, 'w', encoding='utf-8').write(t)
print('portal panchang ok', 'pan' not in re.findall(r'class="glass (pan)"', t))
