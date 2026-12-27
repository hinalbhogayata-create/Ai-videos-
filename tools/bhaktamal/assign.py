"""blocks.json → क्रमांकित मूल (1..214) एवं कवित्त (1..634), LIS-आधार + बीच के रिक्त स्थानों में क्रम से भराई।
उपयोग: python3 -I assign.py <blocks.json> <out.json> <NC> <NK>"""
import json, sys, bisect
B = json.load(open(sys.argv[1], encoding='utf-8')); NC, NK = int(sys.argv[3]), int(sys.argv[4])
def lis(xs):
    tails, ti, prev = [], [], [None] * len(xs)
    for c, x in enumerate(xs):
        p = bisect.bisect_left(tails, x['n'])
        if p == len(tails): tails.append(x['n']); ti.append(c)
        else: tails[p] = x['n']; ti[p] = c
        prev[c] = ti[p - 1] if p else None
    keep = set(); c = ti[-1] if ti else None
    while c is not None: keep.add(c); c = prev[c]
    return keep
def assign(xs, N):
    a = lis(xs); out = {}
    anc = [(-1, 0)] + [(c, xs[c]['n']) for c in sorted(a)] + [(len(xs), N + 1)]
    for (c1, n1), (c2, n2) in zip(anc, anc[1:]):
        if c1 >= 0: out[n1] = xs[c1]; xs[c1]['sure'] = 1
        mid = list(range(c1 + 1, c2)); slots = n2 - n1 - 1
        if mid and slots > 0 and len(mid) <= slots:
            # बीच के ब्लॉक: यदि संख्या ठीक बराबर हो तो क्रम से; कम हों तो OCR-अंक के निकटतम स्थान पर
            if len(mid) == slots:
                for k, c in enumerate(mid): out[n1 + 1 + k] = xs[c]
            else:
                used = set()
                for c in mid:
                    want = min(max(xs[c]['n'], n1 + 1), n2 - 1)
                    cand = [s for s in range(n1 + 1, n2) if s not in used and s >= max(used, default=n1)]
                    if cand: s = min(cand, key=lambda s: abs(s - want)); out[s] = xs[c]; used.add(s)
    return out
import re
ST = next(b['i'] for b in B if re.search(r'भक्त भक्ति भगवन्त', b['lines'][0]))
C = assign([b for b in B if b['kind'] == 'c' and b['i'] >= ST], NC); K = assign([b for b in B if b['kind'] == 'k'], NK)
ci = sorted((x['i'], n) for n, x in C.items())
res = {'c': {n: {'title': x['title'], 'lines': x['lines'], 'i': x['i'], 'sure': x.get('sure', 0)} for n, x in sorted(C.items())},
       'k': {n: {'lines': x['lines'], 'i': x['i'], 'sure': x.get('sure', 0), 'c': max([m for i, m in ci if i < x['i']], default=0)} for n, x in sorted(K.items())}}
json.dump(res, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('mool', len(C), '/', NC, 'sure', sum(1 for x in C.values() if x.get('sure')), '| kavitt', len(K), '/', NK, 'sure', sum(1 for x in K.values() if x.get('sure')))
print('missing mool', [n for n in range(1, NC + 1) if n not in C][:60])
