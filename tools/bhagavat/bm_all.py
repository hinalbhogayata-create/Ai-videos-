import sys,json;sys.path.insert(0,'.')
from bm_parse import get
from refs import refs
R=refs(); out={}
for key in sorted(R):
    r=get(key,R); out['.'.join(map(str,key))]=r
json.dump(out,open('/tmp/claude-0/s/678153769850/scratchpad/sd2/bm_sd.json','w'),ensure_ascii=False)
st={'found':0,'none':0,'miss':0,'noverse':0}
for k,r in out.items():
    if r is None: st['noverse']+=1
    elif r.get('miss'): st['miss']+=1
    elif r.get('none'): st['none']+=1
    else: st['found']+=1
print(st)
