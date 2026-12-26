# पक्की जाँच: पुस्तक (OCR) में टीका उसी जगह छपी हो जहाँ उसका मूल श्लोक छपा है
import re, sys
sys.path.insert(0, '.')
from refs import refs
from sd_data import SD
D='०१२३४५६७८९'
raw=open('/tmp/claude-0/s/678153769850/scratchpad/sd/k.txt',encoding='utf-8').read()
def sk(t): return re.sub(r'[^\u0915-\u0939]','',t)   # केवल व्यंजन — मात्रा/OCR-भूलों से बचाव
# OCR में हर अक्षर का स्थान रखते हुए व्यंजन-कंकाल
pos=[i for i,c in enumerate(raw) if re.match(r'[\u0915-\u0939]',c)]; S=''.join(raw[i] for i in pos)
def find_all(t,L=14):
    k=sk(t); hits=[]
    for j in range(0,max(1,len(k)-L),5):
        q=k[j:j+L]
        if len(q)<L: break
        a=S.find(q)
        while a>=0: hits.append(pos[a]); a=S.find(q,a+1)
    return hits
def pratika(t,v):
    vw=[sk(w) for w in re.findall(r'[\u0900-\u097F]+',v)]
    out=[]
    for m in re.finditer(r'([\u0900-\u097F]+?)(?:\s+इति|ेति|मिति|ाविति|ीति|निति|िति)(?=[\s।|—]|$)',t):
        p=sk(m[1])
        if len(p)>=2 and any(w.startswith(p) for w in vw): out.append(m[0])
    return out
R=refs(); bad=0; P={}
def tikahits(t):
    parts=[x for x in re.split(r'…|—|\(|\)',t) if len(sk(x))>=12]
    return find_all(' '.join(parts),12) if parts else []
def vpos(key):
    vh=find_all(R[key]['t'],12)
    return max(set(vh),key=lambda p:sum(1 for q in vh if abs(q-p)<2000)) if vh else None
for k,v in SD.items():
    key=tuple(map(int,k.split('.'))); th=tikahits(v['s']); vp=vpos(key)
    P[k]=(th,vp)
# अध्याय-वार क्रम: पड़ोसी टीकाओं से
res={}
keys=sorted(SD,key=lambda k:tuple(map(int,k.split('.'))))
def anchor(k):
    th,vp=P[k]
    key=tuple(map(int,k.split('.')))
    if not th: return None,''
    tp=max(set(th),key=lambda p:sum(1 for q in th if abs(q-p)<3000))
    share=sum(1 for q in th if abs(q-tp)<3000)/len(th)
    vh=VH[k]
    if vh and share>=0.5:
        d=min(abs(tp-p) for p in vh)
        if d<9000: return tp,'श्लोक से दूरी %d'%d
    return None,''
VH={k:find_all(R[tuple(map(int,k.split('.')))]['t'],12) for k in keys}
A={k:anchor(k) for k in keys}
for k in keys:
    key=tuple(map(int,k.split('.'))); th,vp=P[k]; tp,why=A[k]
    pr=pratika(SD[k]['s'],R[key]['t'])
    if tp is None and th:
        tc=max(set(th),key=lambda p:sum(1 for q in th if abs(q-p)<3000)) if th else None
        nb=[A[j][0] for j in keys if j!=k and tuple(map(int,j.split('.')))[:2]==key[:2] and A[j][0] is not None and abs(tuple(map(int,j.split('.')))[2]-key[2])<=4]
        if nb:
            c=[tc] if tc is not None and min(abs(tc-q) for q in nb)<3000 else []
            if c: tp=c[0]; why='पड़ोसी श्लोकों की टीका के पास'
    # क्रम-जाँच
    ordok=True
    if tp is not None:
        for j in keys:
            kj=tuple(map(int,j.split('.')))
            if kj[:2]==key[:2] and A[j][0] is not None and j!=k and abs(kj[2]-key[2])<=3:
                if (kj[2]<key[2])!=(A[j][0]<tp): ordok=False
    o=SD[k].get('o')
    def tri(t): t=sk(t); return {t[i:i+3] for i in range(len(t)-2)}
    if o and len(tri(o)&tri(SD[k]['s']))<0.3*len(tri(o)): o=None   # टुकड़ा इसी टीका का हो
    if tp is None and o:
        a=raw.find(o); m=re.search(r'(?:॥|//)\s*([०-९]{1,3})\s*[॥|]?',raw[a:a+1500]) if a>=0 else None
        n=int(''.join(str(D.index(c)) for c in m[1])) if m else -1
        if m:  # OCR ने अंक बिगाड़ा हो तो: अगला अंक n+1 हो
            m2=re.search(r'(?:॥|//)\s*([०-९]{1,3})',raw[a+m.end():a+m.end()+2500])
            if m2 and int(''.join(str(D.index(c)) for c in m2[1]))==key[2]+1: n=key[2]
        near=[A[j][0] for j in keys if tuple(map(int,j.split('.')))[:2]==key[:2] and A[j][0] is not None]+find_all(R[key]['t'],12)
        if n in {key[2],int(str(key[2]).replace('6','9')),int(str(key[2]).replace('9','6'))} and near and min(abs(a-q) for q in near)<15000:
            tp=a; why='पुस्तक-टुकड़े के बाद अंक %d'%n
    ok=(tp is not None and (ordok or bool(pr))) or (tp is None and bool(pr))
    bad+=not ok
    print('OK ' if ok else 'BAD',k,why or '(स्थान नहीं)','क्रम ठीक' if ordok else 'क्रम गड़बड़','प्रतीक:',pr)
print('कुल',len(SD),'संदिग्ध',bad)
