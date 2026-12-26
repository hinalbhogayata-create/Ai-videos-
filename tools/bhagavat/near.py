# दिए श्लोक के आसपास (पुस्तक में) उसी अंक पर समाप्त होने वाली टीका दिखाना
import re, sys
sys.path.insert(0,'.')
exec(open('verify2.py').read().split('R=refs(); bad=0')[0].replace('from sd_data import SD',''))
R=refs()
T=raw
def clean(t): return re.sub(r'[A-Za-z$£¢§&@#%^*_=<>~`{}\[\]\\]+','…',re.sub(r'\s+',' ',t))
def show(ref,W=9000):
    key=tuple(map(int,ref.split('.'))); n=key[2]
    vh=find_all(R[key]['t'],12)
    if not vh: print('##',ref,'verse not found'); return
    vp=max(set(vh),key=lambda p:sum(1 for q in vh if abs(q-p)<2000))
    alt={n, int(str(n).replace('6','9')), int(str(n).replace('9','6'))}
    print('##',ref,'@',vp)
    for m in re.finditer(r'॥\s*([०-९]{1,3})\s*[॥|]?',T[vp-W:vp+W]):
        v=int(''.join(str(D.index(c)) for c in m[1]))
        if v not in alt: continue
        a=vp-W+m.start(); seg=T[max(0,a-1400):a]
        # पिछले "॥ अंक ॥" के बाद से
        pm=list(re.finditer(r'॥\s*[०-९]{1,3}\s*॥?',seg)); seg=seg[pm[-1].end():] if pm else seg
        c=clean(seg)
        if c.count('।')+c.count('|')<1: continue
        print('  [%+d]'%(a-vp), c.strip()[-900:])
for r in sys.argv[1:]: show(r)
