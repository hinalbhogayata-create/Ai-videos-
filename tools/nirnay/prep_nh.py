"""निर्णयसिन्धु — सेतु भाषाटीका (पं. ज्वालाप्रसाद मिश्र, खेमराज श्रीकृष्णदास, मुम्बई, सं. १९७० / ई. १९१३; सार्वजनिक)
archive.org hocr searchtext + pageindex → data/nh.json {id,n,a,ed,src,pg:[[leaf,'छपा पृष्ठ',text]],map:{ns leaf: nh leaf}}
map: निर्णयसागर संस्करण (ns) के हर पन्ने के संस्कृत पाठ को सेतु-संस्करण के पन्नों से शब्द-साम्य द्वारा क्रमिक (monotonic) मिलाकर।
Usage: prep_nh.py <dir with nh_hocr_searchtext.txt.gz, nh_hocr_pageindex.json.gz>"""
import gzip, json, re, sys, os, math
S = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__))
DG = str.maketrans('0123456789', '०१२३४५६७८९'); DV = str.maketrans('०१२३४५६७८९', '0123456789')
def cl(t):
    t = re.sub(r'-\s*\n\s*', '', t); t = re.sub(r'\s*\n\s*', ' ', t); return re.sub(r'[ \t]+', ' ', t).strip()
t = gzip.open(f'{S}/nh_hocr_searchtext.txt.gz', 'rt', encoding='utf-8').read()
pi = json.load(gzip.open(f'{S}/nh_hocr_pageindex.json.gz'))
pg = []
for i, (s0, s1, *_) in enumerate(pi):
    tx = cl(t[s0:s1])
    if len(re.findall('[\u0900-\u097f]', tx)) < 20: continue
    m = re.search(r'\(\s*([०-९0-9]{1,4})\s*\)', tx[:90])
    pg.append([i, m.group(1).translate(DV).translate(DG) if m else '', tx])
# ---- ns → nh मिलान ----
def words(s): return set(w for w in re.findall('[\u0900-\u097f]{4,}', s))
ns = json.load(open(f'{H}/data/ns.json', encoding='utf-8'))['pg']
A = [words(p[2]) for p in ns]; B = [words(p[2]) for p in pg]
def sim(a, b): return len(a & b) / math.sqrt(len(a) * len(b) + 1)
n, m = len(A), len(B); NEG = -1e9
best = [0.0] * m; back = []
for q in range(n):
    exp = q * m / n
    sc = [sim(A[q], B[j]) - .002 * abs(j - exp) for j in range(m)]
    run, arg, nb, bk = NEG, 0, [NEG] * m, [0] * m
    for j in range(m):
        if best[j] > run: run, arg = best[j], j
        nb[j] = run + sc[j]; bk[j] = arg
    back.append(bk); best = nb
j = max(range(m), key=lambda x: best[x]); asg = [0] * n
for q in range(n - 1, -1, -1): asg[q] = j; j = back[q][j]
MP = {str(ns[q][0]): pg[asg[q]][0] for q in range(n)}
low = [ns[q][0] for q in range(n) if sim(A[q], B[asg[q]]) < .12]
json.dump({'id': 'nh', 'n': 'निर्णयसिन्धुः — सेतु भाषाटीका', 'a': 'मूल: श्रीकमलाकरभट्ट · हिन्दी टीका: पं. ज्वालाप्रसाद मिश्र',
           'ed': 'खेमराज श्रीकृष्णदास, श्रीवेङ्कटेश्वर प्रेस, मुम्बई (ई. १९१३)', 'src': 'ia:YuUu_nirnay-sindhu-of-shri-kamalakar-bhatta-with-setu-hindi-commentary-by-shri-pt.-jw',
           'pg': pg, 'map': MP}, open(f'{H}/data/nh.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('nh pages', len(pg), 'mapped', len(MP), 'weak', len(low), low[:20])
