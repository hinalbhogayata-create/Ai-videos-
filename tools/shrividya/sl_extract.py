"""सौन्दर्यलहरी (लक्ष्मीधर-व्याख्या, मैसूर 1959, sa.wikisource) से मूल श्लोक + व्याख्या।
शुद्धता: (१) शिखरिणी छन्द (यमनसभलग, 17×4) (२) श्लोक का प्रत्येक शब्द-खण्ड उसी श्लोक की लक्ष्मीधर-व्याख्या में भी मिले।
उपयोग: python3 -I sl_extract.py <src.txt> <out.json>"""
import re, sys, json, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'subhashit')); from meter import syl
S = open(sys.argv[1], encoding='utf-8').read()
S = S[S.index('शिवः शक्त्या युक्तो'):]
S = re.sub(r'\nप्\. *[०-९]+\) *\n', '\n', S)
dn = lambda n: str(n).translate(str.maketrans('0123456789', '०१२३४५६७८९'))
PAT = 'LGGGGGLLLLLGGLLLG'
out = []; pos = 0
for n in range(1, 104):
    rx = re.compile(r'।।\s*' + dn(n) + r'\s*।।')
    m1 = rx.search(S, pos)
    if not m1: out.append({'n': n, 'miss': 1}); continue
    m2 = rx.search(S, m1.end())
    nxt = re.compile(r'।।\s*' + dn(n + 1) + r'\s*।।').search(S, m1.end())
    cend = m2.end() if m2 and (not nxt or m2.start() < nxt.start()) else (nxt.start() if nxt else len(S))
    raw = S[pos:m1.start()]
    raw = re.sub(r'\[[^\]]*\]', '', raw)
    toks = re.findall(r'\S+', raw); acc = []
    for w in reversed(toks):
        acc.insert(0, w)
        if len(syl(' '.join(acc))) >= 68: break
    v = ' '.join(acc).replace('।', ' ').strip()
    s = syl(v)
    met = len(s) == 68 and all(s[i * 17:i * 17 + 16] == PAT[:16] for i in range(4))
    com = S[m1.end():cend]
    N = lambda x: re.sub(r'[^\u0915-\u0939\u093e-\u094c\u0902\u0903]', '', x)
    cn = N(com)
    words = [N(w) for w in v.split()]
    # शब्द को 4-अक्षर खण्डों में — हर खण्ड व्याख्या में
    miss = [w for w in words if len(w) >= 4 and not any(w[i:i + 4] in cn for i in range(0, len(w) - 3)) ]
    miss2 = [w for w in words if len(w) >= 5 and not all(w[i:i + 5] in cn for i in range(0, len(w) - 4))]
    out.append({'n': n, 'v': v, 'met': met, 'miss': len(miss2), 'mw': miss2[:4], 'com': re.sub(r'\s+', ' ', com).strip()})
    pos = cend
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0)
ok = [o for o in out if o.get('met') and o.get('miss') == 0]
print('found', sum(1 for o in out if 'v' in o), 'meter', sum(1 for o in out if o.get('met')), 'meter+words', len(ok))
print('not-met', [o['n'] for o in out if 'v' in o and not o['met']][:60])
