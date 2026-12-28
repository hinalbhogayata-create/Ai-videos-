"""छन्द-जाँच: श्लोक के दोनों अर्ध — अनुष्टुप्, आर्या, या समवृत्त (दो पाद समान लघु-गुरु क्रम) — में बैठे तभी 'शुद्ध'।"""
import re
C = '\u0915-\u0939\u0958-\u095F'; V = 'अआइईउऊऋॠऌएऐओऔ'
LONGV = set('आईऊॠएऐओऔ'); LONGM = set('ािीुूृॄेैोौ') - set('िुृ')
def syl(s):
    s = re.sub(r'[^\u0900-\u097F]', '', s).replace('ऽ', '').replace('\u200d', '').replace('\u200c', '')
    out = []  # [weight, closed]
    i = 0; n = len(s)
    while i < n:
        ch = s[i]
        if re.match(f'[{C}]', ch):
            j = i
            while j + 2 < n + 1 and j + 1 < n and s[j + 1] == '्' and j + 2 < n and re.match(f'[{C}]', s[j + 2]): j += 2
            onset = (j - i) // 2 + 1
            if onset > 1 and out: out[-1][0] = 'G'
            k = j + 1
            if k < n and s[k] == '्':  # अन्त्य हलन्त
                if out: out[-1][0] = 'G'
                i = k + 1; continue
            w = 'L'
            if k < n and s[k] in 'ािीुूृॄेैोौ':
                if s[k] in LONGM: w = 'G'
                k += 1
            if k < n and s[k] in 'ंःँ': w = 'G' if s[k] != 'ँ' else w; k += 1
            out.append([w]); i = k
        elif ch in V:
            w = 'G' if ch in LONGV else 'L'; k = i + 1
            if k < n and s[k] in 'ंः': w = 'G'; k += 1
            out.append([w]); i = k
        else: i += 1
    return ''.join(x[0] for x in out)
def anu(p):
    return len(p) == 8 and p[4] == 'L' and p[5] == 'G'
def ok(v):
    h = [x for x in re.split(r'[।|]', v) if x.strip()]
    if len(h) == 4: h = [h[0] + h[1], h[2] + h[3]]
    if len(h) == 1:  # दण्ड छूटा — अक्षर-मध्य से दो अर्ध
        w = h[0].split(); best = None
        for k in range(1, len(w)):
            a, b = ' '.join(w[:k]), ' '.join(w[k:])
            if len(syl(a)) == len(syl(b)): best = (a, b); break
        if not best: return False
        h = list(best)
    if len(h) != 2: return False
    a, b = syl(h[0]), syl(h[1])
    if len(a) == 16 and len(b) == 16:
        return anu(a[:8]) and anu(a[8:]) and anu(b[:8]) and anu(b[8:]) and a[14] == 'L' and b[14] == 'L' and a[6] == 'G' and b[6] == 'G'
    m = lambda p: sum(2 if c == 'G' else 1 for c in p)
    if m(a) in (30, 29) and m(b) in (27, 26): return True  # आर्या (अन्त्य लघु→गुरु छूट)
    if len(a) == len(b) and len(a) % 2 == 0 and 20 <= len(a) <= 46:
        n = len(a) // 2; ps = [a[:n], a[n:], b[:n], b[n:]]
        if all(p[:-1] == ps[0][:-1] for p in ps): return True
    if len(a) % 2 == 0 and len(b) % 2 == 0 and 20 <= len(a) <= 46 and abs(len(a) - len(b)) == 2 and False: return True
    # उपजाति (इन्द्रवज्रा/उपेन्द्रवज्रा: प्रथम अक्षर भिन्न)
    if len(a) == len(b) == 22:
        ps = [a[:11], a[11:], b[:11], b[11:]]
        return all(p[1:10] == 'GLGGLLGLG'[0:9] for p in ps)
    return False
