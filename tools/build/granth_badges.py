#!/usr/bin/env python3
"""ग्रंथालय सूची: शास्त्र-पुराण-कथा ग्रंथों के एक-जैसे दिखने वाले चित्र-लोगो हटाकर हर ग्रंथ का अलग नाम-चिह्न (रंगीन गोल बिल्ला)।
Usage: granth_badges.py <gh-pages worktree>  (idempotent)"""
import sys, re
G = sys.argv[1]; P = f'{G}/granthalaya/index.html'
s = open(P, encoding='utf-8').read()
B = {  # href: (पंक्ति-1, पंक्ति-2, रंग-1, रंग-2)
    'shrimad-bhagavad-gita/': ('श्रीमद्', 'गीता', '#1b6b3a', '#0b3d20'),
    'shrimad-bhagavat/': ('श्रीमद्', 'भागवत', '#1f4fa3', '#0d2a63'),
    'vishnu-puran/': ('विष्णु', 'पुराण', '#1f4fa3', '#0d2a63'),
    'devi-bhagavat/': ('देवी', 'भागवत', '#b0122b', '#5e0616'),
    'markandeya-puran/': ('मार्कण्डेय', 'पुराण', '#8a1c14', '#4a0a08'),
    'shiv-puran/': ('शिव', 'पुराण', '#4a5a78', '#1e2a40'),
    'bhaktamal/': ('श्री', 'भक्तमाल', '#b8560f', '#5a2406'),
    'subhashit-ratna-bhandagar/': ('सुभाषित', 'रत्नभाण्डागार', '#1f6b5c', '#0b3a30'),
    'shrividya-rahasya/': ('श्रीविद्या', 'रहस्यम्', '#7a1f3d', '#3d0a1c'),
    'puja-paddhati/': ('पूजा', 'पद्धति', '#8a4b0f', '#4a2606'),
    'sundarkand-katha/': ('सुन्दर', 'काण्ड', '#d9661a', '#8a3008'),
    'ramcharitmanas/': ('श्री', 'रामचरित<br>मानस', '#8a4fc2', '#47206e'),
    'shrichakra-nityarchan/': ('श्रीचक्र', 'नित्यार्चन', '#a3123a', '#5a0820'),
    'tripurasundari-pujakalpa/': ('त्रिपुरसुन्दरी', 'पूजाकल्प', '#6e1d1d', '#3a0a0a'),
    'aaj-ka-panchang/': ('सङ्कल्प', 'पञ्चाङ्ग', '#b5651d', '#6b3409'),
    'vivah-paddhati/': ('वैदिक', 'विवाह', '#c2185b', '#6d0b33'),
    'saptapadi/': ('सात फेरे', 'सप्तपदी', '#d84315', '#7a2108'),
    'sanskar-paddhati/': ('संस्कार', 'पद्धति', '#00796b', '#003d36'),
    'tulsi-vivah-pujan/': ('तुलसी', 'विवाह', '#2e7d32', '#124216'),
    'nitya-tarpan-vidhi/': ('नित्य', 'तर्पण', '#1565c0', '#0a3266'),
    'dakshin-puja-paddhati/': ('दक्षिण', 'पूजा', '#6a1b9a', '#360b50'),
    'markandeya-pujan/': ('मार्कण्डेय', 'पूजन', '#ad5d00', '#5c3000'),
    'kharmas-video-script/': ('खरमास', 'स्क्रिप्ट', '#455a64', '#1c2a31'),
    'tulsi-vivah-video-script/': ('तुलसी विवाह', 'स्क्रिप्ट', '#388e3c', '#164a1a'),
    'school-visit-guide/': ('School', 'Guide', '#0277bd', '#013a5e'),
    'flyers/': ('फ़्लायर', 'संग्रह', '#ef6c00', '#7f3600'),
    'gujarati-font-demo/': ('ગુજરાતી', 'Font', '#5d4037', '#2c1d18'),
}
n = 0
for h, (a, b, c1, c2) in B.items():
    L = max(len(x) for x in b.split('<br>')); fs = 21 if L <= 5 else 17 if L <= 7 else 15 if L <= 9 else 13
    badge = (f'<span class="i gb" style="--g1:{c1};--g2:{c2}"><span>{a}</span><b style="font-size:{fs}px">{b}</b></span>')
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
def fixn(m):
    body = m.group(0); k = body.count('<a class="bk"')
    return re.sub(r'<small>श्रीचक्र अर्चन[^<]*</small>', f'<small>श्रीचक्र अर्चन · पूजाकल्प · संकल्प · {k} ग्रंथ</small>', body, count=1)
s = re.sub(r'<b>नित्य कर्म एवं उपासना</b>.*?</div></details>', fixn, s, count=1, flags=re.S)
s = re.sub(r'<style id="gbCss">.*?</style>', '', s, flags=re.S)
s = s.replace('</head>', CSS + '</head>', 1)
open(P, 'w', encoding='utf-8').write(s)
print('granth badges', n)
