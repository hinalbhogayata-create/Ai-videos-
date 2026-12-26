# परीक्षण: दो टीकाएँ जानबूझकर बदलकर देखना कि जाँच पकड़ती है या नहीं
import sys,io,contextlib,random
sys.path.insert(0,'.')
import sd_data
S=sd_data.SD; keys=list(S); random.seed(int(sys.argv[1])); N=int(sys.argv[2]); miss=one=0
src=open('verify2.py').read().replace('from sd_data import SD','SD=sd_data.SD')
for t in range(N):
    a,b=random.sample(keys,2); S[a],S[b]=S[b],S[a]
    f=io.StringIO()
    with contextlib.redirect_stdout(f): exec(src,{'sd_data':sd_data,'__name__':'x'})
    bads={l.split()[1] for l in f.getvalue().splitlines() if l.startswith('BAD')}
    if not bads&{a,b}: miss+=1; print('पूरी तरह छूटा',a,b,flush=True)
    elif not {a,b}<=bads: one+=1; print('एक पकड़ा',a,b,flush=True)
    S[a],S[b]=S[b],S[a]
print(N,'परीक्षण | पूरी तरह छूटे:',miss,'| केवल एक पकड़ा:',one)
