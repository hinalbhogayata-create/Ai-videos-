"""OCR (Gita Press) से श्लोक + हिन्दी अनुवाद अलग कर txt मसौदा; उसके बाद हाथ से OCR-दोष सुधारे जाते हैं"""
import re,sys
f,a,b,out,title,src=sys.argv[1:7]
L=open(f,encoding='utf-8').read().split('\n')[int(a)-1:int(b)]
HI=re.compile(r'(^|\s)(है|हैं|के|की|को|में|से|और|जो|वह|वे|करते|करता|करनेवाले|वाले|हुए|होता|होते|आप|आपको|मैं|तथा|उस|इस|जिन|कर|द्वारा|लिये|था|थे|भी|तो|नहीं|ही)(\s|$|[,;।)])')
D='०१२३४५६७८९'
def num(s):return ''.join(str(D.index(c)) if c in D else c for c in s)
sa,hi=[],[]
mode='sa'
for l in L:
    l=l.strip()
    if re.search(r'\*.*\*',l):mode='sa';continue
    if not l or re.search(r'^[\WA-Za-z0-9 ]*$',l) or len(re.findall(r'[\u0900-\u097F]',l))<5:continue
    if mode=='sa' and (HI.search(l) or re.search(r'ों|ें|ँ|[a-z]|का\s|एवं',l) or l.startswith(('(','“','"'))):mode='hi'
    (hi if mode=='hi' else sa).append(l)
def split(ls,need=False):
    t='\n'.join(ls);r={}
    for m in re.finditer(r'(.*?)॥\s*([०-९0-9]+)\s*॥',t,re.S):
        n=int(num(m.group(2)))
        if need and not re.search(r'ों|ें|है|हैं',m.group(1)):continue
        r.setdefault(n,m.group(1).strip())
    return r
S,H=split(sa),split(hi,True)
import json,os
if os.environ.get('SAJ'):S={int(k):v for k,v in json.load(open(os.environ['SAJ'])).items()}
o=[f'#t {title}',f'#src {src}']
for n in sorted(S):
    o.append('@');o+= [x.strip() for x in S[n].split('\n') if x.strip()]
    if n in H:o.append('='+' '.join(H[n].split()))
    o[-1]
o.append('#end')
open(out,'w',encoding='utf-8').write('\n'.join(o)+'\n')
print(out,len(S),len(H),sorted(set(S)^set(H)))
