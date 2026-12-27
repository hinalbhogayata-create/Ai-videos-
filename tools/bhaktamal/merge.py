"""vasd (asg.json) + मूल भक्तमाल (mool.json) → bm.json: 214 मूल पद (शीर्षक, पंक्तियाँ, स्रोत) + कवित्त।
vasd में न मिले पद mool.json से (क्रम-संरेखण द्वारा)। उपयोग: python3 -I merge.py asg.json mool.json out.json"""
import json, sys, re, difflib
A = json.load(open(sys.argv[1], encoding='utf-8')); M = json.load(open(sys.argv[2], encoding='utf-8'))
C = {int(k): v for k, v in A['c'].items()}; K = {int(k): v for k, v in A['k'].items()}
sk = lambda ls: re.sub(r'[^\u0900-\u097F]', '', ' '.join(ls))
def sim(a, b): return difflib.SequenceMatcher(None, sk(a)[:120], sk(b)[:120]).ratio()
# वैधता: vasd पद जिसकी पंक्तियाँ गद्य लगें (कम दण्ड) → अस्वीकार
for n in list(C):
    ls = C[n]['lines']
    if len(ls) >= 3 and sum(1 for x in ls if re.search(r'[।॥]\s*$', x)) < len(ls) - 1: del C[n]
# mool.json इकाइयों का vasd से संरेखण (एकदिष्ट DP)
st = next((i for i, m in enumerate(M) if re.search(r'भक्त भक्ति भगवन्त', ' '.join(m['lines']))), 0)
mu = [m for m in M[st:] if 'टीका' not in m['title']]; vn = sorted(C)
for m in mu:
    m['lines'] = [x for x in m['lines'] if len(re.findall(r'[\u0900-\u097F]', x)) > .75 * len(re.sub(r'\s', '', x)) and len(x) > 8]
    if m['title'] and len(re.findall(r'[\u0900-\u097F]', m['title'])) < .85 * len(re.sub(r'\W', '', m['title'])): m['title'] = ''
S = [[sim(m['lines'], C[n]['lines']) for n in vn] for m in mu]
import functools
best = {}
dp = [[0.0] * (len(vn) + 1) for _ in range(len(mu) + 1)]
for i in range(1, len(mu) + 1):
    for j in range(1, len(vn) + 1):
        dp[i][j] = max(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1] + (S[i - 1][j - 1] if S[i - 1][j - 1] > .45 else -1))
i, j = len(mu), len(vn); pair = []
while i and j:
    if dp[i][j] == dp[i - 1][j]: i -= 1
    elif dp[i][j] == dp[i][j - 1]: j -= 1
    else: pair.append((i - 1, vn[j - 1])); i -= 1; j -= 1
pair = pair[::-1]; m2v = dict(pair)
print('aligned', len(pair), 'of', len(mu), len(vn))
# रिक्त vasd संख्याएँ: दो संरेखित बिन्दुओं के बीच की mool इकाइयाँ क्रम से
out = {}
for n in C: out[n] = {'title': C[n]['title'], 'lines': C[n]['lines'], 'src': 'v'}
anc = [(-1, 0)] + pair + [(len(mu), 215)]
for (i1, n1), (i2, n2) in zip(anc, anc[1:]):
    gaps = [n for n in range(n1 + 1, n2) if n not in out]; mids = list(range(i1 + 1, i2))
    for n, i in zip(gaps, mids if len(mids) >= len(gaps) else mids):
        out[n] = {'title': mu[i]['title'], 'lines': mu[i]['lines'], 'src': 'm'}
# शीर्षक: vasd में न हो तो संरेखित mool से
for i, n in pair:
    if not out[n]['title'] and mu[i]['title']: out[n]['title'] = mu[i]['title']
res = {'c': {n: out[n] for n in sorted(out)}, 'k': {n: K[n] for n in sorted(K)}}
json.dump(res, open(sys.argv[3], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('mool total', len(out), 'from mool.txt', sum(1 for x in out.values() if x['src'] == 'm'), 'missing', [n for n in range(1, 215) if n not in out])
print('untitled', sum(1 for x in out.values() if not x['title']))
