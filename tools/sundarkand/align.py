"""मूल चौपाई ↔ विनायकी टीका के वाक्यों का क्रमिक मिलान (block alignment)."""
import re, json, math
SPECIAL = ('सूचना', 'दूसरा अर्थ', 'तीसरा अर्थ', 'सारांश', 'सरलार्थ', 'भावार्थ')
SYN = [(r'रामचन्द्र|रामचंद्र|रघुपति|रघुबीर|रघुवीर|रघुनाथ|रघुनायक|रघुराई|रघुराज|खरारि|कृपासिंधु|करुनानिधान|रामहि|रामु|राम|प्रभु|स्वामी|नाथ', ' RAMA '),
       (r'हनुमान्|हनुमान|हनूमान|हनुमंत|हनुमंता|पवनसुत|पवनतनय|पवनकुमार|मारुत|महावीर|कपि|बानर|वानर|बंदर|मर्कट', ' KAPI '),
       (r'सीता|सीतहि|सिय|जानकी|बैदेही|वैदेही|जनकसुता|मैथिली', ' SITA '),
       (r'रावण|रावन|दसानन|दसकंधर|दसमुख|लंकेस|लंकापति', ' RAVN '), (r'लंका|लंक', ' LNKA '),
       (r'समुद्र|सिंधु|जलनिधि|सागर|बारिधि|जलधि|उदधि|पयोधि', ' SAMU '), (r'विभीषण|बिभीषन', ' VIBH '),
       (r'सुग्रीव|कपिपति|कपीस', ' SUGR '), (r'राक्षस|निसिचर|निशाचर|राछस|दनुज|असुर', ' RAKS '),
       (r'लक्ष्मण|लछिमन|लखन', ' LAKS '), (r'अंगद', ' ANGD '), (r'जाम्बवंत|जामवंत|जाम्बवान', ' JAMB ')]
def canon(s):
    for a, b in SYN: s = re.sub(a, b, s)
    return s
def skel(s):
    s = canon(s)
    s = re.sub(r'[\u093e-\u094d\u0901-\u0903\u093c\u0962\u0963]', '', s)  # मात्राएँ हटाएँ
    for a, b in [('व', 'ब'), ('श', 'स'), ('ष', 'स'), ('ण', 'न'), ('य', 'ज'), ('ऋ', 'र'), ('क्ष', 'छ'), ('ड़', 'र'), ('ढ़', 'र')]:
        s = s.replace(a, b)
    return re.sub(r'[^\u0900-\u097fA-Z ]', ' ', s)
STOP = set('क ह न स त म ज र ब प द ल'.split())
def grams(s):
    sk = skel(s); g = set(re.findall(r'[A-Z]{4}', sk))
    w = [x for x in re.sub(r'[A-Z]{4}', ' ', sk).split() if len(x) >= 2]
    for x in w:
        g |= {x[i:i+2] for i in range(len(x)-1)}
        if len(x) >= 3: g.add(x[:3])
    return g
def sents(p):
    out = re.findall(r'[^।?!]+[।?!]*', p)
    out = [x.strip() for x in out if x.strip()]
    # बहुत छोटे टुकड़े पिछले में मिलाएँ
    r = []; carry = ''
    for x in out:
        L = len(re.sub(r'[^\u0900-\u097f]', '', x))
        if x.endswith('!') and L < 28: carry += x + ' '; continue   # सम्बोधन → अगले वाक्य के साथ
        x = carry + x; carry = ''
        if r and L < 10: r[-1] += ' ' + x
        else: r.append(x)
    if carry: r.append(carry.strip()) if not r else r.__setitem__(-1, r[-1] + ' ' + carry.strip())
    return r
def items(u):
    it = [('c', k, [l]) for k, l in enumerate(u['c'])]
    h = u.get('h', [])
    for k in range(0, len(h), 2): it.append(('h', k // 2, h[k:k+2]))
    if u['d']: it.append(('d', 0, u['d']))
    return it
def sim(A, B):
    if not A or not B: return 0
    return len(A & B) / math.sqrt(len(A) * len(B))
def align(u, paras):
    it = items(u); IG = [grams(' '.join(x[2])) for x in it]
    S = []  # (text, para_idx, is_para_end)
    notes = {}  # sentence index -> special notes after it
    for pi, p in enumerate(paras):
        if p.startswith(SPECIAL):
            if S: notes.setdefault(len(S) - 1, []).append(p)
            continue
        ss = sents(p)
        for j, x in enumerate(ss): S.append((x, pi, j == len(ss) - 1))
    SG = [grams(x[0]) for x in S]
    N, M = len(it), len(S)
    if M == 0: return [[0, N - 1, [], [], 0, 0]]
    NEG = -1e9; EMPTY = 0.0; TH = 0.13
    best = [[NEG] * (M + 1) for _ in range(N + 1)]; bk = [[None] * (M + 1) for _ in range(N + 1)]
    best[0][0] = 0
    for i in range(N + 1):
        for j in range(M + 1):
            if best[i][j] == NEG: continue
            if i < N and best[i][j] - EMPTY > best[i+1][j]:   # टीका-वाक्य रहित चौपाई
                best[i+1][j] = best[i][j] - EMPTY; bk[i+1][j] = (i, j)
            for di in range(1, 4):
                for dj in range(1, 5):
                    a, b = i + di, j + dj
                    if a > N or b > M: continue
                    Ig = set().union(*IG[i:a]); Sg = set().union(*SG[j:b])
                    sc = sum(sim(IG[k], Sg) - TH for k in range(i, a)) + sum(sim(SG[k], Ig) - TH for k in range(j, b))
                    sc = sc + (0.06 if S[b-1][2] else 0) - 0.03
                    if best[i][j] + sc > best[a][b]:
                        best[a][b] = best[i][j] + sc; bk[a][b] = (i, j)
    if best[N][M] == NEG: return [[0, N - 1, [x[0] for x in S], sum(notes.values(), []), 0, M]]
    blocks = []; a, b = N, M
    while (a, b) != (0, 0):
        i, j = bk[a][b]
        nt = sum([notes.get(k, []) for k in range(j, b)], [])
        blocks.append([i, a - 1, [x[0] for x in S[j:b]], nt, j, b]); a, b = i, j
    return blocks[::-1]
def score(it_lines, ss):
    return sim(grams(' '.join(it_lines)), grams(' '.join(ss)))
