"""lmlq.t (शतरुद्र … वायवीय, मूल + नेपाली) से श्लोक-सूची: "संहिता.अध्याय.श्लोक" → पाठ  → scratchpad/shiv/s.json
संहिता-कूट: 3 शतरुद्र, 4 कोटिरुद्र, 5 उमा, 6 कैलास, 7 वायवीय-पूर्व, 8 वायवीय-उत्तर"""
import re, json
D = '/tmp/claude-0/s/678153769850/scratchpad/shiv/'
L = open(D + 'lmlq.t', encoding='utf-8').read().split('\n')
NE = re.compile(r'(समाप्त|हुनुहुन्छ|भन्नुभयो|हुन्छ|गर्नु|गरे|गर्छ|थियो|थिए|छन्|हुने|भन्ने|तपाई|उहाँ|त्यस|यस्तो|पनि|लाई|बाट|हरू|गरी|भने|छ\s*।|छ\s*$| र | मा |को\s)')
DG = '०१२३४५६७८९'; num = lambda t: int(''.join(str(DG.index(c)) if c in DG else c for c in t if c in DG or c.isdigit()) or 0)
SAM = [('शतरुद्र', 3), ('कोटिरुद्र', 4), ('उमासंहिता', 5), ('मासंहिता', 5), ('कैलास', 6), ('पूर्वखण्ड', 7), ('उत्तरखण्ड', 8)]
sam, ch = 3, 1; buf = []; S = {}
for l in L:
    t = l.strip()
    if 'शिवमहापुराणे' in t and ('ऽध्याय' in t or 'ध्याय' in t):
        for k, v in SAM:
            if k in t: nsam = v; break
        else: nsam = sam
        if nsam != sam: sam, ch = nsam, 1
        ch += 1; buf = []; continue
    m = re.match(r'^अथ.*?\{\s*([०-९0-9]+)\s*अध्याय', t)
    if m: ch = num(m.group(1)); buf = []; continue
    if not t: continue
    if NE.search(t) or len(re.findall(r'[\u0900-\u097f]', t)) < 8: buf = []; continue
    if re.search(r'उवाच\s*$', t): buf = []; continue
    m = re.search(r'।।\s*([०-९0-9]+)\s*।।', t)
    buf.append(re.sub(r'।।\s*[०-९0-9]+\s*।।.*', '', t).strip())
    if m:
        v = num(m.group(1)); k = f'{sam}.{ch}.{v}'
        txt = ' / '.join(x for x in buf[-4:] if x)
        if k not in S or (' / ' not in S[k] and ' / ' in txt): S[k] = txt
        buf = []
json.dump(S, open(D + 's.json', 'w'), ensure_ascii=False, indent=0)
import collections; print(len(S), collections.Counter(k.split('.')[0] for k in S))
for k in ['4.1.2', '3.42.2', '7.1.1']: print(k, S.get(k))
