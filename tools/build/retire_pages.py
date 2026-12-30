#!/usr/bin/env python3
"""ग्रंथालय से हटाए गए पेज: सूची से कार्ड हटाना, पुराना पता नए पेज पर भेजना (पुराने लिंक/बुकमार्क चलते रहें)।
श्रीचक्र नित्यार्चन — चरण अनुक्रमणिका = श्रीचक्र नित्यार्चन विधि का ही सार; आचार्य जी के निर्देश पर केवल विधि रखी।
Usage: retire_pages.py <gh-pages worktree>  (idempotent)"""
import sys, re, os
G = sys.argv[1]
RET = {'shrichakra-anukramanika': ('shrichakra-nityarchan', 'श्रीचक्र नित्यार्चन विधि')}
gi = f'{G}/granthalaya/index.html'; g = open(gi, encoding='utf-8').read()
for old, (new, name) in RET.items():
    g = re.sub(r'<a class="bk" href="%s/">.*?</a>' % old, '', g, flags=re.S)
    d = f'{G}/granthalaya/{old}'; os.makedirs(d, exist_ok=True)
    for f in os.listdir(d):
        if f != 'index.html': os.remove(f'{d}/{f}')
    open(f'{d}/index.html', 'w', encoding='utf-8').write(
        f'<!DOCTYPE html><html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>{name}</title><meta http-equiv="refresh" content="0;url=../{new}/"><link rel="canonical" href="../{new}/">'
        f'<script>location.replace("../{new}/")</script></head><body><p><a href="../{new}/">{name}</a></p></body></html>')
open(gi, 'w', encoding='utf-8').write(g)
print('retired', list(RET))
