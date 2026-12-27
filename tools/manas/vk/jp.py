"""पं. ज्वालाप्रसाद मिश्र की संजीवनी टीका (खेमराज, मुम्बई १९००/१९०४; सार्वजनिक) — दो अलग स्कैनों की OCR से हर चौपाई-पंक्ति का अर्थ।
दोनों OCR का शब्द-स्तर मिलान: जहाँ दोनों में एक शब्द — वही; जहाँ भिन्न — जो शब्द पूरी टीका में अधिक बार आता है (शुद्ध रूप)।
उपयोग: python3 jp.py <ocr1.txt> <ocr2.txt> <out.json>   → {kand: {'ui,bi,li': text}}"""
import json, re, sys, os, difflib
from collections import defaultdict, Counter
H = os.path.dirname(os.path.abspath(__file__))
K = json.load(open(H + '/../manas_all.json'))
def nz(s): return re.sub(r'[^\u0915-\u0939\u0905-\u0914]', '', s)
ML = []
for k in '1234567':
    for ui, u in enumerate(K[k]):
        for bi, (t, ls) in enumerate(u['b']):
            if t == 'श्लोक': continue
            for li, l in enumerate(ls):
                for h in [x for x in re.split(r'[।॥|]+', l) if nz(x)]:
                    ML.append((k, ui, bi, li, nz(re.sub(r'\d', '', h))))
G = defaultdict(set)
for j, m in enumerate(ML):
    for q in range(len(m[4]) - 2): G[m[4][q:q+3]].add(j)
def match1(s, near, W, th):
    cnt = defaultdict(int)
    for q in {s[i:i+3] for i in range(len(s) - 2)}:
        for j in G.get(q, ()):
            if near - W[0] <= j <= near + W[1]: cnt[j] += 1
    best = None
    for j, c in sorted(cnt.items(), key=lambda x: -x[1])[:6]:
        m = ML[j][4]
        r = difflib.SequenceMatcher(None, s[:len(m) + 6], m, autojunk=False).ratio()
        sc = r - .0015 * abs(j - near - 3)
        if r > th and (best is None or sc > best[2]): best = (r, j, sc)
    return best
JUNK = re.compile(r'[|¦!~`_^°•»«\\{}\[\]<>@$&*#%]|[A-Za-z]+|[0-9]+(?![॥।])')
HW = re.compile(r'(?:^|\s)(?:है|हैं|हुए|हुआ|करके|करते|होता|उनको|इसका|उसका)(?=[\s।,॥]|$)')
def lis(P):   # (line, j, r) — j क्रमिक रहे ऐसा सबसे भारी उपक्रम
    import bisect
    P = sorted(P); best = []; idx = []; prev = [-1] * len(P); tails = []; tj = []
    for i, (ln, j, r) in enumerate(P):
        k = bisect.bisect_left(tj, j)
        if k == len(tj): tj.append(j); tails.append(i)
        else: tj[k] = j; tails[k] = i
        prev[i] = tails[k - 1] if k else -1
    out = []; i = tails[-1] if tails else -1
    while i >= 0: out.append(P[i]); i = prev[i]
    return out[::-1]
def run(txt):
    L = [l for l in open(txt).read().split('\n') if l.strip()]
    P = []
    for n, l in enumerate(L):
        if HW.search(l): continue
        for part in re.split(r'[#%॥ॐ*]', l):
            s = nz(re.sub(r'\d', '', part))
            if not 9 <= len(s) <= 40: continue
            b = match1(s, 0, (0, 10**6), .72)
            if b: P.append((n, b[1], b[0]))
    A = lis(P); anc = {}
    for n, j, r in A: anc.setdefault(n, []).append(j)
    # लंगरों के बीच की पंक्तियाँ — पास के क्षेत्र में ढीला मिलान
    an = sorted(anc); M = dict(anc)
    for x, y in zip(an, an[1:]):
        lo, hi = anc[x][-1], anc[y][0]
        if hi - lo > 40: continue
        for n in range(x + 1, y):
            l = L[n]
            if HW.search(l): continue
            for part in re.split(r'[#%॥ॐ*]', l):
                s = nz(re.sub(r'\d', '', part))
                if len(s) < 7: continue
                b = match1(s, lo, (0, hi - lo + 1), .6)
                if b and lo <= b[1] <= hi: M.setdefault(n, []).append(b[1]); lo = b[1]
    groups = []; cur = None; mode = None
    for n, l in enumerate(L):
        if n in M and len(nz(l)) < 90:
            if mode != 'm': cur = {'m': [], 'a': []}; groups.append(cur)
            cur['m'] += M[n]; mode = 'm'; continue
        if cur is not None: mode = 'a'; cur['a'].append(l)
    print(txt, 'anchors', len(A), 'mool lines', len(M), 'groups', len(groups), file=sys.stderr)
    R = {}
    for g in groups:
        keys = []
        for j in g['m']:
            key = ML[j][:4]
            if key not in keys: keys.append(key)
        a = ' '.join(g['a']); a = re.sub(r'-\s+', '', a); a = JUNK.sub(' ', a)
        a = re.sub(r'\s+', ' ', a).strip()
        if len(nz(a)) < 8 or not keys: continue
        seg = [x.strip() for x in re.split(r'(?<=॥)\s*(?=\S)', re.sub(r'॥\s*[०-९]{1,3}\s*॥', '॥', a)) if nz(x)]
        if len(seg) == len(keys): pairs = zip(keys, seg)
        else: pairs = [(keys[-1], ' '.join(seg))]
        for key, s in pairs:
            R.setdefault(key, []).append(s)
    return R
A = run(sys.argv[1]); B = run(sys.argv[2])
FQ = Counter(w for D in (A, B) for v in D.values() for s in v for w in s.split())
def vote(a, b):
    x, y = a.split(), b.split(); o = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, x, y).get_opcodes():
        if op == 'equal': o += x[i1:i2]
        elif op == 'replace' and i2 - i1 == j2 - j1:
            o += [p if FQ[p] >= FQ[q] else q for p, q in zip(x[i1:i2], y[j1:j2])]
        else:
            P, Q = x[i1:i2], y[j1:j2]
            sp = sum(FQ[w] for w in P) / (len(P) or 1); sq = sum(FQ[w] for w in Q) / (len(Q) or 1)
            o += P if (sp >= sq and P) or not Q else Q
    return ' '.join(o)
OUT = {}; both = 0
for key in set(A) | set(B):
    a = ' '.join(A.get(key, [])); b = ' '.join(B.get(key, []))
    if a and b and difflib.SequenceMatcher(None, a.split(), b.split()).ratio() > .5: t = vote(a, b); both += 1
    else: t = a or b
    OUT.setdefault(key[0], {})[f'{key[1]},{key[2]},{key[3]}'] = t
json.dump(OUT, open(sys.argv[3], 'w'), ensure_ascii=False)
tot = {k: sum(1 for u in K[k] for t, ls in u['b'] if t != 'श्लोक' for _ in ls) for k in '1234567'}
print({k: (len(OUT.get(k, {})), tot[k]) for k in '1234567'}, 'voted', both)
