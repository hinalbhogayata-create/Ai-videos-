"""Round 'medallion' look inside granths + smaller Guru ji card. Idempotent; run by au after mahima inject.
- number badges of the home tiles become maroon-gold medallions (same look as the Granthalaya folder icons)
- the 'Why this Puja? · Mahima' folder shows the granth's round picture
- Guru ji blessing picture: 150px everywhere (smaller than before, a little larger than the Acharya card)"""
import os, re, sys
G = sys.argv[1]
MED = ('{w}{{width:{s}px!important;height:{s}px!important;min-width:{s}px!important;flex:none!important;border-radius:50%!important;display:grid!important;place-items:center!important;'
       'background:radial-gradient(circle at 35% 30%,#c0482c,#7a1520 58%,#4a0a0e)!important;color:#ffe08a!important;font:400 {f}px/1 "Yatra One","Tiro Devanagari Sanskrit",serif!important;'
       'border:0!important;padding:0!important;margin:5px 4px!important;text-shadow:0 1px 2px rgba(0,0,0,.4);'
       'box-shadow:0 0 0 2px #7a1520,0 0 0 5px #e7bd52,0 0 0 6.5px #6e3c08,0 5px 12px rgba(92,15,18,.3)!important}}')
GURU = ('.gk .gkp{width:150px!important}.gvf img{width:150px!important}.ghero .gph{width:150px!important}.guru .frame{width:150px!important}'
        '.gk .gkn{font-size:clamp(19px,5vw,24px)!important}')
P = {  # page -> (icon, [(selector, size, font)], extra css)
 'granthalaya/sanskar-paddhati': ('sanskar', [('.tile .nb', 52, 22)], '.tile .tx b{font-size:1.12rem!important}'),
 'granthalaya/vivah-paddhati': ('vivah', [('.tile .n', 50, 21)], '.tile{grid-template-columns:66px 1fr!important;column-gap:12px!important}.tile .hi{font-size:1.1rem!important}'),
 'granthalaya/shrichakra-nityarchan': ('shrichakra', [('.tile .no', 52, 22)], '.tile .tt{font-size:1.12rem!important}'),
 'granthalaya/dakshin-puja-paddhati': ('dakshin', [], ''),
 'granthalaya/markandeya-pujan': ('markandeya', [], ''),
 'granthalaya/nitya-tarpan-vidhi': ('tarpan', [], ''),
 'granthalaya/tulsi-vivah-pujan': ('tulsi-vivah', [], ''),
 'granthalaya/shrimad-bhagavad-gita': (None, [], ''),
 'granthalaya/shrimad-bhagavat': (None, [], ''),
 'granthalaya/vastu': (None, [], ''),
 'granthalaya': (None, [], ''),
 'portal.html': (None, [], ''),
}
n = 0
for k, (ic, meds, extra) in P.items():
    f = os.path.join(G, k if k.endswith('.html') else k + '/index.html')
    if not os.path.exists(f):
        continue
    s = open(f, encoding='utf-8').read()
    css = ''.join(MED.format(w=w, s=sz, f=fs) for w, sz, fs in meds) + extra
    if ic:
        css += ('.mahima .mh-i{font-size:0!important;width:56px;height:56px;flex:none;border-radius:50%;'
                f'background:url(/granthalaya/icons/{ic}.webp) center/cover;box-shadow:0 4px 10px rgba(92,15,18,.28)}}'
                '.mahima .mh-s b{font-size:17px!important}')
    if 'guruji-cutout' in s:
        css += GURU
    s = re.sub(r'<style id="mdCss">.*?</style>', '', s, flags=re.S)
    if css:
        s = s.replace('</head>', f'<style id="mdCss">{css}</style></head>', 1)
        n += 1
    open(f, 'w', encoding='utf-8').write(s)
print('medal ->', n)
