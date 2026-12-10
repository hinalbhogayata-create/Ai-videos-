import re,sys,html
sys.path.insert(0,sys.argv[3])
from iast2dev_lib import conv
src=open(sys.argv[1],encoding='utf-8').read()
body=html.unescape(src.split('# Text',1)[1])
END=re.compile(r'//\s*bhp_(\d\d\.\d\d\.\d\d\d)(\*?)\s*//(?:_\*)?')
SPK=re.compile(r'bhp_\d\d\.\d\d\.\d\d\d/\d+\s+')
UV=re.compile(r"^(.*?(?:uvāca|ūcuḥ|uvācatuḥ|ūcatuḥ|ūce|procuḥ|āha|ūcur))(?=\s|$)")
out=[];pos=0;n=0;nums=[]
for m in END.finditer(body):
    chunk=body[pos:m.start()];pos=m.end();num=m.group(1);star=m.group(2)
    spk=[]
    while True:
        s=SPK.search(chunk)
        if not s: break
        pre=chunk[:s.start()]; rest=chunk[s.end():]
        nl=rest.find('\n'); line=rest if nl<0 else rest[:nl]
        u=UV.match(line)
        if u and u.group(1).strip()!=line.strip():
            spk.append(u.group(1).strip()); chunk=pre+rest[u.end():]
        else:
            spk.append(line.strip()); chunk=pre+('' if nl<0 else rest[nl:])
    t=chunk.strip()
    if star:
        parts=[p.strip() for p in t.split('&')]
        dd=[]
        for p in parts:
            if not dd or dd[-1]!=p: dd.append(p)
        t='\n'.join(dd)
        t=re.sub(r'\s*\$\s*','\n',t); t=re.sub(r'\s*%\s*','\n',t)
        ls=[l for l in t.split('\n') if l.strip()]
        t='\n'.join(l+(' /' if i%2==1 and i<len(ls)-1 else '') for i,l in enumerate(ls))
    else:
        t='\n'.join(l.strip() for l in t.split('\n') if l.strip())
    dev=conv(t).replace(' ऽ','ऽ')
    rec=['['+num+']']
    for s in spk: rec.append('('+conv(s).replace(' ऽ','ऽ')+')')
    rec.append(dev+' ॥ '+num+' ॥')
    out.append('\n'.join(rec)); nums.append(num); n+=1
tail=body[pos:].strip()
open(sys.argv[2],'w',encoding='utf-8').write('\n\n'.join(out)+'\n')
print(n,'verses; tail:',repr(tail[:200]))
import collections
c=collections.Counter(x[:2] for x in nums);print(sorted(c.items()))
dup=[k for k,v in collections.Counter(nums).items() if v>1];print('dups',len(dup),dup[:10])
