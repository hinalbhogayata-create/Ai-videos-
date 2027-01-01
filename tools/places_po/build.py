"""भारत डाक — All India Pincode Directory (भारत सरकार, data.gov.in, OGD) → kundli/js/places-po.js
उपयोग: python3 -I build.py <pincodes.csv> <site-dir>
सत्यापन: भारत-सीमा, ज़िला-माध्यिका से >0.9° दूर निर्देशांक अस्वीकार; अनुपलब्ध हो तो उसी पिनकोड के वैध डाकघरों की माध्यिका; फिर भी न मिले तो छोड़ें।"""
import csv, sys, re, json, os, statistics as st
from collections import defaultdict
src, site = sys.argv[1], sys.argv[2]
pj = os.path.join(site, 'kundli/js/places-in.js'); s = open(pj, encoding='utf-8').read()
STATES = json.loads(re.search(r'window\.IN_STATES=(\[.*?\]);', s, re.S).group(1))
norm = lambda x: re.sub(r'[^a-z]', '', x.lower().replace('&', 'and'))
SI = {norm(e): i for i, (e, h) in enumerate(STATES)}
ALIAS = {'thedadraandnagarhavelianddamananddiu': 'dadraandnagarhavelianddamananddiu', 'nctofdelhi': 'delhi', 'dadraandnagarhavelianddamananddiu': 'dadraandnagarhavelianddamananddiu', 'pondicherry': 'puducherry', 'chattisgarh': 'chhattisgarh', 'orissa': 'odisha', 'jammuandkashmir': 'jammuandkashmir'}
def sidx(n):
    k = norm(n); k = ALIAS.get(k, k)
    if k in SI: return SI[k]
    for kk, i in SI.items():
        if kk.startswith(k[:8]) or k.startswith(kk[:8]): return i
    return -1
SUF = re.compile(r'\s*\b(B\.?\s?O|S\.?\s?O|H\.?\s?O|G\.?P\.?O|BO|SO|HO|GPO|B\.O\.|S\.O\.|H\.O\.)\.?\s*$', re.I)
def clean(n):
    n = SUF.sub('', n.strip()); n = re.sub(r'\s+', ' ', n).strip(' .-')
    return ' '.join(w if (w.isupper() and len(w) <= 3 and w not in ('THE',)) else w[:1].upper() + w[1:].lower() for w in n.split(' ')) if n.isupper() or n.islower() else n
rows = []
for r in csv.DictReader(open(src, encoding='utf-8', errors='replace')):
    try: la, lo = float(r['latitude']), float(r['longitude'])
    except (ValueError, TypeError): la = lo = None
    if la is not None and not (6 <= la <= 37.6 and 68 <= lo <= 97.6): la = lo = None
    rows.append([clean(r['officename']), r['pincode'].strip(), r['district'].strip().title(), r['statename'].strip(), la, lo])
dd = defaultdict(list)
for x in rows:
    if x[4] is not None: dd[(x[3], x[2])].append((x[4], x[5]))
dmed = {k: (st.median(a for a, b in v), st.median(b for a, b in v)) for k, v in dd.items()}
bad = 0
for x in rows:
    if x[4] is None: continue
    m = dmed[(x[3], x[2])]
    if abs(x[4] - m[0]) > .9 or abs(x[5] - m[1]) > .9: x[4] = x[5] = None; bad += 1
pp = defaultdict(list)
for x in rows:
    if x[4] is not None: pp[x[1]].append((x[4], x[5]))
fill = skip = 0
for x in rows:
    if x[4] is None:
        v = pp.get(x[1])
        if v: x[4], x[5] = st.median(a for a, b in v), st.median(b for a, b in v); fill += 1
        else: skip += 1
DL, DI, out, seen, nost = [], {}, [], set(), set()
for n, pin, d, sn, la, lo in rows:
    if la is None or len(n) < 2: continue
    si = sidx(sn)
    if si < 0: nost.add(sn); continue
    k = (n.lower(), pin)
    if k in seen: continue
    seen.add(k)
    dk = (d, si)
    if dk not in DI: DI[dk] = len(DL); DL.append([d, si])
    out.append([n, round(la, 3), round(lo, 3), DI[dk], int(pin)])
out.sort(key=lambda e: e[0])
js = ('/* भारत के गाँव/कस्बे (डाकघर-स्थान) — स्रोत: भारत डाक, All India Pincode Directory, भारत सरकार (data.gov.in, OGD-India लाइसेंस)। '
      'निर्देशांक सत्यापित (ज़िला-माध्यिका जाँच)। स्वतः निर्मित — tools/places_po/build.py */\n'
      'window.IN_PO_D=' + json.dumps(DL, ensure_ascii=False, separators=(',', ':')) + ';\nwindow.IN_PO=' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n')
open(os.path.join(site, 'kundli/js/places-po.js'), 'w', encoding='utf-8').write(js)
print('rows', len(rows), 'out', len(out), 'outlier', bad, 'filled', fill, 'skipped', skip, 'dists', len(DL), 'nostate', nost, 'size', len(js.encode()))
