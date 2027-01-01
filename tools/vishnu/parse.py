"""विष्णुपुराण (आलोचनात्मक संस्करण, M. M. Pathak, Oriental Institute, Vadodara 1997-99; GRETIL e-text, input Peter Schreiner)
TEI-XML (IAST) → देवनागरी JSON। केवल मुख्य पाठ (xml:id में * या @ वाले प्रक्षेप/परिशिष्ट छोड़े)।
उपयोग: parse.py <sa_viSNupurANa-crit.xml> <out.json>"""
import sys, re, json, html
V = [('ai','ऐ','ै'),('au','औ','ौ'),('ā','आ','ा'),('ī','ई','ी'),('ū','ऊ','ू'),('ṝ','ॠ','ॄ'),('ṛ','ऋ','ृ'),('ḹ','ॡ','ॣ'),('ḷ','ऌ','ॢ'),
     ('a','अ',''),('i','इ','ि'),('u','उ','ु'),('e','ए','े'),('o','ओ','ो')]
C = [('kh','ख'),('gh','घ'),('ch','छ'),('jh','झ'),('ṭh','ठ'),('ḍh','ढ'),('th','थ'),('dh','ध'),('ph','फ'),('bh','भ'),
     ('k','क'),('g','ग'),('ṅ','ङ'),('c','च'),('j','ज'),('ñ','ञ'),('ṭ','ट'),('ḍ','ड'),('ṇ','ण'),('t','त'),('d','द'),('n','न'),
     ('p','प'),('b','ब'),('m','म'),('y','य'),('r','र'),('l','ल'),('v','व'),('ś','श'),('ṣ','ष'),('s','स'),('h','ह')]
VOW = {a for a, _, _ in V}; CON = {a for a, _ in C}
def tr(s):
    o = []; i = 0; pc = False  # pc: पिछला व्यंजन (हलन्त लंबित)
    while i < len(s):
        for a, ind, mat in V:
            if s.startswith(a, i):
                o.append(mat if pc else ind); pc = False; i += len(a); break
        else:
            for a, d in C:
                if s.startswith(a, i):
                    if pc: o.append('्')
                    o.append(d); pc = True; i += len(a); break
            else:
                if pc: o.append('्'); pc = False
                ch = s[i]; i += 1
                o.append({'ṃ': 'ं', 'ḥ': 'ः', "'": 'ऽ', '|': '।'}.get(ch, ch))
    if pc: o.append('्')
    return ''.join(o)
def ends_cons(w):
    w = w.rstrip()
    return any(w.endswith(c) for c in CON) and not any(w.endswith(v) for v in VOW if len(v) == 2 and v in ('ai', 'au')) and not w.endswith(('a','ā','i','ī','u','ū','e','o','ṛ','ṝ','ṃ','ḥ'))
# चिह्न-सम्बन्धी सुधार (टैग हटाने के बाद के पाठ पर; हर एक मूल XML में देखकर)
FIX2 = [('śānta (a)śāntaiḥ', 'śāntāśāntaiḥ'), ('mahārambhāy(a) (u)dyatāṃs', 'mahārambhāyodyatāṃs'), ('sarvavijñāna, ,mayam', 'sarvavijñānamayam'),
        ('kāṅks.iṇām', 'kāṅkṣiṇām'), ('yajñāñ \\jñāna', 'yajñāñ jñāna'), ('prāvṛḍ _vyatītā', 'prāvṛḍ vyatītā'), ('ṛṣ.iṇā', 'ṛṣiṇā'),
        ('daśātmajā V putrā', 'daśātmajā')]
USED = {a: 0 for a, _ in FIX2}
def join(p):
    p = html.unescape(re.sub(r'<[^>]+>', '', p))
    p = re.sub(r'\s+', ' ', p)
    for a, b in FIX2:
        if a in p: USED[a] += p.count(a); p = p.replace(a, b)
    p = re.sub(r'\s*/+\s*', ' ', p).replace('-', '')
    toks = p.split(); out = ''
    for t in toks:
        if out and (ends_cons(out) or t.startswith("'")): out += t
        else: out += (' ' if out else '') + t
    return tr(out)
def dig(n): return ''.join('०१२३४५६७८९'[int(c)] for c in str(n))
X = open(sys.argv[1], encoding='utf-8').read(); X = X[X.find('<body'):]
X = re.sub(r'<note>.*?</note>', '', X, flags=re.S)
# e-text की गिनी-चुनी टंकण/चिह्न-त्रुटियाँ (हर एक मूल XML में देखकर; 'V' = संपादक का पाठान्तर-चिह्न, पहला पाठ रखा)
FIX = [("yad'ilāya", 'yad ailāya'), ("kenāpy'pahriyate", 'kenāpy apahriyate'), ("ākarṇya'kāśe", 'ākarṇyākāśe'),
       ("karṇākarṇy'kathayat", 'karṇākarṇy akathayat'), ("tasyāpy'nu", 'tasyāpy anu'), 
       ('āgatān devān V devān āgatān ṛtvija', 'āgatān devān ṛtvija'), ('upayāmīty V iti ākarṇya', 'upayāmīty ākarṇya'),
       ('praṇipatyāha V vyājahāra', 'praṇipatyāha')]
for a, b in FIX:
    assert X.count(a) == 1, a
    X = X.replace(a, b)
A = []; cur = None; sp = None; idx = {}
for m in re.finditer(r'<milestone unit="speaker" n="([^"]*)"/>|<lg xml:id="([^"]+)">(.*?)</lg>|<p xml:id="([^"]+)">(.*?)</p>|<trailer>(.*?)</trailer>', X, re.S):
    if m.group(1) is not None:
        sp = join(m.group(1).rstrip(':').strip()); continue
    if m.group(6) is not None:
        if cur is not None and 'end' not in cur: cur['end'] = join(m.group(6).replace('[[', '').replace(']]', '')).strip()
        continue
    rid = m.group(2) or m.group(4)
    if re.search(r'\*\d|@', rid): continue   # प्रक्षेप/परिशिष्ट; '36*' जैसे तारांकित मूल श्लोक रखे
    ref = re.match(r'ViP_(\d),(\d+)\.(\d+)', rid); assert ref, rid
    an, cn, vn = int(ref.group(1)), int(ref.group(2)), int(ref.group(3))
    if (an, cn) not in idx:
        if not A or A[-1]['n'] != an: A.append({'n': an, 'ch': []})
        assert A[-1]['n'] == an and (not A[-1]['ch'] or A[-1]['ch'][-1]['n'] == cn - 1), rid
        cur = {'n': cn, 'b': []}; A[-1]['ch'].append(cur); idx[(an, cn)] = cur
    ch = idx[(an, cn)]; assert ch is cur, rid
    if m.group(3) is not None:
        lines = [join(' '.join(re.findall(r'<seg[^>]*>(.*?)</seg>', l, re.S)) if '<seg' in l else re.sub(r'\s*\|\|?\s*$', '', l.strip())) for l in re.findall(r'<l>(.*?)</l>', m.group(3), re.S)]
        t = [x for x in lines if x]
        if not t: continue
        t = [x + ' ।' for x in t[:-1]] + [t[-1] + ' ॥' + dig(vn) + '॥']; kind = 'v'
    else:
        body = re.sub(r'\s*\|\|?\s*$', '', m.group(5).strip())
        t = [join(body).replace(' | ', ' । ') + ' ॥' + dig(vn) + '॥']; kind = 'p'
    blk = {'k': kind, 'n': vn, 't': t}
    if sp: blk['sp'] = sp; sp = None
    ch['b'].append(blk)
# अर्ध-श्लोक (ab/cd) — संख्या केवल अन्तिम भाग पर
for a in A:
    for c in a['ch']:
        for i, b in enumerate(c['b'][:-1]):
            if c['b'][i + 1]['n'] == b['n']:
                b['t'][-1] = re.sub(r' ॥[०-९]+॥$', ' ।', b['t'][-1]); b['half'] = 1
assert all(v == 1 for v in USED.values()), USED
bad = [(a['n'], c['n'], b['n'], t) for a in A for c in a['ch'] for b in c['b'] for t in b['t'] if re.search(r'[^\u0900-\u097F ]', t)]
for x in bad: print('CHECK', x)
json.dump(A, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('anshas', len(A), 'adhyay', sum(len(a['ch']) for a in A), 'blocks', sum(len(c['b']) for a in A for c in a['ch']))
