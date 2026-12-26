# किसी भी प्रति में: श्लोक के पास "॥ n ॥" पर खत्म होने वाले खण्ड दिखाना
import sys,re;sys.path.insert(0,'.')
from ms_pick import Src,SRC,NUM,toi,sk
from refs import refs
R=refs(); src=Src(sys.argv[1],SRC[sys.argv[1]])
for a in sys.argv[2:]:
    key=tuple(map(int,a.split('.')));n=key[2];k=sk(R[key]['t']);hits=[]
    for L in (12,9):
        for st in range(0,max(1,len(k)-L+1),3):
            w=k[st:st+L]
            if len(w)<L:break
            for m in re.finditer(re.escape(w),src.S):hits.append(src.P[m.start()])
        if hits: break
    if not hits: print('##',a,'नहीं');continue
    vp=max(hits,key=lambda p:sum(1 for q in hits if abs(q-p)<1500))
    print('##',a,vp)
    W=src.raw[vp-4000:vp+6000];ms=list(NUM.finditer(W))
    for i,m in enumerate(ms):
        if toi(m[1])==n or (m[2] and toi(m[1])<=n<=toi(m[2])):
            seg=W[ms[i-1].end() if i else 0:m.end()]
            print('  [%+d]'%(vp-4000+m.start()-vp),re.sub(r'\s+',' ',seg)[-500:])
