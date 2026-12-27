"""श्रीभक्तमाल — श्रीसीतारामशरण भगवानप्रसाद (रूपकला) जी कृत "वार्त्तिक तिलक" (1904, सार्वजनिक) — हर
प्रियादास-कवित्त के बाद की गद्य कथा निकालना। OCR (archive.org dli.ministry.30431) की सामान्य भूलें सुधारी जाती हैं।
उपयोग: python3 -I vartik.py <r04.txt> <out.json>  → {kavitt_no: text}"""
import re, sys, json, bisect
D = str.maketrans('०१२३४५६७८९', '0123456789')
L = open(sys.argv[1], encoding='utf-8').read().split('\n')
dev = lambda l: len(re.findall(r'[\u0900-\u097F]', l))
KEND = re.compile(r'॥\s*([०-९]{2,3})\s*॥\s*\(')          # "॥ २८२॥ ( ६२८-२८२ ..."
TIL = re.compile(r'^\W{0,3}[धवबघ][^\s]{0,6}\s*\|?\s*ति[लछ]क')   # "वार्त्तिक तिलक" (OCR विकृत)
STOP = re.compile(r'टो?ी?का\s*[।|.]\s*क[वबि]ि?[तत्]+|मूल\s*[।|.]\s*छ|\(\s*[०-९]{3}\s*\)\s*टी')
def fix(t):
    R = [('ध्पा', 'आ'), ('ध्पौ', 'औ'), ('ध्पो', 'ओ'), ('ध्पै', 'ऐ'), ('ध्पे', 'ए'), ('ध्पि', 'इ'), ('ध्पी', 'ई'), ('ध्प', 'अ'),
         ('घ्पा', 'आ'), ('घ्प', 'अ'), ('श्पा', 'आ'), ('श्प', 'अ'), ('ध्या', 'आ'), ('झ्पौ', 'औ'), ('झ्प', 'अ'), ('शअ्र', 'श्र'),
         ('प्री ', 'श्री '), ('ज्री ', 'श्री '), ('ऋ्री', 'श्री'), ('श्रो', 'श्री'), (' जो ', ' जी '), ('हुड्डे', 'हुई'), ('हे।', 'है।'),
         ('सोहो', 'सोही'), (' ईर ', ' और '), ('अीर', 'और'), ('ध्यकस्मात', 'अकस्मात'), ('ध्यातरता', 'आतुरता'), ('जोही', 'जोही'), ('पूबेक', 'पूर्वक'), ('दशेन', 'दर्शन'), ('प्राथना', 'प्रार्थना'), ('कोतेन', 'कीर्तन')]
    for a, b in R: t = t.replace(a, b)
    t = re.sub(r'[#*$%^&@~`<>«»_=+{}\[\]]', '', t)
    t = re.sub(r'(?<=[\u0900-\u097F])-\s+(?=[\u0900-\u097F])', '', t)  # पंक्ति-अन्त का योजक
    t = re.sub(r'\s+', ' ', t)
    t = re.sub(r'\s+([।॥,;!?])', r'\1', t)
    return t.strip(' ।|')
def good(l):
    s = re.sub(r'\s', '', l)
    if not s or dev(l) < .7 * len(s): return False
    if re.search(r'भक्ति\s*सुधा|भक्तमा[लत]्?[ठल]?\s*सटीक|सुधायिन्दु|स्वाद\s*!', l): return False
    return len(s) > 3
REF = re.compile(r'\(\s*([०-९]{3,4})\s*[-—–~]+\s*([०-९]{1,3})')
NUM = re.compile(r'॥\s*([०-९]{1,3})\s*॥')
T = [i for i, l in enumerate(L) if re.search(r'ति[लछ]क', l) and len(l.strip()) < 26]
cand = []  # (kind, n, i, text)
for z, j in enumerate(T):
    kind = n = None
    for x in L[max(0, j - 6):j][::-1]:
        m = REF.search(x)
        if m:
            a1 = int(m.group(1).translate(D)); n = int(m.group(2).translate(D))
            kind = 'c' if 200 <= a1 <= 220 or 2140 <= a1 <= 2149 else 'k'; break
    if n is None:
        for x in L[max(0, j - 6):j][::-1]:
            m = NUM.search(x)
            if m: n = int(m.group(1).translate(D)); break
    if n is None: continue
    end = T[z + 1] if z + 1 < len(T) else len(L)
    buf = []
    for k in range(j + 1, end):
        x = L[k]
        if STOP.search(x) or REF.search(x): break
        if good(x): buf.append(x.strip())
    # अगले पद्य की आरम्भिक पंक्तियाँ (जो STOP से पहले आ गईं) — अन्तिम 'टीका'/'मूल' शीर्षक के बाद का भाग हटाना
    txt = fix(' '.join(buf))
    if len(txt) > 40: cand.append((kind or '?', n, j, txt))
def lis(xs):
    tails, ti, prev = [], [], [None] * len(xs)
    for c, x in enumerate(xs):
        p = bisect.bisect_left(tails, x[1])
        if p == len(tails): tails.append(x[1]); ti.append(c)
        else: tails[p] = x[1]; ti[p] = c
        prev[c] = ti[p - 1] if p else None
    keep = []; c = ti[-1] if ti else None
    while c is not None: keep.append(xs[c]); c = prev[c]
    return keep[::-1]
KK = lis([x for x in cand if x[0] in 'k?' and x[1] <= 634]); CC = lis([x for x in cand if x[0] == 'c'])
out = {'k': {x[1]: x[3] for x in KK}, 'c': {x[1]: x[3] for x in CC}}
print('tilak', len(T), 'cand', len(cand), 'kavitt', len(out['k']), 'mool', len(out['c']), 'chars', sum(len(v) for d in out.values() for v in d.values()))
json.dump(out, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
