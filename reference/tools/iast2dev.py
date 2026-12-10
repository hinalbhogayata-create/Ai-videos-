import re,sys,unicodedata
V={'a':('अ',''),'ā':('आ','ा'),'i':('इ','ि'),'ī':('ई','ी'),'u':('उ','ु'),'ū':('ऊ','ू'),'ṛ':('ऋ','ृ'),'ṝ':('ॠ','ॄ'),'ḷ':('ऌ','ॢ'),'e':('ए','े'),'ai':('ऐ','ै'),'o':('ओ','ो'),'au':('औ','ौ')}
C={'kh':'ख','gh':'घ','ch':'छ','jh':'झ','ṭh':'ठ','ḍh':'ढ','th':'थ','dh':'ध','ph':'फ','bh':'भ','k':'क','g':'ग','ṅ':'ङ','c':'च','j':'ज','ñ':'ञ','ṭ':'ट','ḍ':'ड','ṇ':'ण','t':'त','d':'द','n':'न','p':'प','b':'ब','m':'म','y':'य','r':'र','l':'ल','v':'व','ś':'श','ṣ':'ष','s':'स','h':'ह','ḻ':'ळ'}
O={'ṃ':'ं','ṁ':'ं','ḥ':'ः',"'":'ऽ','’':'ऽ','m̐':'ँ'}
D=str.maketrans('0123456789','०१२३४५६७८९')
keys=sorted(list(V)+list(C)+list(O),key=len,reverse=True)
pat=re.compile('|'.join(re.escape(k) for k in keys))
def conv(s):
    s=unicodedata.normalize('NFC',s.lower())
    s=s.replace('-','')  # GRETIL word-joining hyphens
    out=[];i=0;prevC=False
    while i<len(s):
        m=pat.match(s,i)
        if not m:
            if prevC: out.append('्');prevC=False
            out.append(s[i]);i+=1;continue
        t=m.group();i=m.end()
        if t in C:
            if prevC: out.append('्')
            out.append(C[t]);prevC=True
        elif t in V:
            out.append(V[t][1] if prevC else V[t][0]);prevC=False
        else:
            if prevC: out.append('्');prevC=False
            out.append(O[t])
    if prevC: out.append('्')
    r=''.join(out)
    r=r.replace(' // ',' ॥ ').replace('//','॥').replace(' / ',' । ').replace('/','।')
    return r
MK=re.compile(r'(bhp_\d\d\.\d\d\.\d\d\d\*?(?:/\d+)?)')
src=open(sys.argv[1],encoding='utf-8').read()
body=src.split('# Text',1)[1]
res=[]
for line in body.split('\n'):
    parts=MK.split(line)
    res.append(''.join(p if MK.fullmatch(p) else conv(p) for p in parts))
open(sys.argv[2],'w',encoding='utf-8').write('\n'.join(res).strip()+'\n')
