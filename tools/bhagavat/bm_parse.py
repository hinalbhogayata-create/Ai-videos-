# दूसरा स्रोत: "श्रीमद्भागवत महापुराण — श्रीधराचार्य कृत भावार्थदीपिका, शिवप्रसाद द्विवेदी कृत भावप्रकाशिका हिन्दी व्याख्या"
# संरचना: श्लोक → अन्वयः → अनुवाद → भावार्थ दीपिका (संस्कृत टीका) → भाव प्रकाशिका (टीका का हिन्दी अर्थ)
import re, sys, bisect
sys.path.insert(0, '.')
from refs import refs
BM = '/tmp/claude-0/s/678153769850/scratchpad/sd2/bm.txt'
D = '०१२३४५६७८९'
def sk(t): return re.sub(r'[^\u0915-\u0939]', '', re.sub(r'[ङञणनम]्(?=[क-ह])', '', t.replace('ं','')))
raw = open(BM, encoding='utf-8').read()
# कंकाल + स्थान-नक्शा
S = []; P = []
for i, c in enumerate(re.sub(r'[ङञणनम]्(?=[क-ह])', lambda m: ' '*len(m[0]), raw)):
    if '\u0915' <= c <= '\u0939': S.append(c); P.append(i)
S = ''.join(S)
BD = [m.start() for m in re.finditer(r'[भध]ावार्थ\s*दी\s*पिका', raw)]
BP = [m.start() for m in re.finditer(r'भाव\s*प्रका\s*शि\S*', raw)]
NUM = re.compile(r'[॥।|]{1,2}\s*[1lI]?\s*([०-९](?: ?[०-९]){0,2})(?:\s*[-–]\s*([०-९](?: ?[०-९]){0,2}))?\s*[॥।|]{1,2}')
def toi(s): return int(''.join(str(D.index(c)) for c in s if c in D))
def clean(t):
    out = []
    for l in t.split('\n'):
        l = l.strip()
        if not l: continue
        if len(l) < 30 and not re.search(r'[।॥]', l): continue   # पन्ने का शीर्षक/अंक
        out.append(l)
    t = ' '.join(out)
    t = re.sub(r'([^\s])- ', r'\1', t)          # पंक्ति-अन्त का योजक
    t = re.sub(r'\s+', ' ', t).strip()
    return t
def unit(j):
    """j-वाँ भावप्रकाशिका खण्ड: उसके ठीक पहले की संस्कृत टीका + उसका हिन्दी"""
    b = BP[j]
    m0 = re.match(r'भाव\s*प्रका\s*शि\S*', raw[b:]); hb = b + (m0.end() if m0 else 0)
    hx = raw[hb:hb+6000]; mh = NUM.search(hx)
    h = hx[:mh.end()] if mh else ''
    w0 = max(b-6000, BP[j-1] if j else 0)
    win = raw[w0:b]
    ms = list(NUM.finditer(win))
    if not ms: return None
    se = ms[-1]
    st = ms[-2].end() if len(ms) > 1 else 0
    s = win[st:se.end()]
    # शुरुआत का शीर्षक हटाएँ ("भावार्थ दीपिका" या बिगड़ा रूप)
    s = re.sub(r'^\s*(?:[^\n]{0,40}\n)?\s*भावार्थ\s*दी\s*पिका', '', s)
    lo = toi(se[1]); hi = toi(se[2]) if se[2] else lo
    hm = list(NUM.finditer(h))
    hr = None
    if hm: hr = (toi(hm[-1][1]), toi(hm[-1][2]) if hm[-1][2] else toi(hm[-1][1]))
    bad = ('अनुवाद' in s) or ('अन्वयः' in s)
    return clean(s), clean(h), (lo, hi), hr, bad
AV = re.compile(r'अन्[वय]य\s*[:ः]\s*[-–—_¬]|अन्वयः\s*[-–—]|अनु[वब]ाद\s*[-–—_]')
def unit_bd(j, n=None):
    """j-वाँ भावार्थदीपिका शीर्षक: संस्कृत (भावप्रकाशिका तक; भीतर कई श्लोकों के अंक हो सकते हैं), फिर हिन्दी"""
    a = BD[j]
    m0 = re.match(r'[भध]ावार्थ\s*दी\s*पिका\s*[-–—]*', raw[a:]); sb = a + m0.end()
    sx = raw[sb:sb+7000]
    mb = re.search(r'भाव\s*प्रका\s*शि\S*', sx)
    av = AV.search(sx)
    if mb and av and av.start() < mb.start(): mb = None
    nx = len(sx)
    nb = re.search(r'[भध]ावार्थ\s*दी\s*पिका', sx)
    if nb: nx = nb.start()
    stop = min(mb.start() if mb else nx, nx)
    full = sx[:stop]
    segs = []; last = 0
    for m in NUM.finditer(full):
        seg = full[last:m.end()]
        if AV.search(seg): break
        if len(re.findall(r'(?<![\u0900-\u097f])(है|हैं|के|में|की|को|से)(?![\u0900-\u097f])', seg)) >= max(3, 0.05*len(seg.split())): break
        lo = toi(m[1]); hi = toi(m[2]) if m[2] else lo
        segs.append((seg, (lo, hi))); last = m.end()
        if re.fullmatch(r'\s*[-–—]*\s*नह[ीि]ं?\s*ह[ैे]ं?\s*[।॥|\s०-९1-]*', seg): break
        if not mb and not re.search(r'[।॥]\s*$', seg): break
    if not segs and mb and not AV.search(full) and len(full.strip()) > 20:
        hs0 = sx[mb.end():]; mh0 = NUM.search(hs0)
        if mh0:
            lo0 = toi(mh0[1]); hi0 = toi(mh0[2]) if mh0[2] else lo0
            segs = [(full.rstrip() + ' …', (lo0, hi0))]
    if not segs: return None
    pick = segs[0]
    if n is not None:
        for sg in segs:
            if sg[1][0] <= n <= sg[1][1]: pick = sg; break
    s, (lo, hi) = pick
    h = ''
    if not mb:
        hs = sx[last:]; mh = NUM.search(hs)
        if mh and not AV.search(hs[:mh.end()]) and re.search(r'(?<![\u0900-\u097f])(है|हैं|के|में)(?![\u0900-\u097f])', hs[:mh.end()]): h = hs[:mh.end()]
    if mb:
        hs = sx[mb.end():]; mh = NUM.search(hs)
        h = hs[:mh.end()] if mh else ''
        if AV.search(h): h = ''
        if len(segs) > 1:                   # संयुक्त हिन्दी — पूरा लें (सभी श्लोकों का)
            mm = [m for m in NUM.finditer(hs[:8000])]
            h = hs[:mm[0].end()] if mm else ''
    none = bool(re.fullmatch(r'\s*[-–—]*\s*नहीं\s*हैं?\s*[।॥|\s०-९-]*', s))
    return clean(s), clean(h), (lo, hi), none
def find_verse(t, L=12, lo=0, hi=10**9):
    k = sk(t); hits = []
    for st in range(0, max(1, len(k)-L+1), 4):
        w = k[st:st+L]
        if len(w) < L: break
        for m in re.finditer(re.escape(w), S):
            if lo <= P[m.start()] <= hi: hits.append(P[m.start()])
    if not hits: return None, 0
    best = max(hits, key=lambda p: sum(1 for q in hits if abs(q-p) < 1500))
    global LAST_END
    LAST_END = max(q for q in hits if abs(q-best) < 1500)
    return best, sum(1 for q in hits if abs(q-best) < 1500)
def get(key, R, lo=0, hi=10**9, L=12):
    n = key[2]
    vp, sc = find_verse(R[key]['t'], L, lo, hi)
    if vp is None: return None
    # इस प्रति में श्लोक के अंत में छपा अंक (गीताप्रेस से भिन्न हो सकता है)
    bn = None
    mm = NUM.search(raw[LAST_END:LAST_END+260])
    if mm:
        b0 = toi(mm[1]); b1 = toi(mm[2]) if mm[2] else b0
        if abs(b1-n) <= 3: bn = b1
    site_n = n
    if bn is not None: n = bn
    ok = lambda r: r and r[0] <= n <= r[1] and r[1]-r[0] <= 6
    cand = []
    i = bisect.bisect_left(BD, vp - 3000)
    for j in range(i, min(i+14, len(BD))):
        if BD[j] - vp > 20000: break
        u = unit_bd(j, n)
        if u and ok(u[2]):
            cand.append((0 if BD[j] >= vp else 1, abs(BD[j]-vp), 'bd', u[0], u[1], u[2], u[3]))
    i = bisect.bisect_left(BP, vp - 3000)
    for j in range(i, min(i+14, len(BP))):
        if BP[j] - vp > 20000: break
        u = unit(j)
        if not u: continue
        s, h, rng, hr, bad = u
        if (ok(rng) or ok(hr)) and not bad:
            cand.append((0 if BP[j] >= vp else 1, abs(BP[j]-vp)+50, 'bp', s, h, rng if ok(rng) else hr, False))
    if cand:
        c = min(cand)
        return {'bn': n, 'site_n': site_n, 'intro': bool(key[2] <= 3 and re.search(r'अध्याय', (c[4] or '')[:60])), 's': c[3], 'h': '' if c[6] else c[4], 'rng': c[5], 'vp': vp, 'via': c[2], 'none': c[6], 'sc': sc, 'n_cand': len(cand)}
    return {'miss': True, 'vp': vp, 'sc': sc}
if __name__ == '__main__':
    R = refs()
    for a in sys.argv[1:]:
        key = tuple(map(int, a.split('.'))); r = get(key, R)
        print('##', a, {k: v for k, v in (r or {}).items() if k not in ('s','h')})
        if r and 's' in r: print('  S:', r['s'][:600]); print('  H:', r['h'][:400])
