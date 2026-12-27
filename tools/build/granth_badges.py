#!/usr/bin/env python3
"""ग्रंथालय सूची: शास्त्र-पुराण-कथा ग्रंथों के एक-जैसे दिखने वाले चित्र-लोगो हटाकर हर ग्रंथ का अलग नाम-चिह्न (रंगीन गोल बिल्ला)।
Usage: granth_badges.py <gh-pages worktree>  (idempotent)"""
import sys, re
G = sys.argv[1]; P = f'{G}/granthalaya/index.html'
s = open(P, encoding='utf-8').read()
B = {  # href: (पंक्ति-1, पंक्ति-2, रंग-1, रंग-2)
    'shrimad-bhagavad-gita/': ('श्रीमद्', 'गीता', '#1b6b3a', '#0b3d20'),
    'shrimad-bhagavat/': ('श्रीमद्', 'भागवत', '#1f4fa3', '#0d2a63'),
    'devi-bhagavat/': ('देवी', 'भागवत', '#b0122b', '#5e0616'),
    'shiv-puran/': ('शिव', 'पुराण', '#4a5a78', '#1e2a40'),
    'sundarkand-katha/': ('सुन्दर', 'काण्ड', '#d9661a', '#8a3008'),
    'ramcharitmanas/': ('राम', 'मानस', '#8a4fc2', '#47206e'),
}
n = 0
for h, (a, b, c1, c2) in B.items():
    badge = (f'<span class="i gb" style="--g1:{c1};--g2:{c2}"><span>{a}</span><b>{b}</b></span>')
    pat = re.compile(r'(<a class="bk" href="%s">)<span class="i[^"]*"[^>]*>.*?</span>(?=<span>)' % re.escape(h), re.S)
    s, k = pat.subn(lambda m: m.group(1) + badge, s, count=1); n += k
CSS = ('<style id="gbCss">.bk .i.gb{width:84px!important;height:84px!important;border-radius:50%;display:flex!important;flex-direction:column;align-items:center;justify-content:center;gap:0;'
       'background:radial-gradient(circle at 35% 28%,color-mix(in srgb,var(--g1) 75%,#fff),var(--g1) 45%,var(--g2))!important;'
       'box-shadow:0 0 0 3px #f1cf73,0 0 0 5px var(--g2),0 6px 14px rgba(0,0,0,.28)!important;color:#fff8e6!important;text-align:center;flex:none}'
       '.bk .i.gb span{font:600 13px/1.1 "Tiro Devanagari Hindi",serif;opacity:.92;letter-spacing:.02em}'
       '.bk .i.gb b{font:700 21px/1.15 "Tiro Devanagari Sanskrit","Tiro Devanagari Hindi",serif;color:#ffe08a;text-shadow:0 1px 2px rgba(0,0,0,.45)}</style>')
# श्रेणी-कार्ड पर ग्रंथ-संख्या सही
def fix(m):
    body = m.group(0); k = body.count('<a class="bk"')
    return re.sub(r'<small>गीता · भागवत[^<]*</small>', f'<small>गीता · भागवत · देवीभागवत · शिवपुराण · मानस · सुन्दरकाण्ड · {k} ग्रंथ</small>', body, count=1)
s = re.sub(r'<b>शास्त्र, पुराण एवं कथा</b>.*?</div></details>', fix, s, count=1, flags=re.S)
s = re.sub(r'<style id="gbCss">.*?</style>', '', s, flags=re.S)
s = s.replace('</head>', CSS + '</head>', 1)
open(P, 'w', encoding='utf-8').write(s)
print('granth badges', n)
