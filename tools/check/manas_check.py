"""मानस (manas_all.json, जो मानस व सुन्दरकाण्ड पेज बनाता है) की हर अर्धाली/चरण को स्वतन्त्र प्रति (divine-books ramcharitmanas) में खोजना।
उपयोग: manas_check.py <manas_all.json> <divine-books ramcharitmanas/Data>  → बिना मेल वाले चरण"""
import sys, json, re, glob, difflib
K = json.load(open(sys.argv[1])); R = sys.argv[2]
def norm(t):
    t = re.sub(r'[0-9०-९()]', '', t)
    t = t.replace('ँ', 'ं').replace('ऩ', 'न').replace('ड़', 'ड').replace('ढ़', 'ढ').replace('य़', 'य')
    t = re.sub(r'ं(?=\s|$)', 'ं', t)
    return ''.join(c for c in t if '\u0900' <= c <= '\u097f' and c not in '।॥|ऽ')
ref = ''
for f in glob.glob(R + '/*.json'):
    for v in json.load(open(f)): ref += '#' + norm(v['content'])
n = bad = 0; rep = []
for kand, chs in K.items():
    for ch in chs:
        for typ, lines in ch['b']:
            if typ in ('श्लोक',): continue
            for ln in lines:
                for half in re.split(r'[।|]+', ln):
                    x = norm(half)
                    if len(x) < 10: continue
                    n += 1
                    if x in ref: continue
                    # निकटतम अंश
                    segs = []
                    for key, off in ((x[:7], 0), (x[-7:], len(x) - 7), (x[len(x)//2:len(x)//2 + 7], len(x)//2)):
                        j = ref.find(key)
                        while j >= 0 and len(segs) < 60:
                            segs.append(ref[max(0, j - off):j - off + len(x)]); j = ref.find(key, j + 1)
                    seg = max(segs, key=lambda g: difflib.SequenceMatcher(None, x, g).ratio()) if segs else ''
                    r = difflib.SequenceMatcher(None, x, seg).ratio() if seg else 0
                    bad += 1; rep.append((round(r, 2), kand, ch['n'], half.strip(), seg))
rep.sort()
for r in rep[:int(sys.argv[3]) if len(sys.argv) > 3 else 40]: print(r)
print('charan', n, 'not-exact', bad, '≥.9', sum(1 for r in rep if r[0] >= .9))
