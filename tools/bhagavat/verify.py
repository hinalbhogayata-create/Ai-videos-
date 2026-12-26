# जाँच: हर टीका अपने ही श्लोक की हो — (1) अन्त का अंक = श्लोक-संख्या (2) श्लोक के शब्द टीका में हों
import re, sys
sys.path.insert(0, '.')
from refs import refs
from sd_data import SD
D='०१२३४५६७८९'
R=refs()
def sk(w): return re.sub(r'[ािीुूृेैोौंँःऽ़्ॅ\-]','',w)
bad=0
for k,v in SD.items():
    key=tuple(map(int,k.split('.')))
    if key not in R: print('NOREF',k); bad+=1; continue
    m=re.search(r'॥\s*([०-९]+)\s*॥\s*$',v['s'])
    num=int(''.join(str(D.index(c)) for c in m[1])) if m else None
    vw=[sk(w) for w in re.findall(r'[\u0900-\u097F]+',R[key]['t']) if len(sk(w))>=3]
    ts=sk(v['s'])
    hit=[w for w in set(vw) if w in ts]
    ok = num==key[2] and len(hit)>=2
    if not ok: bad+=1
    print(('OK ' if ok else 'BAD'),k,'अंक',num,'मेल-शब्द',len(hit),' '.join(sorted(hit)[:6]))
print('कुल',len(SD),'गलत',bad)
