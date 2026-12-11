#!/usr/bin/env python3
"""Insert the sankalp-panchang widget (skp.py) into the puja-paddhati granths.
Usage: inject.py <gh-pages worktree>"""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skp
G = sys.argv[1] + '/granthalaya/'
def after(t, anchor, start=0):
    i = t.index(anchor, start); return i + len(anchor)
def put(f, points):
    p = G + f + '/index.html'; t = open(p, encoding='utf-8').read()
    t = re.sub(r'<!--skp-->.*?<!--/skp-->', '', t, flags=re.S)
    pos = sorted(points(t), reverse=True)
    for n, i in enumerate(pos):
        first = (n == len(pos) - 1)
        t = t[:i] + '\n' + skp.block(css=first, js=first) + '\n' + t[i:]
    # JS must come after every widget: move it to the last one if more than one
    if len(pos) > 1:
        js = skp.JS; t = t.replace(js, '', 1)
        k = t.rindex('<!--/skp-->'); t = t[:k] + js + t[k:]
    open(p, 'w', encoding='utf-8').write(t); print(f, len(pos))
put('dakshin-puja-paddhati', lambda t: [t.index('</p>', t.index('<h2>पंचांग और संकल्प</h2>')) + 4])
put('shrichakra-nityarchan', lambda t: [after(t, 'उस दिन का पञ्चाङ्ग बोलें।</p></div>', t.index('id="saparya-10"'))])
def viv(t):
    r = []
    for h in ['<b>मधुपर्क संकल्प</b>', '<b>कन्यादान संकल्प (Kanyadaan Sankalp)</b>']:
        r.append(t.index('</p>', t.index(h)) + 4)
    return r
put('vivah-paddhati', viv)
