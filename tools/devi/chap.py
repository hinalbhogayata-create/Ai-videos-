"""देवीभागवत OCR को अध्यायों में बाँटना — अध्याय-समाप्ति वाक्य ("इति श्रीदेवीभागवते महापुराणे ... स्कन्धे ... ऽध्यायः ॥N॥") से।
उपयोग: python3 chap.py in.txt out.json  → {"स्क.अ": पाठ}"""
import re, sys, json
D = '०१२३४५६७८९'
SKW = [('प्रथम',1),('द्वितीय',2),('तृतीय',3),('चतुर्थ',4),('पञ्चम',5),('पल्चम',5),('पंचम',5),('षष्ठ',6),('सप्तम',7),('सक्ठम',7),('अष्टम',8),('नवम',9),('दशम',10),('एकाद',11),('द्वाद',12)]
s = open(sys.argv[1], encoding='utf-8').read()
col = re.compile(r'इति[^\n]{0,30}?(?:भाग|मागव|भगव|गवत)[^\n]{0,60}?([^\s]*स्कन्ध[^\n]{0,40}?)ध्याय[^\n]{0,4}?[॥।|\\(]\s*([०-९]{1,2})')
out = {}; last = 0; got = []
for m in col.finditer(s):
    w = m.group(1); sk = 0
    for k, v in SKW:
        if k in w[:12] or k in s[m.start():m.start()+80]: sk = v; break
    n = int(''.join(str(D.index(c)) for c in m.group(2)))
    if sk: out[f'{sk}.{n}'] = s[last:m.start()]; got.append((sk, n))
    last = m.end()
json.dump(out, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False)
CH = [20, 12, 30, 25, 35, 31, 40, 24, 50, 13, 24, 14]
miss = [f'{k+1}.{a}' for k in range(12) for a in range(1, CH[k]+1) if f'{k+1}.{a}' not in out]
print(len(out), 'missing', len(miss), miss[:80])
