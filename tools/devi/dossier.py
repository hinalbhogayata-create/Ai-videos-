"""कार्य-पत्रक: चुने हुए श्लोकों के लिए S (संस्कृत OCR), N (वेङ्कटेश्वर OCR में निकटतम मिलान), E (विज्ञानानन्द अंग्रेज़ी) एक साथ।
उपयोग: python3 dossier.py 1.9:60-84 3.3:1-10 ... > out.txt"""
import re, sys, json, collections
from look import en_index, S, B
N = open(B + 'n.txt', encoding='utf-8').read()
keep = [(i, c) for i, c in enumerate(N) if '\u0900' <= c <= '\u097f' and c not in '।॥०१२३४५६७८९']
NS = ''.join(c for _, c in keep)
G = collections.defaultdict(list)
for i in range(len(NS) - 4): G[NS[i:i+5]].append(i)
def nmatch(v):
    t = ''.join(c for c in v if '\u0900' <= c <= '\u097f' and c not in '।॥०१२३४५६७८९')
    if len(t) < 10: return ''
    vote = collections.Counter()
    for j in range(0, len(t) - 4, 2):
        L = G.get(t[j:j+5], [])
        if len(L) > 40: continue
        for p in L: vote[(p - j) // 25] += 1
    if not vote: return ''
    (blk, c), = vote.most_common(1)
    if c < 3: return ''
    st = blk * 25
    a = keep[max(0, st - 5)][0]; e = keep[min(len(keep) - 1, st + len(t) + 15)][0]
    return re.sub(r'\s+', ' ', N[a:e])
NN = '--n' in sys.argv; EC = int(next((a[4:] for a in sys.argv if a.startswith("--ec")), 2600))
L, idx = en_index()
for arg in [a for a in sys.argv[1:] if not a.startswith('--')]:
    ch, r = arg.split(':'); a, b = map(int, r.split('-'))
    print(f'=== {ch} {a}-{b}')
    for v in range(a, b + 1):
        k = f'{ch}.{v}'
        if k in S:
            print(f'S{v}: {S[k][:190]}'); m = nmatch(S[k]) if NN else ''
            if m: print(f'N{v}: {m[:170]}')
    if ch in idx:
        s, e = idx[ch]; txt = '\n'.join(L[s:e])
        ms = list(re.finditer(r'(?m)^(\d+)(?:\s*-\s*(\d+))?\s*\.', txt)); out = []
        for j, m in enumerate(ms):
            x, y = int(m.group(1)), int(m.group(2) or m.group(1))
            if y >= a and x <= b: out.append(txt[m.start():ms[j+1].start() if j + 1 < len(ms) else len(txt)])
        print('E:', re.sub(r'\s+', ' ', ''.join(out))[:EC])
