import sys,json,re;sys.path.insert(0,'.')
from ms_pick import Src,SRC,quality
SC='/tmp/claude-0/s/678153769850/scratchpad/sd2/'
d=json.load(open(SC+'bm_sd.json'))
HINDI=re.compile(r'(?<![\u0900-\u097f])(है|हैं|के|में|किया|किए|और|करते|होता|गया|अर्थात्‌?|इसलिए)(?![\u0900-\u097f])')
srcs={n:Src(n,p) for n,p in SRC.items()}
out={}
for k,r in d.items():
    if not r or 's' not in r: continue
    if r.get('none'): out[k]={'none':1,'rng':r['rng']}; continue
    bs=r['s']; 
    if len(HINDI.findall(bs))>=2: bs=''
    cands={'bm':bs} if bs else {}
    n=r.get('bn') or int(k.split('.')[2])
    base=bs or ''
    if len(base)>=40:
        for nm,s in srcs.items():
            sp=s.span(base,n)
            if sp and 0.6*len(base)<=len(sp[0])<=1.6*len(base) and len(HINDI.findall(sp[0]))<2: cands[nm]=sp[0]
    q={nm:round(quality(t),3) for nm,t in cands.items()}
    best=max(q,key=q.get) if q else None
    out[k]={'bn':r.get('bn'),'intro':r.get('intro',False),'s':cands.get(best,''),'src':best,'q':q,'h':r.get('h',''),'rng':r['rng'],'alts':cands}
json.dump(out,open(SC+'ms.json','w'),ensure_ascii=False)
import collections
print(len(out),collections.Counter(v.get('src','none') for v in out.values()))
print('कम गुणवत्ता (<0.85):',sorted(k for k,v in out.items() if v.get('q') and max(v['q'].values())<0.85))
