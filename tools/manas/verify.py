"""हर चरण (पद) को गीताप्रेस मूल-पाठ की दो OCR प्रतियों (a, b) से मिलाना।
Usage: verify.py <a.txt> <b.txt>  → vr.json (सुझाव) और सारांश"""
import json,re,sys,difflib,collections
K=json.load(open('manas_all.json'))
def toks(s):
    s=re.sub(r'[0-9०-९]+|\([कखगघ]\)','',s)
    s=re.sub(r'[^\u0900-\u0963\u0970-\u097f ]',' ',s)
    return [w for w in s.split() if w not in ('चौ','दो','सो','छं')]
def padas(text):
    out=[]
    for l in text.split('\n'):
        l=re.sub(r'^\s*(चौ|दो|सो|छं|छ|श्लोक)[०o.]*\s*[-—–]+','',l)
        for p in re.split(r'[।॥|]+',l):
            t=toks(p)
            if len(t)>=2: out.append(t)
    return out
def index(P):
    I=collections.defaultdict(set)
    for i,t in enumerate(P):
        for j in range(len(t)-1): I[(t[j],t[j+1])].add(i)
    return I
A=padas(open(sys.argv[1]).read()); B=padas(open(sys.argv[2]).read())
SA={' '.join(t) for t in A}; SB={' '.join(t) for t in B}
IA=index(A); IB=index(B)
def best(t,P,I):
    c=collections.Counter()
    for j in range(len(t)-1):
        for i in I.get((t[j],t[j+1]),()): c[i]+=1
    if not c: return None,0
    cand=[i for i,_ in c.most_common(5)]
    r=max(cand,key=lambda i:difflib.SequenceMatcher(None,t,P[i]).ratio())
    return P[r],difflib.SequenceMatcher(None,t,P[r]).ratio()
stat=collections.Counter(); R=[]
for k,U in K.items():
    for ui,u in enumerate(U):
        for bi,b in enumerate(u['b']):
            if b[0]=='श्लोक': continue
            for li,l in enumerate(b[1]):
                for p in re.split(r'[।॥|]+',l):
                    t=toks(p)
                    if len(t)<2: continue
                    s=' '.join(t)
                    if s in SA or s in SB: stat['exact']+=1; continue
                    ba,ra=best(t,A,IA); bb,rb=best(t,B,IB)
                    if ba and bb and ba==bb and ra>=.6: stat['ab-agree-diff']+=1; R.append([k,ui,bi,li,s,' '.join(ba),'AB'])
                    elif (ba and ra>=.75) or (bb and rb>=.75):
                        stat['one-diff']+=1; R.append([k,ui,bi,li,s,' '.join(ba or []),' '.join(bb or [])])
                    else: stat['nomatch']+=1; R.append([k,ui,bi,li,s,'',''])
json.dump(R,open('/tmp/claude-0/s/678153769850/scratchpad/vr.json','w'),ensure_ascii=False)
print(stat)
