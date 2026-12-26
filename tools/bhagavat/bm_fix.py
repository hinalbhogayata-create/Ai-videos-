import sys,json;sys.path.insert(0,'.')
from bm_parse import get
from refs import refs
R=refs(); F='/tmp/claude-0/s/678153769850/scratchpad/sd2/bm_sd.json'
d=json.load(open(F)); bad=set(json.load(open('/tmp/claude-0/s/678153769850/scratchpad/sd2/order_bad.json')))
todo=[k for k,r in d.items() if r is None or r.get('miss') or k in bad]
for k in todo: d[k]=None
good=sorted((tuple(map(int,k.split('.'))),r['vp']) for k,r in d.items() if r and 'vp' in r)
import bisect
keys=[g[0] for g in good]
for k in todo:
    key=tuple(map(int,k.split('.'))); i=bisect.bisect_left(keys,key)
    lo=good[i-1][1] if i else 0; hi=good[i][1] if i<len(good) else 10**9
    r=None
    for L in (12,10,8):
        r=get(key,R,lo-500,hi+500,L)
        if r and not r.get('miss'): break
    d[k]=r
    print(k, None if r is None else {x:y for x,y in r.items() if x not in('s','h')}, (r or {}).get('s','')[:80])
json.dump(d,open(F,'w'),ensure_ascii=False)
