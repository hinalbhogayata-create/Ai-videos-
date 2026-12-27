"""s*.json → अनुच्छेद-सूची; items.py जैसा, पर स्थान-क्रम LIS (सबसे लम्बा बढ़ता क्रम) से — बीच में बड़ी छलाँग पर अटकता नहीं।
उपयोग: python3 items2.py s.json k out.json"""
import json, sys, re, statistics, os, bisect
d = json.load(open(sys.argv[1])); ML = d['ML']; k = sys.argv[2]
K = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/../manas_all.json'))
def clean(t):
    t = t.replace('\u200c', '').replace('\u200d', '')
    t = re.sub(r'[|¦_~`]+', ' ', t); t = re.sub(r'\b[A-Za-z]{1,3}\b', '', t)
    return re.sub(r'\s+', ' ', t).strip()
S = d['seq']; cand = []
for i, s in enumerate(S):
    if not s['m']: continue
    u = ML[int(statistics.median_low(s['m']))][0]
    inu = [j for j in s['m'] if ML[j][0] == u]
    cand.append((i, max(inu)))
# LIS (non-decreasing) on ML index
tails, ti, prev = [], [], [None] * len(cand)
for c, (i, j) in enumerate(cand):
    p = bisect.bisect_right(tails, j)
    if p == len(tails): tails.append(j); ti.append(c)
    else: tails[p] = j; ti[p] = c
    prev[c] = ti[p - 1] if p else None
keep = set(); c = ti[-1] if ti else None
while c is not None: keep.add(cand[c][0]); c = prev[c]
pos = {i: j for i, j in cand if i in keep}
out = []; at = None; last = max(pos) if pos else -1
for i, s in enumerate(S):
    if i > last + 2: break   # काण्ड के बाद का परिशिष्ट (छन्द/अलंकार आदि) नहीं
    if i in pos: at = list(ML[pos[i]])
    if at is None: continue
    out.append({'id': f'{k}-{i}', 'n': K[k][at[0]]['n'], 'at': at, 'lab': s['lab'], 'raw': clean(s['t'])})
# बिना नए आधार के एक ही पंक्ति पर बहुत-से अनुच्छेद = मूल पंक्तियाँ पढ़ी न जा सकीं; अनुमान से न रखें, पहले 3 ही रखें
runs, cur = [], []
for x in out:
    if cur and x['at'] != cur[-1]['at']: runs.append(cur); cur = []
    cur.append(x)
if cur: runs.append(cur)
dropped = sum(max(0, len(r) - 3) for r in runs if len(r) > 8)
out = [x for r in runs for x in (r[:3] if len(r) > 8 else r)]
print('dropped (unanchored run)', dropped)
json.dump(out, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0)
print('items', len(out), 'anchored', len(pos), 'of', len(cand), 'units', len({x['at'][0] for x in out}), '/', len(K[k]))
