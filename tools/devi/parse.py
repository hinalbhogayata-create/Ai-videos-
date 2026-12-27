"""देवीभागवत OCR (djvu txt) → {"स्क.अ.श्लो": पाठ}
अध्याय-सीमा: श्लोक-संख्या का 1 पर लौटना; अध्याय की पहचान: उस अंश के पृष्ठ-शीर्षकों ("…स्कन्धे अध्यायः N") का बहुमत।
उपयोग: python3 parse.py in.txt out.json"""
import re, sys, json, collections
D = '०१२३४५६७८९'
def num(x): return int(''.join(str(D.index(c)) if c in D else c for c in x))
SKW = [('प्रथम',1),('भ्रथम',1),('द्वितीय',2),('तृतीय',3),('चतुर्थ',4),('चतुथ',4),('पञ्चम',5),('पल्चम',5),('पंचम',5),('षष्ठ',6),('सप्तम',7),('सक्ठम',7),('सप्ठम',7),('अष्टम',8),('नवम',9),('दशम',10),('दक्षम',10),('एकाद',11),('द्वाद',12)]
s = open(sys.argv[1], encoding='utf-8').read()
hdr = re.compile(r'([^\s]*)स्कन्ध[^\n]{0,6}?अध्यायः\s*([०-९]{1,2})')
H = []
for m in hdr.finditer(s):
    w = s[max(0, m.start()-30):m.end()]; sk = 0
    for k, v in SKW:
        if k in w: sk = v; break
    if sk: H.append((m.start(), sk, num(m.group(2))))
pat = re.compile(r'[॥।|]\s*([०-९]{1,3})\s*[॥।|]')
V = []; last = 0
for m in pat.finditer(s):
    V.append((m.start(), num(m.group(1)), s[last:m.start()])); last = m.end()
# समूह
G = []; cur = []
for v in V:
    if cur and v[1] < cur[-1][1] and v[1] <= 2: G.append(cur); cur = []
    cur.append(v)
G.append(cur)
out = {}; hi = 0; amb = 0
for g in G:
    a, b = g[0][0], g[-1][0]
    c = collections.Counter((sk, ad) for p, sk, ad in H if a - 400 <= p <= b + 50)
    if not c: amb += 1; continue
    sk, ad = c.most_common(1)[0][0]
    for p, n, t in g:
        L = [l.strip() for l in t.split('\n') if l.strip() and not hdr.search(l)]
        txt = ' '.join(L[-2:]) if L and len(L[-1]) < 45 else (L[-1] if L else '')
        k = f'{sk}.{ad}.{n}'
        if k not in out: out[k] = txt
json.dump(out, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False)
CH = [20, 12, 30, 25, 35, 31, 40, 24, 50, 13, 24, 14]
have = {k.rsplit('.', 1)[0] for k in out}
miss = [f'{k+1}.{a}' for k in range(12) for a in range(1, CH[k]+1) if f'{k+1}.{a}' not in have]
print(len(out), 'groups', len(G), 'nohdr', amb, 'missing chapters', len(miss), miss[:40])
