"""विनायकी टीका — items*.json (seg2 → items) से fix{k}.py और at{k}.json बनाना, OCR-शोधन सहित।
शोधन केवल यांत्रिक है: दुर्लभ शब्द, जिसका एक-अक्षर-भिन्न (समरूप अक्षर / मात्रा) रूप पूरे स्कैन-पाठ में
कहीं अधिक बार आता है, उसी प्रचलित रूप से बदला जाता है। टीकाकार के शब्द व वर्तनी नहीं बदले जाते।
उपयोग: python3 auto.py <items.json> <काण्ड> <शब्दकोश-पाठ-फ़ाइलें...>"""
import json, re, sys, os
from collections import Counter
H = os.path.dirname(os.path.abspath(__file__))
src, k, corp = sys.argv[1], sys.argv[2], sys.argv[3:]
W = re.compile(r'[\u0900-\u0963\u0971-\u097F]+')
C = Counter()
for f in corp: C.update(W.findall(open(f, encoding='utf-8').read()))
GR = ['घध', 'मभ', 'पष', 'बव', 'थय', 'ठढ', 'दह', 'जञ', 'नत', 'डइ', 'ोौ']   # आकृति-समान अक्षर; ह्रस्व-दीर्घ नहीं
SUB = {}
for g in GR:
    for a in g:
        SUB.setdefault(a, set()).update(x for x in g if x != a)
MAT = 'ािीुूृेैोौंँ्'
def variants(w):
    for i, ch in enumerate(w):
        for b in SUB.get(ch, ()): yield w[:i] + b + w[i + 1:]
        nx = w[i + 1] if i + 1 < len(w) else ''
        if (ch == '़' or (ch == '्' and (i == 0 or nx == '' or nx in MAT)) or (ch == 'ं' and i < len(w) - 1)):
            yield w[:i] + w[i + 1:]   # भटका नुक़्ता / बेमेल हलन्त / बीच का भटका अनुस्वार
FIX = {}
def fix(w):
    if w in FIX: return FIX[w]
    r = w; f = C[w]
    if len(w) >= 3 and f <= 2:
        best = max(variants(w), key=lambda v: C[v], default=None)
        if best and C[best] >= max(20, 15 * (f or 1)): r = best
        elif len(w) >= 5:   # फालतू चिह्न (स्वर-चिह्न ॑ ॒, भटका हलन्त/अनुस्वार)
            dl = max((w[:i] + w[i + 1:] for i in range(len(w) - 1) if w[i] in '्॒॑ंँः'), key=lambda v: C[v], default='')
            if w[-1] in '॒॑': dl = w[:-1] if C[w[:-1]] > C[dl] else dl
            if C[dl] >= 40: r = dl
    FIX[w] = r; return r
def clean(t):
    t = t.replace('््', '्').replace('\u200c', '').replace('\u200d', '')
    t = W.sub(lambda m: fix(m.group(0)), t)
    t = re.sub(r'\s+([।,;!?)])', r' \1', t)
    t = t.replace('ओऔर', 'और').replace(' . ', ' ')
    t = re.sub(r'(\s+\S*[A-Za-z0-9]\S*)+(\s+\S{1,6})?\s*["”’]?\s*$', '', t)   # अन्त का लैटिन/अंक कचरा
    t = re.sub(r'([।!?)])\s+[^\s।]{1,2}$', r'\1', t)          # पंक्ति-अन्त का कचरा
    t = re.sub(r'\s*[-—–:]+\s*$', '', t)
    return re.sub(r'\s+', ' ', t).strip().lstrip('.,;:-—|। ')
D = json.load(open(src, encoding='utf-8'))
LAB = {'श्रर्थ': ''}
F, A = {}, {}
for x in D:
    t = clean(x['raw'])
    if len(W.sub('x', t)) < 8 and len(t) < 25: continue
    F[x['id']] = t; A[x['id']] = [x['at'], LAB.get(x['lab'], x['lab'])]
NAME = {'1': 'बालकाण्ड', '2': 'अयोध्याकाण्ड', '6': 'लंकाकाण्ड', '7': 'उत्तरकाण्ड'}[k]
with open(f'{H}/fix{k}.py', 'w', encoding='utf-8') as o:
    o.write(f'# {NAME} — श्री विनायकी टीका (पं. विनायक राव), स्कैन के OCR से स्वचालित रूप से लिया पाठ (auto.py)।\n'
            '# केवल OCR की यांत्रिक अशुद्धियाँ सुधारी हैं; टीकाकार के शब्द यथावत्। क्षेपक व पाद-टिप्पणियाँ छोड़ी हैं।\nF = {\n')
    for i, t in F.items(): o.write(f'{i!r}: {t!r},\n')
    o.write('}\n')
json.dump(A, open(f'{H}/at{k}.json', 'w', encoding='utf-8'), ensure_ascii=False)
ch = sum(1 for w, r in FIX.items() if w != r)
print(k, 'paras', len(F), 'words fixed', ch, 'sample', [(w, r) for w, r in FIX.items() if w != r][:25])
