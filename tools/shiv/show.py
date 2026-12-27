import json,sys
S=json.load(open('/tmp/claude-0/s/678153769850/scratchpad/shiv/s.json'))
for a in sys.argv[1:]:
    p,r=a.rsplit('.',1) if a.count('.')==2 and ':' in a else (a,None)
    if ':' in a:
        base,rng=a.split(':');x,y=map(int,rng.split('-'))
        for v in range(x,y+1):
            k=f'{base}.{v}'
            if k in S: print(k,S[k])
    else: print(a,S.get(a))
