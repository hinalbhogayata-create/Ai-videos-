import json,re,sys
from prasang import P
K=json.load(open('manas_all.json'))
def norm(s): return re.sub(r'[^\u0900-\u0963\u0966-\u097f ]','',s).replace(' ','')
def lines(k):
    for ui,u in enumerate(K[str(k)]):
        for bi,b in enumerate(u['b']):
            for li,l in enumerate(b[1]): yield ui,bi,li,l
for k in map(int,sys.argv[1:] or range(1,8)):
    L=list(lines(k)); pos=0
    for t,ph in P[k][1:]:
        hits=[i for i,x in enumerate(L) if norm(ph) in norm(x[3])]
        after=[i for i in hits if i>=pos]
        if not after: print(k,'NOTFOUND',t,'|',ph,'| hits',[L[i][0] for i in hits][:6]); continue
        i=after[0]; flag='' if len(hits)==1 else f' (hits {[L[j][0] for j in hits][:8]})'
        print(k,f'u{L[i][0]}',t,'|',L[i][3][:40],flag); pos=i
