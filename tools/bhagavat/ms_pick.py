# हर श्लोक की टीका: bm से मिली टीका को आधार मानकर अन्य प्रतियों में वही अंश ढूँढना, फिर सबसे साफ़ पाठ चुनना
import re, sys, json
sys.path.insert(0, '.')
SC = '/tmp/claude-0/s/678153769850/scratchpad/'
SRC = {'ns40': SC+'sd2/ns40.txt', 'ns50': SC+'sd2/ns50.txt', 'pp19': SC+'sd2/pp19.txt', 'kashi': SC+'sd/k.txt'}
D = '०१२३४५६७८९'
NUM = re.compile(r'[॥।|/]{1,2}\s*([०-९](?: ?[०-९]){0,2})(?:\s*[-–]\s*([०-९](?: ?[०-९]){0,2}))?\s*[॥।|/]{1,2}')
def toi(s): return int(''.join(str(D.index(c)) for c in s if c in D))
def norm(t): return re.sub(r'[ङञणनम]्(?=[क-ह])', lambda m: ' '*len(m[0]), t.replace('ं', ' '))
def skel(raw):
    S=[];P=[]
    for i,c in enumerate(norm(raw)):
        if '\u0915'<=c<='\u0939': S.append(c);P.append(i)
    return ''.join(S),P
def sk(t): return re.sub(r'[^\u0915-\u0939]','',norm(t))
def quality(t):
    if not t: return -1
    toks = t.split()
    bad = sum(1 for w in toks if re.search(r'[A-Za-z$£§@#%^*_=<>~`{}\[\]\\0-9?]', w))
    junk = sum(1 for w in toks if re.fullmatch(r'[\u0900-\u097f]{1,2}', w) and w not in ('च','वा','तु','हि','न','स','सः','यः','इति','अपि','एव','तत्','तं','तां','यत्','ते','मे','नः','वः','अत','अथ','इव','उत','नु','स्म','ह'))
    return 1 - (2*bad + junk) / max(1, len(toks))
def clean(t):
    t = re.sub(r'\n\s*\n+', '\n', t)
    out=[]
    for l in t.split('\n'):
        l=l.strip()
        if not l: continue
        if len(l) < 30 and not re.search(r'[।॥|]', l): continue
        out.append(l)
    t=' '.join(out); t=re.sub(r'([^\s])- ', r'\1', t); return re.sub(r'\s+',' ',t).strip()
class Src:
    def __init__(s, name, path):
        s.name=name; s.raw=open(path,encoding='utf-8').read(); s.S,s.P=skel(s.raw)
    def span(s, text, n, L=12):
        k = sk(text); hits=[]
        for st in range(0, max(1,len(k)-L+1), 3):
            w=k[st:st+L]
            if len(w)<L: break
            for m in re.finditer(re.escape(w), s.S): hits.append((s.P[m.start()], st))
        if len(hits) < 2: return None
        best = max(hits, key=lambda h: sum(1 for q in hits if abs(q[0]-h[0]) < 2500))
        cl = [h for h in hits if abs(h[0]-best[0]) < 2500]
        if len(cl) < max(2, 0.25*(len(k)//3)): return None
        a = min(h[0] for h in cl); b = max(h[0] for h in cl)
        # पीछे: पिछले अंक-चिह्न तक (300 अक्षर के भीतर)
        pre = s.raw[max(0,a-400):a]; pm = list(NUM.finditer(pre))
        a2 = a-len(pre)+pm[-1].end() if pm else a
        post = s.raw[b:b+500]
        for m in NUM.finditer(post):
            lo=toi(m[1]); hi=toi(m[2]) if m[2] else lo
            if lo<=n<=hi or abs(lo-n)<=1 or str(lo).replace('6','9')==str(n) or str(lo).replace('9','6')==str(n):
                return clean(s.raw[a2:b+m.end()]), len(cl)
        return None
