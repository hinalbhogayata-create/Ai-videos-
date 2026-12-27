"""एक अध्याय/श्लोक-समूह के लिए तीनों स्रोत दिखाना: S (संस्कृत-केवल संस्करण OCR), N (वेङ्कटेश्वर, नीलकण्ठी टीका सहित OCR), E (स्वामी विज्ञानानन्द अंग्रेज़ी, 1921–22)।
उपयोग: python3 look.py स्क.अ [श्लोक-से श्लोक-तक] [--en] [--tika]"""
import re, sys, json, os
B = '/tmp/claude-0/s/678153769850/scratchpad/dbh/'
S = json.load(open(B + 's.json'))
def roman(x):
    x = x.replace('l', 'I').replace('1', 'I').replace('|', 'I').replace('!', 'I')
    v = {'I': 1, 'V': 5, 'X': 10, 'L': 50}; t = 0
    for i, c in enumerate(x):
        if c not in v: return 0
        t += -v[c] if i + 1 < len(x) and v.get(x[i+1], 0) > v[c] else v[c]
    return t
def en_index():
    L = open(B + 'en.txt', encoding='utf-8').read().split('\n')
    idx = {}; sk = 0; prev = 99; start = None; key = None
    for i, l in enumerate(L[200:], 200):
        m = re.match(r'^Chapter ([IVXLl1|!]+)\s*$', l.strip())
        if m:
            n = roman(m.group(1))
            if not n: continue
            if n <= prev and n <= 2: sk += 1
            if key: idx[key] = (start, i)
            key = f'{sk}.{n}'; start = i; prev = n
    if key: idx[key] = (start, len(L))
    return L, idx
if __name__ == '__main__':
    ch = sys.argv[1]; a, b = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (1, 999)
    for v in range(a, b + 1):
        k = f'{ch}.{v}'
        if k in S: print(f'S {k}: {S[k]}')
    if '--en' in sys.argv:
        L, idx = en_index()
        if ch in idx:
            s, e = idx[ch]; txt = '\n'.join(L[s:e])
            if a > 1 or b < 999:
                ms = [m for m in re.finditer(r'(?m)^(\d+)(?:-(\d+))?\.', txt)]
                keep = []
                for j, m in enumerate(ms):
                    x, y = int(m.group(1)), int(m.group(2) or m.group(1))
                    if y >= a and x <= b: keep.append(txt[m.start():ms[j+1].start() if j + 1 < len(ms) else len(txt)])
                txt = ''.join(keep)
            print('E:', re.sub(r'\n(?!\d)', ' ', txt)[:6000])
