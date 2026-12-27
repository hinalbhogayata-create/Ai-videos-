"""विनायकी टीका → {काण्ड: {'ui,bi,li': [[लेबल, पाठ], ...]}} — मानस पेज के लिए"""
import json, os, sys, importlib
H = os.path.dirname(os.path.abspath(__file__)); S = H + '/../../sundarkand'
sys.path.insert(0, S); sys.path.insert(0, H)
from align import items
K = json.load(open(H + '/../manas_all.json'))
TY = {'c': 'चौपाई', 'h': 'छंद', 'd': 'दोहा/सोरठा'}
def put(V, k, key, lab, t):
    V.setdefault(k, {}).setdefault(key, []).append([lab, t])
def from_sk(V, k, kd):
    M = json.load(open(S + '/manas.json')); AL = json.load(open(S + '/vk_align.json'))[kd]
    UU = {u['n']: u for u in M['kk' if kd == 'kk' else 'u']}
    for n, bl in AL.items():
        n = int(n); ui = [i for i, u in enumerate(K[k]) if u['n'] == n and i > 0]
        if not ui or n not in UU: continue
        ui = ui[0]; it = items(UU[n])
        for a, z, txt, notes in bl:
            kind, idx = it[z][0], it[z][1]; c = -1; key = None
            for bi, (t, ls) in enumerate(K[k][ui]['b']):
                if t != TY[kind]: continue
                for li in range(len(ls)):
                    c += 1
                    if c == idx: key = f'{ui},{bi},{li}'
            if key is None:   # पंक्ति-विभाजन अलग हो तो इकाई की अन्तिम पंक्ति
                bi = len(K[k][ui]['b']) - 1; key = f'{ui},{bi},{len(K[k][ui]["b"][bi][1]) - 1}'
            if txt: put(V, k, key, '', txt)
            for x in notes:
                lab, _, body = x.partition(' — ')
                if body: put(V, k, key, lab, body)
                else: put(V, k, key, '', x)
def from_fix(V, k):
    """OCR का स्थान अनुमान-मात्र है; इसलिए टीका-अनुच्छेदों को मूल पंक्तियों से शब्द-साम्य द्वारा क्रमिक (monotonic) मिलान कर के रखते हैं"""
    p = f'{H}/fix{k}.py'
    if not os.path.exists(p): return
    from align import grams, sim
    F = importlib.import_module(f'fix{k}').F; A = json.load(open(f'{H}/at{k}.json'))
    LN = [(ui, bi, li, l) for ui, u in enumerate(K[k]) for bi, (t, ls) in enumerate(u['b']) if t != 'श्लोक' for li, l in enumerate(ls)]
    pos = {(ui, bi, li): j for j, (ui, bi, li, _) in enumerate(LN)}
    LG = [grams(x[3]) for x in LN]
    W = [LG[j] | (LG[j - 1] if j else set()) for j in range(len(LN))]
    P = [(i, t, A[i][1], pos.get(tuple(A[i][0]), 0)) for i, t in F.items() if t]
    PG = [grams(t) for _, t, _, _ in P]
    n, m = len(P), len(LN); NEG = -1e9
    best = [0.0] * m; back = []
    for q in range(n):
        lab, prior = P[q][2], P[q][3]
        sc = [(sim(PG[q], W[j]) if not lab else 0.0) - .0015 * abs(j - prior) for j in range(m)]
        run, arg, nb, bk = NEG, 0, [NEG] * m, [0] * m
        for j in range(m):
            if best[j] > run: run, arg = best[j], j
            nb[j] = run + sc[j]; bk[j] = arg
        back.append(bk); best = nb
    j = max(range(m), key=lambda x: best[x]); asg = [0] * n
    for q in range(n - 1, -1, -1):
        asg[q] = j; j = back[q][j]
    for q, (i, t, lab, _) in enumerate(P):
        ui, bi, li, _ = LN[asg[q]]; put(V, k, f'{ui},{bi},{li}', lab, t)
def build():
    V = {}
    from_sk(V, '4', 'kk'); from_sk(V, '5', 'sk')
    for k in '123467': from_fix(V, k)
    return V
if __name__ == '__main__':
    V = build(); print({k: (len(v), sum(len(x) for x in v.values())) for k, v in V.items()})
