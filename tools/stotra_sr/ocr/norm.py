import re,sys
D='०१२३४५६७८९'
FIX=[('‌',''),('ड्ध्रि','ङ्घ्रि'),('ड्घ्रि','ङ्घ्रि'),('पड्डज','पङ्कज'),('भेरव','भैरव'),('रत्र','रत्न'),('लिडुं','लिङ्गं'),('लिङ्रं','लिङ्गं'),('लिङ्कं','लिङ्गं'),('अड्ट','अट्ट'),('द्वार पूजित','द्वारा पूजित'),('णोंद्वार ','णोंद्वारा '),('पुष्घों','पुष्पों'),('आठौं','आठों'),('को सिद्धियाँ','की सिद्धियाँ'),('सूर्योके','सूर्योंके'),('भक्तोके','भक्तोंके'),('रलाकर','रत्नाकर'),('  ',' ')]
def fx(s):
    for a,b in FIX:s=s.replace(a,b)
    return s.strip(' .|')
o=[];n=0
for l in open(sys.argv[1],encoding='utf-8').read().split('\n'):
    if l=='@':n+=1;o.append('@');continue
    if l.startswith('#'):o.append(l);continue
    if l.startswith('='):o+=['=',fx(l[1:])+f' ॥ {"".join(D[int(c)] for c in str(n))} ॥'];continue
    if l.strip():o.append(fx(l))
# verse number on last shloka line
r=[];i=0
while i<len(o):
    r.append(o[i]);i+=1
out=[]
cur=0
for j,l in enumerate(r):
    if l=='@':cur+=1
    nxt=r[j+1] if j+1<len(r) else '@'
    if l not in('@','=') and not l.startswith('#') and nxt in('=','@','#end') and '॥' not in l:
        l=l.rstrip('।')+f' ॥ {"".join(D[int(c)] for c in str(cur))} ॥'
    out.append(l)
open(sys.argv[2],'w',encoding='utf-8').write('\n'.join(out)+'\n')
