"""सुभाषितरत्नभाण्डागार — tesseract (पन्ने-वार) OCR → विषयवार श्लोक (प्रकरण सहित)।
पन्ने का शीर्ष (पृष्ठांक/विषय) और नीचे की पादटिप्पणियाँ हटाई जाती हैं। उपयोग: python3 -I tparse.py <ocr_dir> <out.json>"""
import re, sys, json, os, glob
D = str.maketrans('०१२३४५६७८९', '0123456789')
dev = lambda l: len(re.findall(r'[\u0900-\u097F]', l))
PR = {1: 'मङ्गलाचरणप्रकरणम्', 2: 'सामान्यप्रकरणम्', 3: 'राजप्रकरणम्', 4: 'चित्रप्रकरणम्', 5: 'अन्योक्तिप्रकरणम्', 6: 'नवरसप्रकरणम्', 7: 'संकीर्णप्रकरणम्'}
NUM = re.compile(r'(?:॥|\|\|)\s*[.,]?\s*([०-९]{1,3})\s*[.,]?\s*(?:॥|\|\|)')
lines = []  # (page, line)
PG = {}  # page -> observed prakarana
for f in sorted(glob.glob(os.path.join(sys.argv[1], 'p*.txt'))):
    pg = int(re.search(r'p(\d+)', os.path.basename(f)).group(1))
    L = [x for x in open(f, encoding='utf-8').read().split('\n') if x.strip()]
    if not L: continue
    hd = 0
    for i, x in enumerate(L[:3]):
        m = re.search(r'([१-९])\s*\.?\s*प्रकरण', x)
        if m: PG[pg] = int(m.group(1).translate(D)) % 9 or 1
        if re.search(r'प्रकरणम|भाण्डागार|भाण्डागा|^\W*[०-९]{1,3}\W*$', x) or (i == 0 and len(x) < 70 and not NUM.search(x)): hd = i + 1
    body = L[hd:]
    last = max([i for i, x in enumerate(body) if NUM.search(x)], default=-1)
    cut = len(body)
    for i in range(max(0, last), len(body)):
        if re.match(r'^\W{0,3}१\s+\S', body[i]) or re.search(r'©|\^\|', body[i]): cut = i; break
    for x in body[:cut]:
        s = re.sub(r'\s', '', x)
        if not s or re.fullmatch(r'[-~_=—.]+', s) or dev(x) < .5 * len(s): continue
        lines.append((pg, x.strip()))
# प्रकरण: पन्नों पर क्रम से — केवल बढ़ता; दो लगातार साक्ष्य पर ही बढ़ाएँ
obs = sorted(PG.items()); prof = {}; curp = 1; pend = None
for pg, v in obs:
    if v == curp + 1:
        if pend == v: curp = v
        pend = v
    else: pend = None
    prof[pg] = curp
def prk(pg):
    ks = [k for k in prof if k <= pg]; return prof[max(ks)] if ks else 1
lines = [(pg, x) for pg, x in lines]
T = []; cur = None; buf = []; head = None
for pg, x in lines:
    pr = pg
    if len(x) < 34 and not re.search(r'[।|॥]', x) and not re.search(r'[०-९]', x):
        h = re.sub(r'[^\u0900-\u097F\s]', '', x).strip()
        ok = len(re.findall(r'[\u0915-\u0939\u0905-\u0914]', h)) >= 3 and not re.search(r'(.)\1|््|ण्डाग|भाण्डा|माण्डा|प्रकरण|[्ािीुूेैोौ]{2}|^[ािीुूेैोौंँ्]', h) and len(h.split()) <= 5
        if ok: head = h
        continue
    pos = 0
    for m in NUM.finditer(x):
        n = int(m.group(1).translate(D)); buf.append(x[pos:m.start()]); pos = m.end()
        v = re.sub(r'\s+', ' ', ' '.join(buf)).strip(' -|'); v = re.sub(r'(?<=[\u0900-\u097F])-\s+(?=[\u0900-\u097F])', '', v); buf = []
        last = cur['v'][-1]['n'] if cur and cur['v'] else 0
        newt = cur is None or (n <= 3 and last > n) or (head and (n == 1 or n != last + 1)) or False
        if newt:
            cur = {'t': head or (cur['t'] if cur else '?'), 'pr': pr, 'v': []}; T.append(cur)
        elif head and n == last + 1:
            # विषय के भीतर उप-शीर्षक (संख्या चलती रहती है) — नया उप-विषय
            cur = {'t': head, 'pr': pr, 'v': [], 'cont': 1}; T.append(cur)
        head = None
        if len(v) > 15: cur['v'].append({'n': n, 't': v})
    buf.append(x[pos:])
T = [t for t in T if t['v']]
json.dump(T, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('topics', len(T), 'verses', sum(len(t['v']) for t in T))
from collections import Counter; print(Counter(t['pr'] for t in T))
