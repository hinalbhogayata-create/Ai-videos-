"""tt.json (tesseract) + archive OCR शब्दकोश → शुद्धतर पाठ; प्रकरण-सीमाएँ पन्नों से। उपयोग: python3 -I fix.py tt.json s1952.txt out.json"""
import re, sys, json
from collections import Counter
T = json.load(open(sys.argv[1], encoding='utf-8')); A = open(sys.argv[2], encoding='utf-8').read(); A2 = open(sys.argv[4], encoding='utf-8').read() if len(sys.argv) > 4 else ''
W = lambda s: re.findall(r'[\u0900-\u0963\u0970-\u097F]+', s)
VA = Counter(W(A)) + Counter(W(A2)); VT = Counter(w for t in T for v in t['v'] for w in W(v['t']))
SUB = [('ख', 'स्य'), ('ख', 'स्व'), ('ठ', 'ल'), ('ट', 'ल'), ('ञ्च', 'ञ्ज'), ('त्र', 'न्न'), ('रल', 'रत्न'), ('सरख', 'सरस्व'), ('ड', 'ङ'), ('च्छ', 'च्च'), ('मा', 'भा'), ('भ', 'म'), ('म', 'भ'), ('यु', 'गु'), ('ष', 'प'), ('प', 'ष'), ('व', 'ब'), ('ब', 'व'), ('ज', 'ज्ज'), ('थ', 'य'), ('घ', 'ध'), ('ध', 'घ')]
good = lambda w: VA[w] >= 1 and (VT[w] >= 2 or VA[w] >= 2)
fixed = 0
KEEP = ('मुख', 'सुख', 'दुःख', 'नख', 'शिख', 'लिख', 'शाख', 'मख', 'खख')
def kh(w):
    # निर्णयसागर का "स्य/स्व" संयुक्ताक्षर दोनों OCR में "ख" पढ़ा गया
    if w.endswith('ख') and not w.endswith(KEEP): w = w[:-1] + 'स्य'
    w = re.sub(r'ख(?=[ाेैोौ]?(?:पि|पर|ान्|ाम्|ैव|ेव|ापि|ात्)?$)', lambda m: 'स्य', w) if False else w
    if w.startswith('ख') and not re.match(r'ख(लु|ल|ग|ेद|्या|ड्ग|ञ्ज|र|न|ण्ड|द्यो)', w):
        c = 'स्व' + w[1:]
        if VA[c] + VT[c] >= 1: w = c
    for a, b in (('सरख', 'सरस्व'), ('रल', 'रत्न'), ('विचै', 'विद्यै'), ('विचा', 'विद्या'), ('वियया', 'विद्यया'), ('वियार', 'विद्यार')):
        if a in w:
            c = w.replace(a, b)
            if VA[c] + VT[c] >= 1 or a in ('सरख', 'विचा', 'वियया'): w = c
    return w
def fw(w):
    global fixed
    w = kh(w)
    if good(w) or len(w) < 3: return w
    best = None
    for a, b in SUB:
        i = w.find(a)
        while i >= 0:
            c = w[:i] + b + w[i + len(a):]
            if VA[c] + VT[c] >= 2 and (best is None or VA[c] + VT[c] > VA[best] + VT[best]): best = c
            i = w.find(a, i + 1)
    if best: fixed += 1; return best
    return w
AL = A.split('\n'); NORM = lambda s: re.sub(r'[^\u0915-\u0939\u0905-\u0914]', '', s)
pos = []; buf = []
for i, l in enumerate(AL):
    n = NORM(l); pos += [i] * len(n); buf.append(n)
AN = ''.join(buf)
def ahead(v, start=0):
    s = NORM(v)
    for off in (0, 8, 16, 24):
        k = s[off:off + 12]
        if len(k) < 10: break
        j = AN.find(k, start)
        if j >= 0:
            li = pos[j]
            for x in AL[max(0, li - 4):li][::-1]:
                x = x.strip()
                if x and len(x) < 34 and not re.search(r'[।|॥०-९]', x):
                    h = re.sub(r'[^\u0900-\u097F\s]', '', x).strip()
                    if len(NORM(h)) >= 3 and not re.search(r'भाण्डा|प्रकरण', h): return h, j
            return None, j
    return None, None
B = [(52, 2), (135, 3), (204, 4), (230, 5), (273, 6), (403, 7)]
def prk(pg):
    p = 1
    for s, v in B:
        if pg >= s: p = v
    return p
import difflib
AW = re.split(r'(\s+)', A)
def aver(v):
    """archive में वही श्लोक (प्रथम 12 अक्षर-खण्ड से स्थान, फिर ॥ n ॥ तक)"""
    s = NORM(v['t'])
    for off in (0, 10, 20):
        k = s[off:off + 12]
        if len(k) < 10: return None
        j = AN.find(k)
        if j >= 0 and AN.find(k, j + 1) < 0:
            li = pos[j]; seg = ' '.join(AL[li:li + 12])
            m = re.search(r'॥\s*[०-९]{1,3}\s*॥', seg)
            seg = seg[:m.start()] if m else seg
            # आरम्भ: k जहाँ से शुरू हो (मोटा अनुमान — पंक्ति का आरम्भ)
            return seg
    return None
def mkw(X):
    L = X.split('\n'); ps = []; bf = []
    for i, l in enumerate(L):
        n = NORM(l); ps += [i] * len(n); bf.append(n)
    return L, ps, ''.join(bf)
WIT = [(AL, pos, AN)] + ([mkw(A2)] if A2 else [])
def aver2(v, w):
    L, ps, N = w; s = NORM(v['t'])
    for off in (0, 10, 20, 30):
        k = s[off:off + 12]
        if len(k) < 10: return None
        j = N.find(k)
        if j >= 0 and N.find(k, j + 1) < 0:
            li = ps[j]; seg = ' '.join(L[li:li + 12]); m = re.search(r'॥\s*[०-९]{1,3}\s*॥', seg)
            return seg[:m.start()] if m else seg
    return None
F = lambda w: VA[w] + VT[w]
def merge(tv, av):
    a = tv.split(); b = av.split()
    sm = difflib.SequenceMatcher(None, [NORM(x) for x in a], [NORM(x) for x in b], autojunk=False)
    o = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal': o += a[i1:i2]
        elif op == 'replace' and i2 - i1 == j2 - j1:
            for x, y in zip(a[i1:i2], b[j1:j2]):
                kx, ky = kh(x), kh(y)
                o.append(ky if F(NORM(ky)) > 2 * F(NORM(kx)) + 1 else kx)
        else: o += a[i1:i2]
    return ' '.join(o)
nm = 0
out = []
for t in T:
    pr = prk(t['pr'])
    for v in t['v']:
        hit = 0
        for w in WIT:
            av = aver2(v, w)
            if av: v['t'] = merge(v['t'], re.sub(r'[A-Za-z0-9©^@#$%&*_=+<>{}\[\]~`"]+', '', av)); hit = 1
        nm += hit
    vs = [{'n': v['n'], 't': re.sub(r'[\u0900-\u0963\u0970-\u097F]+', lambda m: fw(m.group(0)), re.sub(r'[A-Za-z0-9©^@#$%&*_=+<>{}\[\]~`"]+', '', v['t'])).replace('|', '।').strip(' ।-')} for v in t['v']]
    ah, _ = ahead(t['v'][0]['t'])
    if ah: t['t'] = ah
    if not re.search(r'(ः|म्|ा|नि|ी|सा|न्दा|णम्|यः|काः|ानि|ते|त्)$', t['t']) or len(NORM(t['t'])) < 3: t['t'] = 'विविध सुभाषित'
    if out and out[-1]['pr'] == pr and t['t'] == out[-1]['t']: out[-1]['v'] += vs
    else: out.append({'t': t['t'], 'pr': pr, 'pg': t['pr'], 'v': vs})
json.dump(out, open(sys.argv[3], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
# बड़े खण्डों को 40-40 के भागों में
o2 = []
for t in out:
    if len(t['v']) > 60:
        for k in range(0, len(t['v']), 40): o2.append(dict(t, v=t['v'][k:k + 40], part=k // 40 + 1))
    else: o2.append(t)
out = o2
json.dump(out, open(sys.argv[3], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('archive-merged', nm); print('topics', len(out), 'verses', sum(len(t['v']) for t in out), 'word-fixes', fixed, Counter(t['pr'] for t in out))
