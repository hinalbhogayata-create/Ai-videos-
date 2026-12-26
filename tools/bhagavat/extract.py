# श्रीधरी टीका (काशी संस्करण, archive.org OCR) से हर श्लोक की टीका ढूँढना
import re, json, sys, collections
sys.path.insert(0, '.')
from refs import refs
D='०१२३४५६७८९'
src=sys.argv[1]
raw=open(src,encoding='utf-8').read()
T=re.sub(r'[A-Za-z$£¢§&@#%^*_=<>~`{}\[\]\\]+','',raw)
T=re.sub(r'\s+',' ',T)
mk=[(m.start(),m.end(),int(''.join(str(D.index(c)) for c in m[1]))) for m in re.finditer(r'॥\s*([०-९]{1,3})\s*॥?',T)]
segs=[]  # (start,end,num,text)
prev=0
for a,b,num in mk:
    segs.append((prev,b,num,T[prev:a].strip())); prev=b
W=lambda s:[w for w in re.findall(r'[\u0900-\u097F]+',s) if len(w)>=3]
def sk(w): return re.sub(r'[ािीुूृेैोौंँः़्ॅ]','',w)
idx=collections.defaultdict(list)
for m in re.finditer(r'[\u0900-\u097F]{5,}',T): idx[sk(m[0])].append(m.start())
def locate(v):
    ws=sorted(set(sk(w) for w in W(v) if len(sk(w))>=4),key=lambda w:len(idx.get(w,[]) or [9e9]))
    pos=[p for w in ws[:8] for p in idx.get(w,[])[:40]]
    if not pos: return None
    best=max(pos,key=lambda p:sum(1 for q in pos if abs(q-p)<600))
    return best
def tikalike(t): return t.count('|')+t.count('।')>=1 and len(t)>25
R=refs(); out={}; miss=[]
for k,v in sorted(R.items()):
    p=locate(v['t']); num=k[2]
    if p is None: miss.append(k); continue
    vw=set(sk(w) for w in W(v['t']))
    cand=[]
    for s in segs:
        if s[2]!=num or s[0]<p-25000 or s[0]>p+45000: continue
        t=s[3]
        if not tikalike(t): continue
        tw=[sk(w) for w in W(t)]
        if not tw: continue
        hit=sum(1 for w in set(tw) if w in vw)
        cand.append((hit/ (len(vw)**.5+1), hit, abs(s[0]-p), t))
    if not cand: miss.append(k); continue
    cand.sort(key=lambda c:(-c[0],c[2]))
    sc,hit,dist,t=cand[0]
    out['.'.join(map(str,k))]={'t':t,'hit':hit,'sc':round(sc,2),'d':dist}
json.dump(out,open('raw_sd.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
print('found',len(out),'miss',len(miss))
print(collections.Counter(min(int(v['sc']*2)/2,3) for v in out.values()))
