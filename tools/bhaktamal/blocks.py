"""भक्तमाल OCR से पद्य-ब्लॉक (संख्या पर निर्भर नहीं): लगातार दण्ड-अन्त पंक्तियाँ जो ॥N॥ पर समाप्त हों।
उपयोग: python3 -I blocks.py <ocr.txt> <out.json>"""
import re, sys, json, difflib
D = str.maketrans('०१२३४५६७८९', '0123456789')
NOISE = re.compile(r'Collection|Public Domain|Digiti|eGangotri|सटीक|टिप्पणी|टिप्षणी|दिप्पणी|तोषिणी|^\W*[०-९0-9]+\W*$')
def tj(l):
    l = l.replace('\u200c', '').replace('\u200d', '').rstrip()
    while True:
        m = re.search(r'\s+(\S{1,2})$', l)
        if m and not re.search(r'[।॥|]', m.group(1)) and len(l) > 10: l = l[:m.start()].rstrip()
        else: return l
def dev(l): return len(re.findall(r'[\u0900-\u097F]', l))
def isnoise(l):
    s = re.sub(r'\s', '', l)
    return not s or bool(NOISE.search(l)) or dev(l) < .55 * len(s)
ENDN = re.compile(r'[॥।|]{1,2}\s*([०-९]{1,3})\s*[॥।|]{1,2}\s*$')
def vend(l): return re.search(r'[।॥|]\s*$', l) is not None and not ENDN.search(l)
def clean(l):
    l = re.sub(r'^[\s.\-_|;:\'"`,()\[\]]+', '', l); l = l.replace('।।', '॥').replace('||', '॥')
    l = re.sub(r'\s*\|\s*$', ' ।', l)
    return re.sub(r'\s+', ' ', l).strip()
L = [tj(x) for x in open(sys.argv[1], encoding='utf-8').read().split('\n')]
idx = [i for i, l in enumerate(L) if not isnoise(l)]
B = []
for p, i in enumerate(idx):
    l = L[i]; m = ENDN.search(l)
    if not m or len(l) < 20: continue
    blk = [clean(ENDN.sub('', l))]; q = p - 1; title = ''
    while q >= 0 and len(blk) < 9:
        x = L[idx[q]]
        if not vend(x) or len(x) < 18 or len(x) > 130:
            c = clean(x)
            if len(c) < 40 and not re.search(r'[।॥]', c): title = c
            break
        blk.insert(0, clean(x)); q -= 1
    if len(blk) < 2: continue
    # प्रत्येक पंक्ति में गद्य-संकेत (कोष्ठक-संदर्भ/अर्थ-) अधिक हों तो छोड़ें
    if sum(1 for x in blk if re.search(r'अर्थ[-—]|भावार्थ|\(भा[०o]|अर्थात', x)) : continue
    key = re.sub(r'\W', '', blk[-1])[:20]
    for s in range(len(blk) - 2):
        if difflib.SequenceMatcher(None, re.sub(r'\W', '', blk[s])[:20], key).ratio() > .7: blk = blk[s:]; title = ''; break
    rf = len(blk) >= 4 and difflib.SequenceMatcher(None, re.sub(r'\W', '', blk[0])[:20], key).ratio() > .7
    kd = 'c' if (rf or len(blk) >= 6 or sum(len(x) for x in blk) / len(blk) < 52 or blk[0].startswith('दोहा')) else 'k'
    if kd == 'k' and len(blk) > 4: blk = blk[-4:]
    if title and (dev(title) < .8 * len(re.sub(r'\W', '', title)) or len(re.sub(r'\W', '', title)) < 4): title = ''
    B.append({'i': i, 'n': int(m.group(1).translate(D)), 'kind': kd, 'title': title, 'lines': blk})
json.dump(B, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('blocks', len(B), 'c', sum(1 for b in B if b['kind'] == 'c'), 'k', sum(1 for b in B if b['kind'] == 'k'))
from collections import Counter; print(Counter(len(b['lines']) for b in B))
