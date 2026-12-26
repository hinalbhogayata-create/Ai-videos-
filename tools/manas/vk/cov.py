import json,sys
d=json.load(open(sys.argv[1]));ML=d['ML'];cov=set();last=-1;bad=0
for s in d['seq']:
    if s['m']:
        a,b=min(s['m']),max(s['m'])
        if a<last-3: bad+=1
        for j in range(max(a,last+1) if a>last else a,b+1): cov.add(j)
        last=max(last,b)
un={}
for j,x in enumerate(ML): un.setdefault(x[0],[0,0]); un[x[0]][1]+=1; un[x[0]][0]+=j in cov
print('cov',len(cov),'/',len(ML),'backjumps',bad)
print(' '.join(f"{u}:{c}/{t}" for u,(c,t) in un.items() if c<t*.7))
