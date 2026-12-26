#!/bin/bash
# श्रीधरी टीका: पूरा क्रम
cd "$(dirname "$0")"
L=/tmp/claude-0/s/678153769850/scratchpad/sd2
python3 -I bm_all.py > $L/p1.log 2>&1
python3 -I - <<'P' >> $L/p1.log
import json,bisect
d=json.load(open('/tmp/claude-0/s/678153769850/scratchpad/sd2/bm_sd.json'))
items=sorted([(tuple(map(int,k.split('.'))),r['vp']) for k,r in d.items() if r and 'vp' in r])
P=[p for _,p in items];tails=[];ti=[];prev=[-1]*len(P)
for i,p in enumerate(P):
    j=bisect.bisect_left(tails,p)
    if j==len(tails): tails.append(p);ti.append(i)
    else: tails[j]=p;ti[j]=i
    prev[i]=ti[j-1] if j else -1
keep=set();i=ti[-1]
while i!=-1: keep.add(i);i=prev[i]
out=['.'.join(map(str,items[i][0])) for i in range(len(P)) if i not in keep]
print('क्रम-बाहर',out); json.dump(out,open('/tmp/claude-0/s/678153769850/scratchpad/sd2/order_bad.json','w'))
P
python3 -I bm_fix.py > $L/p2.log 2>&1
python3 -I ms_run.py > $L/ms.log 2>&1
echo DONE >> $L/ms.log
