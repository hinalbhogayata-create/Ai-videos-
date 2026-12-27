"""संस्कृत OCR (s.txt) का अध्याय-सूचकांक: 'अथ …ऽध्यायः' शीर्षक + श्लोक-संख्या के 1 पर लौटने से।
उपयोग: python3 idx.py → s_idx.json {"स्क.अ": [आरम्भ-पंक्ति, अन्त-पंक्ति]} और s.json {"स्क.अ.श्लो": पाठ}"""
import re, json
B = '/tmp/claude-0/s/678153769850/scratchpad/dbh/'
L = open(B + 's.txt', encoding='utf-8').read().split('\n')
D = '०१२३४५६७८९'
U = [('एकोन', -1), ('एक', 1), ('द्वा', 2), ('द्वि', 2), ('दि', 2), ('त्रयो', 3), ('त्रि', 3), ('चतु', 4), ('पञ्च', 5), ('पश्च', 5), ('पंच', 5), ('षो', 6), ('षड', 6), ('षट्', 6), ('सप', 7), ('अष्', 8), ('अष्ट', 8), ('नव', 9)]
def ordn(w):
    w = re.sub(r'^[^\u0900-\u097f]*', '', w)
    w = re.sub(r'^(अथ|श्रथ|धथ)\s*', '', w)
    if w[:1] == 'ा': w = 'अ' + w[1:]
    elif w[:1] in 'ेंै': w = 'ए' + w[1:]
    base = {'प्रथ': 1, 'द्वित': 2, 'दित': 2, 'ततीय': 3, 'तृती': 3, 'वतीय': 3, 'चतुर्थ': 4, 'चतुथ': 4, 'पञ्चम': 5, 'षष्ठ': 6, 'सप्रम': 7, 'सप्तम': 7, 'अष्टम': 8, 'नवम': 9, 'दशम': 10, 'दश्षम': 10}
    for k, v in base.items():
        if w.startswith(k): return v
    t = 0
    if 'त्रिं' in w or 'त्रिग' in w or 'त्रिश' in w: t = 30
    elif 'चत्वा' in w: t = 40
    elif 'पञ्चाश' in w: t = 50
    elif 'विं' in w or 'विश' in w or 'वि्' in w: t = 20
    elif 'दश' in w or 'दज' in w or 'दंश' in w or 'द्ञ' in w or 'दश्च' in w or 'दश्ल' in w: t = 10
    if not t: return 0
    for k, v in U:
        if w.startswith(k): return t + v
    return t
st = []
for i, l in enumerate(L):
    x = l.strip()
    x = re.sub(r'^[^\u0900-\u097f]+', '', x)
    if re.match(r'^((अथ|श्रथ|धथ)\s*)?\S{3,30}ऽध्याय[ःा:]?\s*$', x) and not x.startswith('इति'):
        st.append((i, ordn(x)))
CH = [20, 12, 30, 25, 35, 31, 40, 24, 50, 13, 24, 14]
# स्कन्ध: 'प्रथमोऽध्यायः' (पंक्ति 714 के बाद) से
SKS = [714, 2655, 4019, 6907, 9265, 12760, 15806, 19626, 21072, 26389, 27295, 29074]
st.append((2655, 1)); st.sort()
idx = {}; sk = 0; marks = []; prev = 0
for i, n in st:
    if i < 700: continue
    while sk < 12 and i >= SKS[sk]: sk += 1; prev = 0
    if not sk: continue
    c = n if (n and prev < n <= prev + 3) else prev + 1
    if c > CH[sk - 1]: continue
    marks.append((i, sk, c)); prev = c
pat = re.compile(r'[॥।|]\s*([०-९]{1,3})\s*[॥।|]')
S = {}
for j, (i, sk, n) in enumerate(marks):
    e = marks[j + 1][0] if j + 1 < len(marks) else len(L)
    ch = n; prev = 0; buf = ''
    nxt = marks[j + 1][2] if j + 1 < len(marks) and marks[j + 1][1] == sk else 999
    for li in range(i + 1, e):
        line = L[li]
        if re.search(r'महापुराणे\s*\S*स्कन्ध', line) and 'इति' not in line: continue  # पृष्ठ-शीर्षक
        last = 0
        for m in pat.finditer(line):
            v = int(''.join(str(D.index(c)) for c in m.group(1)))
            seg = (buf + ' ' + line[last:m.start()]).strip(); buf = ''; last = m.end()
            if v == 1 and prev > 3 and ch + 1 < nxt: ch += 1
            prev = v
            k = f'{sk}.{ch}.{v}'
            if k not in S: S[k] = re.sub(r'\s+', ' ', seg)
            idx.setdefault(f'{sk}.{ch}', [li, li])[1] = li
        rest = line[last:].strip()
        if rest and not rest.startswith('इति') and 'उवाच' not in rest: buf += ' ' + rest
        elif 'उवाच' in rest: buf = ''
json.dump(S, open(B + 's.json', 'w', encoding='utf-8'), ensure_ascii=False)
json.dump(idx, open(B + 's_idx.json', 'w', encoding='utf-8'), ensure_ascii=False)
miss = [f'{k+1}.{a}' for k in range(12) for a in range(1, CH[k]+1) if f'{k+1}.{a}' not in idx]
print(len(S), 'chapters', len(idx), 'missing', miss)
