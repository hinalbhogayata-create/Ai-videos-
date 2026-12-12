#!/usr/bin/env python3
"""Pandit portal: replace the old Edinburgh 'आज का पंचांग' box with the UK / India sankalp-panchang widget.
Usage: portal.py <gh-pages worktree>   (idempotent)"""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skp, shutil
shutil.copyfile(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'acharya-portal.webp'), os.path.join(sys.argv[1], 'images', 'acharya-portal.webp'))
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
j = re.search(r'<p class="india" id="india"( hidden)?></p>', t[i:]).end() + i
j = t.index('</div>', j) + len('</div>')
t = t[:j] + '\n    ' + box + t[j:]

# 4) घड़ी हटाकर आचार्य का चित्र, नाम व उपाधि
t = re.sub(r'<!--pach-->.*?<!--/pach-->', '', t, flags=re.S)
t = t.replace('<div class="clock" id="clock">--:--<small>UK</small></div>', '<div class="clock" id="clock" hidden></div>')
t = t.replace('<p class="india" id="india"></p>', '<p class="india" id="india" hidden></p>')
t = t.replace('<p class="g2">आचार्य जी 🙏</p>', '<p class="g2" hidden>आचार्य जी 🙏</p>')
ACH = ('<!--pach--><style>.pach{display:flex;align-items:center;gap:16px;margin:.5rem 0 .6rem}'
       '.pach img{width:132px;height:132px;object-fit:contain;flex:none;filter:drop-shadow(0 6px 16px rgba(0,0,0,.45))}'
       '.pach .an{font-family:"Yatra One",serif;font-size:1.45rem;line-height:1.25}.pach .ad{font:600 .95rem/1.4 Poppins,sans-serif;color:var(--gl);margin-top:.15rem}'
       '.pach .as{font-family:"Tiro Devanagari Hindi",serif;font-size:.98rem;color:#f1dfc8;margin-top:.15rem}'
       '@media(max-width:420px){.pach img{width:112px;height:112px}.pach .an{font-size:1.25rem}}</style>'
       '<div class="pach"><img src="/images/acharya-portal.webp" alt="आचार्य श्री हिनलभाई भोगायता">'
       '<div><div class="an">आचार्य श्री हिनलभाई भोगायता</div><div class="ad">M.A., B.Ed.</div>'
       '<div class="as">संस्कृत · धर्मशास्त्र · संस्कृत साहित्य · इतिहास</div></div></div><!--/pach-->')
k = t.index('<div class="clock" id="clock" hidden></div>')
t = t[:k] + ACH + t[k:]
open(p, 'w', encoding='utf-8').write(t)
print('portal panchang ok', 'pan' not in re.findall(r'class="glass (pan)"', t))
