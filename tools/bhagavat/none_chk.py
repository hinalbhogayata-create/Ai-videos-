import sys,json,re;sys.path.insert(0,'.')
from ms_pick import Src,NUM,toi,sk
from refs import refs
R=refs(); d=json.load(open('/tmp/claude-0/s/678153769850/scratchpad/sd2/bm_sd.json'))
N=Src('ns40','/tmp/claude-0/s/678153769850/scratchpad/sd2/ns40.txt')
def vpos(src,t,L=12):
    k=sk(t);hits=[]
    for st in range(0,max(1,len(k)-L+1),4):
        w=k[st:st+L]
        if len(w)<L:break
        for m in re.finditer(re.escape(w),src.S):hits.append(src.P[m.start()])
    if not hits:return None
    return max(hits,key=lambda p:sum(1 for q in hits if abs(q-p)<1500))
for k,r in d.items():
    if not(r and r.get('none')):continue
    key=tuple(map(int,k.split('.')));n=key[2];vp=vpos(N,R[key]['t'])
    if vp is None:print(k,'श्लोक नहीं');continue
    vw=[sk(w)[:4] for w in re.findall(r'[\u0900-\u097f]{4,}',R[key]['t'])]
    W=N.raw[vp-5000:vp+5000];found=[]
    ms=list(NUM.finditer(W))
    for i,m in enumerate(ms):
        if toi(m[1])!=n:continue
        seg=W[ms[i-1].end() if i else 0:m.start()]
        pr=[x for x in re.findall(r'([\u0900-\u097f]+)(?:\s*इति|ेति|मिति)',seg) if any(sk(x).startswith(v) and len(v)>=3 for v in vw)]
        if pr and '॥' not in seg[-5:]:found.append((pr[:2],seg.strip()[-120:].replace('\n',' ')))
    print(k,'संभावित टीका!' if found else 'ठीक (टीका नहीं)',found[:1])
