# प्रतीक-जाँच: टीका में "—Xमिति ।" रूप का प्रतीक उसी श्लोक के शब्दों से शुरू होना चाहिए
import json,re,sys;sys.path.insert(0,'.')
from refs import refs
R=refs();F=json.load(open('sd_final.json'))
def sk(t): return re.sub(r'[^\u0915-\u0939]','',re.sub(r'[ङञणनम]्(?=[क-ह])','',t.replace('ं','')))
PR=re.compile(r'[-—–]\s*([\u0900-\u097f]{2,}?)(?:मिति|ेति|ाविति|ीति|इति|\s+इति)\s*[।|,]')
good=0;bad=[];none=0
for k,v in F.items():
    if v.get('none'):continue
    key=tuple(map(int,k.split('.')))
    lo,hi=v.get('rng',[key[2],key[2]])
    # संयुक्त टीका: उस समूह के सभी श्लोक
    vs=''.join(sk(R[(key[0],key[1],j)]['t']) for j in range(lo,hi+1) if (key[0],key[1],j) in R) or sk(R[key]['t'])
    pr=[sk(p) for p in PR.findall(v['s']) if len(sk(p))>=2]
    if not pr: none+=1;continue
    if any(p[:3] in vs or (len(p)==2 and p in vs) for p in pr): good+=1
    else: bad.append((k,pr[:3],v['s'][:90]))
print('प्रतीक मिला:',good,'| प्रतीक नहीं:',none,'| बेमेल:',len(bad))
for b in bad: print(' ',b)
