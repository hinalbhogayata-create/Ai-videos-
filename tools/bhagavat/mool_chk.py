"""भागवत पेज के हर मूल श्लोक को गीताप्रेस-आधारित OCR प्रतियों में खोजकर अक्षर-मिलान (व्यंजन-ढाँचे पर)।
उपयोग: python3 mool_chk.py <ocr1.txt> [ocr2.txt …]  → कम मिलान वाले श्लोक"""
import sys, re, difflib
sys.path.insert(0, '.')
from refs import refs
def sk(t): return re.sub(r'[^\u0915-\u0939\u093e-\u094c\u0902\u0903]', '', re.sub(r'[ङञणनम]्(?=[क-ह])', 'ं', t))
SRC = [sk(open(f, encoding='utf-8', errors='ignore').read()) for f in sys.argv[1:]]
R = refs(); res = []
for k, v in sorted(R.items()):
    x = sk(re.sub(r'\S+\s+उवाच', '', v['t']))
    if len(x) < 12: continue
    best = 0
    for S in SRC:
        for key in {x[:6], x[len(x)//2:len(x)//2 + 6], x[-6:]}:
            j = S.find(key); c = 0
            while j >= 0 and c < 40:
                for off in (0, len(x)//2, len(x) - 6):
                    g = S[max(0, j - off):j - off + len(x)]
                    r = difflib.SequenceMatcher(None, x, g, autojunk=False).ratio()
                    if r > best: best = r
                j = S.find(key, j + 1); c += 1
        if best > .97: break
    res.append((round(best, 3), '.'.join(map(str, k)), v['t'][:80].replace('\n', ' / ')))
res.sort()
for r in res[:60]: print(r)
print('shlok', len(res), '≥.95', sum(1 for r in res if r[0] >= .95), '≥.85', sum(1 for r in res if r[0] >= .85))
