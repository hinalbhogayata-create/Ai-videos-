#!/usr/bin/env python3
"""ग्रंथालय → "शास्त्र, पुराण एवं कथा" के भीतर देवता-अनुसार उप-फ़ोल्डर (आचार्य जी का निर्देश)।
श्रीकृष्ण · श्रीराम · शिव · देवी · अन्य (श्रीगणेश फ़ोल्डर हटाया — गणेशपुराण रद्द)। देवी फ़ोल्डर में नित्य-कर्म वाले श्रीचक्र ग्रंथों की प्रति (class="bk dup") भी।
granth_badges.py के बाद चलाएँ।  Usage: deity_folders.py <gh-pages worktree>  (idempotent)"""
import sys, re
G = sys.argv[1]; P = f'{G}/granthalaya/index.html'
s = open(P, encoding='utf-8').read()
DEV = [  # key, नाम, उप-शीर्षक, चिह्न, रंग-1, रंग-2, hrefs
    ('dev-krishna', 'भगवान श्रीकृष्ण / श्रीविष्णु', 'गीता · भागवत · विष्णुपुराण', 'कृष्ण', '#1f4fa3', '#0d2a63', ['shrimad-bhagavad-gita/', 'shrimad-bhagavat/', 'vishnu-puran/', 'gita-pravachan-note/']),
    ('dev-ram', 'भगवान श्रीराम', 'रामचरितमानस · सुन्दरकाण्ड', 'राम', '#d9661a', '#8a3008', ['ramcharitmanas/', 'sundarkand-katha/']),
    ('dev-shiv', 'भगवान शिव', 'शिवपुराण', 'शिव', '#4a5a78', '#1e2a40', ['shiv-puran/']),
    ('dev-devi', 'आद्यशक्ति देवी', 'देवीभागवत · मार्कण्डेयपुराण · श्रीविद्या · श्रीचक्र', 'देवी', '#b0122b', '#5e0616', ['devi-bhagavat/', 'markandeya-puran/', 'shrividya-rahasya/', '@shrichakra-nityarchan/', '@tripurasundari-pujakalpa/']),
    ('dev-anya', 'अन्य देवता एवं सामान्य ग्रंथ', 'भक्तमाल · सुभाषित · पूजा पद्धति', 'देव', '#1f6b5c', '#0b3a30', []),
]
m = re.search(r'(<details class="fold" data-k="shastra".*?</summary>)(.*?)(</details>)(?=<details class="fold" data-k="nitya")', s, re.S)
assert m, 'shastra fold नहीं मिला'
inner = m.group(2)
cards = {}
for c in re.finditer(r'<a class="bk" href="([^"]+)">.*?</a>', inner, re.S):
    cards.setdefault(c.group(1), c.group(0))
nit = re.search(r'<details class="fold" data-k="nitya".*?</details>', s, re.S).group(0)
used = set(); subs = ''
CSS = ('<style id="devCss">.fold .grid.dvs{display:block;padding:12px}.fold .fold.sub{margin:0 0 12px;border-radius:18px;border-width:1.5px;box-shadow:0 3px 10px rgba(92,15,18,.07)}'
       '.fold .fold.sub>summary{min-height:72px;padding:10px 14px;gap:14px}.fold .fold.sub .dv{width:58px;height:58px;flex:none;border-radius:50%;display:grid;place-items:center;'
       'background:radial-gradient(circle at 35% 28%,color-mix(in srgb,var(--oc) 70%,#fff),var(--oc) 50%,var(--o2));box-shadow:0 0 0 3px #f1cf73,0 0 0 5px var(--o2);'
       'color:#ffe08a;font:700 17px/1 "Tiro Devanagari Sanskrit","Tiro Devanagari Hindi",serif;text-shadow:0 1px 2px rgba(0,0,0,.45)}'
       '.fold .fold.sub .ft b{font-size:clamp(1.15rem,4.6vw,1.4rem)}.fold .fold.sub .ft small{font-size:clamp(.9rem,3.4vw,1rem)}.fold .fold.sub>.grid{padding:10px}'
       '.fold .fold.sub .soon{margin:0;padding:6px 10px 12px;color:#6e5a4c}</style>')
total = set()
for key, name, sub, sym, c1, c2, hl in DEV:
    body = ''
    if key == 'dev-anya':
        hl = [h for h in cards if h not in used]
    for h in hl:
        if h.startswith('@'):
            h = h[1:]; c = re.search(r'<a class="bk" href="%s">.*?</a>' % re.escape(h), nit, re.S)
            if c: body += c.group(0).replace('<a class="bk" href="', '<a class="bk dup" href="', 1); total.add(h)
        elif h in cards:
            body += cards[h]; used.add(h); total.add(h)
    n = body.count('<a class="bk')
    cnt = f' · {n} ग्रंथ' if n else ''
    inside = f'<div class="grid">{body}</div>' if n else '<p class="soon">ग्रंथ शीघ्र जोड़ा जा रहा है।</p>'
    subs += (f'<details class="fold sub" data-k="{key}" style="--oc:{c1};--o2:{c2}"><summary><span class="dv" aria-hidden="true">{sym}</span>'
             f'<span class="ft"><b>{name}</b><small>{sub}{cnt}</small></span><span class="fc" aria-hidden="true">›</span></summary>{inside}</details>')
head = re.sub(r'<small>[^<]*</small>', f'<small>श्रीकृष्ण · श्रीराम · शिव · देवी · {len(total)} ग्रंथ</small>', m.group(1), count=1)
s = s[:m.start()] + head + f'<div class="grid dvs">{subs}</div>' + m.group(3) + s[m.end():]
s = re.sub(r'<style id="devCss">.*?</style>', '', s, flags=re.S).replace('</head>', CSS + '</head>', 1)
# वापस आने पर सभी फ़ोल्डर अपने-आप बंद (आचार्य जी का निर्देश): पुरानी "खुला याद रखो" हटाई + bfcache में भी बंद
s = s.replace('if(S[f.dataset.k])f.open=true;', '')
s = re.sub(r'<script id="foldReset">.*?</script>', '', s, flags=re.S)
s = s.replace('</body>', '<script id="foldReset">(function(){function c(){try{localStorage.removeItem("gfold")}catch(e){}document.querySelectorAll(".fold[open]").forEach(function(f){f.open=false})}c();addEventListener("pageshow",c)})();</script></body>', 1)
open(P, 'w', encoding='utf-8').write(s)
print('deity folders', {k: n for k, *_ in DEV for n in [0]}, 'ग्रंथ', len(total))
