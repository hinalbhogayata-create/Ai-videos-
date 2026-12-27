"""श्रीभक्तमाल (नाभादास मूल + प्रियादास भक्तिरसबोधिनी कवित्त) — OCR पाठ से केवल पद्य निकालना।
आधुनिक संस्करण की गद्य-टिप्पणी/भावार्थ (कॉपीराइट) पूरी तरह छोड़ी जाती है; केवल प्राचीन पद्य लिया जाता है।
उपयोग: python3 -I verse.py <ocr.txt> <out.json>  → {'c': [{n,title,lines}], 'k': [{n,c,lines}]}"""
import re, sys, json
D = str.maketrans('०१२३४५६७८९', '0123456789')
def tj(l):
    l = l.rstrip()
    while True:
        m = re.search(r'\s+(\S{1,2})$', l)
        if m and not re.search(r'[।॥|]', m.group(1)) and len(l) > 10: l = l[:m.start()].rstrip()
        else: return l
L = [tj(x) for x in open(sys.argv[1], encoding='utf-8').read().split('\n')]
NOISE = re.compile(r'Collection|Public Domain|Digiti|eGangotri|सटीक|टिप्पणी|टिप्षणी|दिप्पणी|^\W*[०-९0-9]+\W*$')
ENDN = re.compile(r'॥\s*([०-९]{1,3})\s*॥')
def dev(l): return len(re.findall(r'[\u0900-\u097F]', l))
def isnoise(l):
    s = re.sub(r'\s', '', l)
    return not s or NOISE.search(l) or dev(l) < .55 * len(s)
def vend(l): return re.search(r'[।॥|]\s*[|।]?\s*$', l.strip()) is not None
def clean(l):
    l = l.replace('\u200c', '').replace('\u200d', '')
    l = re.sub(r'^[\s.\-_|;:\'"`,]+', '', l); l = re.sub(r'[\s|]+$', '', l)
    l = l.replace('।।', '॥').replace('||', '॥')
    return re.sub(r'\s+', ' ', l).strip()
A = []
for i, l in enumerate(L):
    m = ENDN.search(l)
    if not m: continue
    n = int(m.group(1).translate(D))
    # पद्य के बाद 1–3 पंक्तियों में भावार्थ — यही पद्य-ब्लॉक का संकेत
    nx = [x for x in L[i + 1:i + 14] if not isnoise(x)][:2]
    pv = [x for x in L[max(0, i - 6):i] if not isnoise(x)][-1:]
    okb = bool(nx) and re.match(r'\W*भा[वब][ा]?[र्थाथ]', nx[0])
    okv = bool(pv) and vend(pv[0]) and len(clean(l)) > 25
    if not (okb or okv): continue
    blk = [clean(ENDN.sub('', l))]; j = i - 1; title = ''
    while j >= 0 and len(blk) < 10:
        x = L[j]
        if isnoise(x): j -= 1; continue
        if ENDN.search(x) or re.search(r'भावार्थ|भावाथ', x): break
        if not vend(x):
            c = clean(x)
            if len(c) < 40 and not re.search(r'[।॥]', c): title = c
            break
        blk.insert(0, clean(x)); j -= 1
    avg = sum(len(x) for x in blk) / len(blk)
    # छप्पय: अन्तिम पंक्ति (टेक) पहले भी आती है — उससे पहले का गद्य हटाएँ
    import difflib
    key = re.sub(r'\W', '', blk[-1])[:20]
    for s in range(len(blk) - 2):
        if difflib.SequenceMatcher(None, re.sub(r'\W', '', blk[s])[:20], key).ratio() > .7: blk = blk[s:]; break
    rf = len(blk) >= 3 and difflib.SequenceMatcher(None, re.sub(r'\W', '', blk[0])[:30], re.sub(r'\W', '', blk[-1])[:30]).ratio() > .6
    kind = 'c' if (rf or len(blk) >= 6) else 'k'
    A.append({'i': i, 'n': n, 'kind': kind, 'title': title, 'lines': blk})
def lis(xs):
    import bisect
    tails, ti, prev = [], [], [None] * len(xs)
    for c, x in enumerate(xs):
        p = bisect.bisect_left(tails, x['n'])
        if p == len(tails): tails.append(x['n']); ti.append(c)
        else: tails[p] = x['n']; ti[p] = c
        prev[c] = ti[p - 1] if p else None
    keep = []; c = ti[-1] if ti else None
    while c is not None: keep.append(xs[c]); c = prev[c]
    return keep[::-1]
C = lis([x for x in A if x['kind'] == 'c']); K = lis([x for x in A if x['kind'] == 'k'])
ci = [(x['i'], x['n']) for x in C]
for k in K: k['c'] = max([n for i, n in ci if i < k['i']], default=0)
lastC = C[-1]['n'] if C else 0; lastK = K[-1]['n'] if K else 0
json.dump({'c': C, 'k': K}, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
cm = [i for i in range(1, lastC + 1) if i not in {x['n'] for x in C}]; km = [i for i in range(1, lastK + 1) if i not in {x['n'] for x in K}]
print('chhappay', len(C), 'last', lastC, 'missing', len(cm), cm[:30]); print('kavitt', len(K), 'last', lastK, 'missing', len(km), km[:40])
