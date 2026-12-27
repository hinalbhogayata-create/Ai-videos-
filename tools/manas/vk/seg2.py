"""विनायकी टीका OCR → (मूल पंक्ति-क्रमांक, अर्थ) क्रम. उपयोग: python3 seg2.py <ocr.txt> <काण्ड> <out.json>"""
import json, re, sys, os, difflib
from collections import defaultdict
H = os.path.dirname(os.path.abspath(__file__))
K = json.load(open(H + '/../manas_all.json'))
def nz(s): return re.sub(r'[^\u0915-\u0939\u0905-\u0914]', '', re.sub(r'^\W*(चौ|दो|सो|छं)[०o0]\W*', '', s))
txt, k, out = sys.argv[1], sys.argv[2], sys.argv[3]
# मानस की पंक्तियाँ: (इकाई, ब्लॉक, पंक्ति, अर्ध)  — हर चौपाई-पंक्ति के दोनों चरण अलग
ML = []
for ui, u in enumerate(K[k]):
    for bi, (t, ls) in enumerate(u['b']):
        if t == 'श्लोक': continue
        for li, l in enumerate(ls):
            for h in [x for x in re.split(r'[।॥|]+', l) if nz(x)]:
                ML.append((ui, bi, li, nz(re.sub(r'\d', '', h))))
G = defaultdict(set)
for j, m in enumerate(ML):
    for q in range(len(m[3]) - 2): G[m[3][q:q+3]].add(j)
TH = float(os.environ.get("SEG_TH", ".62"))
def match(l, near, W=(1500, 300), th=None):
    th = th or TH
    s = nz(re.sub(r'\d', '', l))
    if len(s) < 7: return None
    cnt = defaultdict(int)
    for q in {s[i:i+3] for i in range(len(s) - 2)}:
        for j in G.get(q, ()):
            if near - W[0] <= j <= near + W[1]: cnt[j] += 1
    best = None
    for j, c in sorted(cnt.items(), key=lambda x: -x[1])[:6]:
        m = ML[j][3]
        r = difflib.SequenceMatcher(None, s[:len(m)+6], m, autojunk=False).ratio()
        sc = r - .0015 * abs(j - near - 3)
        if r > th and (best is None or sc > best[2]): best = (r, j, sc)
    return best and best[:2]
isarth = re.compile(r'^\s*[\.\|\-~\'"_¦]*\s*([अआशझभञ]्?र?्?[थध][ेंंो]?|अर्थ\S?|अर्य|श्रर्थ|सूचना|सचना|सूवना|भावार्थ|भाव|सारांश|दूसरा\s*अर्थ|तीसरा\s*अर्थ|विशेष|सरलार्थ)\s*[-~—:=–_¬]+')
foot = re.compile(r'^\s*([\d१-९#*$&%@†‡§]+|\(\s*[१-९\d]\s*\))\s*\.?\s*[“"\'‘]')
hdr = re.compile(r'रामायण\s*[।|1]?\s*$|विनायकी|विनायको|^\s*[\d१-९०]{1,4}\s*$|बालकाण्ड|बालकांड|अयोध्याकाण्ड|अयोध्याकांड|अरण्यकाण्ड|किष्किन्धाकाण्ड|सुन्दरकाण्ड|सुंदरकाण्ड|लंकाकाण्ड|लङ्काकाण्ड|लंकाकांड|उत्तरकाण्ड|उत्तरकांड')
L = open(txt).read().split('\n')
seq = []; cur = None; mode = None; near = 0; pend = []
for l in L:
    if not l.strip(): continue
    if len(re.findall(r'[\u0900-\u097F]', l)) < .6 * len(re.sub(r'\s', '', l)): continue   # कचरा पंक्ति (लैटिन/अंक-प्रधान)
    if hdr.search(l) and len(nz(l)) < 30: continue
    m = isarth.match(l)
    if m:
        lab = m.group(1); lab = '' if re.match(r'^[अआशझभञ]्?र?्?[थधय]', lab) else lab
        cur = {'m': list(pend), 'lab': lab, 't': [l[m.end():].strip()]}; seq.append(cur); pend = []; mode = 'a'; continue
    if foot.match(l): mode = 'f'; continue
    b = match(l, near) or match(l, near, (0, 10**6), .85)
    if b:
        near = b[1]
        if mode == 'a': pend = []
        mode = 'm'; pend.append(b[1]); continue
    if mode == 'a': cur['t'].append(l.strip())
json.dump({'ML': [x[:3] for x in ML], 'seq': [{'m': s['m'], 'lab': s['lab'], 't': ' '.join(s['t'])} for s in seq]}, open(out, 'w'), ensure_ascii=False)
print(len(seq), 'arth;', sum(1 for s in seq if s['m']), 'with mool; ML', len(ML), 'last unit', ML[max(j for s in seq for j in s['m'])][0] if seq else 0)
