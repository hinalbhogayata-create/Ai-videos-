# जहाँ पुस्तक-अंक ≠ वेबसाइट-अंक: दोनों अंकों की टीका निकालकर श्लोक-शब्दों से अधिक मेल वाली चुनना
import sys,json,re;sys.path.insert(0,'.')
import bm_parse as B
from refs import refs
from ms_pick import Src,SRC,quality
R=refs(); SC='/tmp/claude-0/s/678153769850/scratchpad/sd2/'
ms=json.load(open(SC+'ms.json'))
sk=lambda t:re.sub(r'[^\u0915-\u0939]','',re.sub(r'[ङञणनम]्(?=[क-ह])','',t.replace('ं','')))
tri=lambda t:{sk(t)[i:i+3] for i in range(len(sk(t))-2)}
srcs={n:Src(n,p) for n,p in SRC.items()}
for k,m in ms.items():
    if not m.get('bn') or m['bn']==int(k.split('.')[2]): continue
    key=tuple(map(int,k.split('.'))); vt=tri(R[key]['t'])
    # दोनों अंकों पर bm का खण्ड
    vp,sc=B.find_verse(R[key]['t'])
    best=None
    for n in {key[2],m['bn']}:
        i=B.bisect.bisect_left(B.BD,vp-3000)
        for j in range(i,min(i+14,len(B.BD))):
            if B.BD[j]-vp>20000: break
            u=B.unit_bd(j,n)
            if u and u[2][0]<=n<=u[2][1]:
                score=len(tri(u[0])&vt)/max(1,len(tri(u[0])))
                if not best or score>best[0]: best=(score,n,u)
                break
    if not best: print(k,'कोई नहीं'); continue
    score,n,u=best
    cands={'bm':u[0]}
    for nm,s in srcs.items():
        sp=s.span(u[0],n) if len(u[0])>=40 else None
        if sp and 0.6*len(u[0])<=len(sp[0])<=1.6*len(u[0]): cands[nm]=sp[0]
    q={nm:quality(t) for nm,t in cands.items()}; b=max(q,key=q.get)
    if u[3]: ms[k]={'none':1,'rng':list(u[2])}
    else: ms[k].update({'s':cands[b],'src':b,'h':u[1],'rng':list(u[2]),'bn':n})
    print(k,'चुना अंक',n,'मेल',round(score,2),'|',u[0][:70])
json.dump(ms,open(SC+'ms.json','w'),ensure_ascii=False)
