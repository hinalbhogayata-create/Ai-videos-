import json,re,difflib,collections,sys
sys.argv=['x',None,None]
src=open('verify.py').read();exec(src.split('A=padas')[0]);exec('def best'+src.split('def best')[1].split('stat=')[0])
R=json.load(open('/tmp/claude-0/s/678153769850/scratchpad/vr.json'))
A=padas(open('/tmp/claude-0/s/678153769850/scratchpad/rcm/a.txt').read());B=padas(open('/tmp/claude-0/s/678153769850/scratchpad/rcm/b.txt').read())
IA=index(A);IB=index(B)
WA=set()
import glob
for f in glob.glob('/tmp/claude-0/s/678153769850/scratchpad/sk/WirelessAlien_Ramcharitmanas/main/data/verses/*.json'):
    for e in json.load(open(f)):
        for t in padas(e['content']): WA.add(' '.join(t))
WW=collections.Counter(w for s in WA for w in s.split())
def sk(w): return re.sub(r'[\u093e-\u094d\u0901-\u0903\u093c\u0962\u0963]','',w).replace('ड़','ड').replace('ढ़','ढ')
auto=[];rev=[]
for k,ui,bi,li,s,a,b in R:
    if not a and not b: continue
    t=s.split()
    ca,_=best(t,A,IA); cb,_=best(t,B,IB)
    for cand in (ca,cb):
        pass
    if not ca or not cb: continue
    def al(c):
        m={}
        for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,t,c).get_opcodes():
            if op=='equal': 
                for x in range(i2-i1): m[i1+x]=c[j1+x]
            elif op=='replace' and i2-i1==j2-j1:
                for x in range(i2-i1): m[i1+x]=c[j1+x]
        return m
    ma,mb=al(ca),al(cb)
    for i,w in enumerate(t):
        if i in ma and i in mb and ma[i]==mb[i]!=w:
            g=ma[i]; wa=s in WA
            rec=[k,ui,bi,li,w,g,s,WW.get(g,0),WW.get(w,0)]
            (auto if sk(g)==sk(w) else rev).append(rec)
json.dump({'auto':auto,'rev':rev},open('/tmp/claude-0/s/678153769850/scratchpad/vote.json','w'),ensure_ascii=False)
print(len(auto),len(rev))
import random;random.seed(2)
for r in random.sample(auto,30): print('A',r[4],'→',r[5],'| wa',r[7],r[8],'|',r[6])
for r in rev[:80]: print('R',r[0],r[1],r[4],'→',r[5],'| wa',r[7],r[8],'|',r[6])
