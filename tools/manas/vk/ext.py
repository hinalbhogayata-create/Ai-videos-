import json,re,difflib
from collections import defaultdict
import sys,os
H=os.path.dirname(os.path.abspath(__file__))
K=json.load(open(H+'/../manas_all.json'))
def conv(u):
  r={'n':u['n'],'c':[],'h':[],'d':[]}
  for t,ls in u['b']:
    if t=='चौपाई': r['c']+=ls
    elif t=='छंद': r['h']+=ls
    elif t.startswith('दोहा'): r['d']+=ls
  return r
def nz(s): return re.sub(r'[^\u0915-\u0939\u0905-\u0914]','',s)   # only consonants+vowels: robust to OCR matra errors
def last(u): return (u['d'] or u['h'] or u['c'])
def run(txt,units,start):
  L=[l.rstrip() for l in open(txt).read().split('\n')];N=[nz(l) for l in L]
  def score(t,i):
    best=0
    for c in (N[i],N[i]+N[i+1] if i+1<len(N) else N[i]):
      if len(c)<4: continue
      best=max(best,difflib.SequenceMatcher(None,c[:len(t)+4],t,autojunk=False).ratio())
    return best
  pos=start;res=[]
  for u in units:
    best=(0,-1)
    for line in last(u)[:2]:
      t=nz(re.sub(r'\d','',line))
      if len(t)<6: continue
      for i in range(pos,min(len(L)-1,pos+1500)):
        r=score(t,i)
        if r>best[0]+.001: best=(r,i)
        if r>=.8: break
    r,i=best
    if r<.62: res.append([u['n'],round(r,2),-1]); continue
    res.append([u['n'],round(r,2),i]);pos=i+1
  # भरोसे-लायक न मिले दोहों को अगली इकाई की पहली पंक्ति से / बीच से भरना
  for k in range(len(res)):
    if res[k][2]!=-1: continue
    lo=max([x[2] for x in res[:k] if x[2]!=-1] or [start])
    hi=min([x[2] for x in res[k+1:] if x[2]!=-1] or [len(L)-2])
    nu=units[k+1] if k+1<len(units) else None; got=None
    if nu:
      t=nz(re.sub(r'\d','',(nu['c'] or nu['h'] or nu['d'])[0]))
      c=[(score(t,i),i) for i in range(lo+1,hi)]
      if c and max(c)[0]>.6: got=max(c)[1]-1
    res[k][2]=got if got else (lo+hi)//2
  return L,N,res
def segs(L,N,res,units,start):
  allm=set()
  for u in units:
    for x in u['c']+u['h']+u['d']: allm.add(nz(re.sub(r'\d','',x)))
  MG=[{m[k:k+3] for k in range(len(m)-2)} for m in allm]
  def ismool(l):
    s=nz(l)
    if len(s)<7: return False
    g={s[k:k+3] for k in range(len(s)-2)}
    return any(len(g&m)>=.5*min(len(g),len(m)) for m in MG)
  isarth=lambda l: re.match(r'^\s*[\.\|\-~\'"]*\s*([अआशभञ]्?र?्?[थध][ेंं]?|अर्थ|अर्य|श्रर्थ|अर्थं|अर्थ\S?|सूचना|सचना|सूवना|भाव|भावार्थ|सारांश|दूसरा\s*अर्थ|विशेष|सरलार्थ)\s*[-~—:=–_¬]',l)
  stop=lambda l: re.match(r'^\s*[\'"\.\|«*`1]*\s*((चौ|चो|दो|सो)\s*[०o0\.]|दोहा\s*[-~—]|सोरठा|छं[०\s]*[-~—]|छन्द\s*[-~—]|छंद\s*[-~—]|शब्दार्थ|शब्दाथ|शब्दा\S*\s*[-~—])',l)
  foot=lambda l: (re.match(r'^\s*([\d१-९#*$&%@|1lI]+)\s*\S{1,30}.{0,50}(--|—|-|=|~)',l) and not isarth(l))
  hdr=lambda l: re.search(r'रामायण\s*[।|]|विनायकी|विनायको|टीका\s*रि|^\s*\(\S{1,5}\)',l)
  def sc(t,i):
    c=N[i]+(N[i+1] if i+1<len(N) else '')
    return difflib.SequenceMatcher(None,c[:len(t)+4],t,autojunk=False).ratio() if len(N[i])>3 else 0
  out={};prev=start
  for k,(n,r,j) in enumerate(res):
    e=j+1;seen=False
    while e<len(L):
      if isarth(L[e]): seen=True
      elif seen and (stop(L[e]) or ismool(L[e])): break
      e+=1
    if k+1<len(res):
      nu=units[k+1];t=nz(re.sub(r'\d','',(nu['c'] or nu['h'] or nu['d'])[0]))
      lim=res[k+1][2]
      cand=[(sc(t,i),i) for i in range(j+1,lim)]
      if cand:
        b=max(cand)
        if b[0]>.5: e=b[1]
      e=min(e,lim)
    txt=[];mode=None;pm=None
    for x in range(prev,e):
      l=L[x]
      if isarth(l): mode='a';m=isarth(l);lab=m.group(1);body=l[m.end():].strip();txt.append('\n'+('' if re.match(r'^[अआशभञ]्?र?्?[थधय]',lab) else '['+lab+'] ')+body);continue
      if not l.strip(): continue
      if stop(l) or ismool(l): mode=None;continue
      if hdr(l):
        if mode=='f': mode=pm
        continue
      if foot(l):
        if mode!='f': pm=mode
        mode='f';continue
      if mode=='a': txt.append(l.strip())
    out[n]=dict(r=r,a=prev,b=e,t='\n'.join(p.strip() for p in ' '.join(txt).split('\n') if p.strip()))
    prev=e
  return out

if __name__=='__main__':
  SP=sys.argv[1]; o={}
  for k,f in [x for x in (('1','vkb/1.txt'),('3','vkb/3.txt'),('4','tika/vk4.txt')) if x[0] in sys.argv[2]]:
    units=[conv(u) for u in K[k][1:]]
    units=[u for u in units if u['d'] or u['h'] or u['c']]
    L,N,res=run(SP+'/'+f,units,0); o[k]=segs(L,N,res,units,0)
    print(k,len(res),[(n,r,i) for n,r,i in res])
  json.dump(o,open(SP+'/vkb/raw'+sys.argv[2]+'.json','w'),ensure_ascii=False,indent=0)
