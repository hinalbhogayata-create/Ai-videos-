"""श्रीमद्भागवत भाषाटीका (खेमराज श्रीकृष्णदास, बम्बई, सं. १९८१ / ई. १९२४; सार्वजनिक) — कथा-पेज के हर श्लोक का हिन्दी अर्थ।
दो अलग स्कैनों की OCR: श्लोक का संस्कृत पाठ खोजकर उसके बाद का हिन्दी अर्थ (॥ श्लोक-संख्या ॥ तक); दोनों प्रतियों का शब्द-स्तर मिलान।
उपयोग: bk_arth.py <bhagavat index.html> <ocr1.txt> <ocr2.txt> <out.json>  → {'x.y.z': अर्थ}"""
import json, re, sys, difflib
from collections import defaultdict, Counter
html, o1, o2, out = sys.argv[1:5]
s = open(html, encoding='utf-8').read()
D = '०१२३४५६७८९'
SH = {}
for m in re.finditer(r'\{"k":"(?:sh|ad)","t":"((?:[^"\\]|\\.)*)","r":"श्रीमद्भागवत ([०-९.]+)"', s):
    k = ''.join(str(D.index(c)) if c in D else c for c in m.group(2))
    if k.count('.') == 2: SH[k] = json.loads('"' + m.group(1) + '"')
def nz(x): return re.sub(r'[^\u0915-\u0939\u0905-\u0914]', '', x)
DEVD = str.maketrans('0123456789', D)
def grab(txt):
    T = open(txt).read().translate(DEVD); T = re.sub(r'CC-0[^\n]*', ' ', T)
    Z = nz(T); pos = []  # nz-index → T-index
    for i, c in enumerate(T):
        if re.match(r'[\u0915-\u0939\u0905-\u0914]', c): pos.append(i)
    G = defaultdict(list)
    for i in range(0, len(Z) - 6, 1): pass
    R = {}
    idx = defaultdict(list)
    for i in range(len(Z) - 4): idx[Z[i:i+5]].append(i)
    for k, t in SH.items():
        q = nz(t.split('\n')[0] if len(nz(t)) > 40 else t)
        cnt = Counter()
        for i in range(0, len(q) - 4, 2):
            for j in idx.get(q[i:i+5], ()):
                cnt[(j - i) // 200] += 1
        if not cnt: continue
        b, c = cnt.most_common(1)[0]
        if c < 5: continue
        st = pos[min(b * 200 + 100, len(pos) - 1)]
        z = int(k.split('.')[2])
        # खिड़की की केवल हिन्दी पंक्तियाँ (संस्कृत स्तम्भ की पंक्तियाँ हटाकर)
        w0 = T.rfind('\n', 0, max(0, st - 6000)); w1 = T.find('\n', st + 9000)
        HL = [l for l in T[w0:w1].split('\n') if len(re.findall(r'(?:^|\s)(?:है|हैं|को|से|में|का|की|के|और|हो|ने|करे|किया|कहा)(?=[\s।,॥]|$)', l)) >= 1]
        hs = ' '.join(HL); hs = re.sub(r'-\s+', '', hs)
        mk = [(int(''.join(str(D.index(c)) for c in m.group(1))), m.start(), m.end()) for m in re.finditer(r'॥\s*([०-९]{1,3})\s*॥', hs)]
        cand = [i for i, x in enumerate(mk) if x[0] == z and i > 0 and mk[i - 1][0] in (z - 1, z - 2)]
        if not cand: cand = [i for i, x in enumerate(mk) if x[0] == z and i > 0]
        if not cand: continue
        mid = len(hs) * (st - w0) / max(1, (w1 - w0))
        i = min(cand, key=lambda i: abs(mk[i][1] - mid))
        seg = hs[mk[i - 1][2]:mk[i][1]]
        seg = re.sub(r'[|¦!~`_^°•»«\\{}\[\]<>@$&*#%"“”]|[A-Za-z]+|CC-0[^\n]*', ' ', seg)
        seg = re.sub(r'\s+', ' ', seg).strip(' ।॥०-९.,')
        if len(nz(seg)) > 20: R[k] = seg
    return R
A = grab(o1); B = grab(o2)
FQ = Counter(w for Dd in (A, B) for v in Dd.values() for w in v.split())
def vote(a, b):
    x, y = a.split(), b.split(); o = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
        if op == 'equal': o += x[i1:i2]
        elif op == 'replace' and i2 - i1 == j2 - j1: o += [p if FQ[p] >= FQ[q] else q for p, q in zip(x[i1:i2], y[j1:j2])]
        else:
            P, Q = x[i1:i2], y[j1:j2]
            sp = sum(FQ[w] for w in P) / (len(P) or 1); sq = sum(FQ[w] for w in Q) / (len(Q) or 1)
            o += P if (sp >= sq and P) or not Q else Q
    return ' '.join(o)
O = {}; vb = 0
for k in SH:
    a, b = A.get(k, ''), B.get(k, '')
    if a and b and difflib.SequenceMatcher(None, a, b, autojunk=False).ratio() > .6: O[k] = vote(a, b); vb += 1
    elif a or b: O[k] = a or b
json.dump(O, open(out, 'w'), ensure_ascii=False, indent=0)
print('shlokas', len(SH), 'A', len(A), 'B', len(B), 'out', len(O), 'voted', vb)
