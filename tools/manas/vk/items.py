"""s*.json → अनुच्छेद-सूची (id, स्थान, लेबल, कच्चा पाठ); उपयोग: python3 items.py s.json k out.json [इकाई-सूची]"""
import json, sys, re, statistics, os
d = json.load(open(sys.argv[1])); ML = d['ML']; k = sys.argv[2]
K = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/../manas_all.json'))
only = set(map(int, sys.argv[4].split(','))) if len(sys.argv) > 4 else None
def clean(t):
    t = t.replace('\u200c', '').replace('\u200d', '')
    t = re.sub(r'[|¦_~`]+', ' ', t); t = re.sub(r'\b[A-Za-z]{1,3}\b', '', t)
    return re.sub(r'\s+', ' ', t).strip()
out = []; at = None; cu = 1
for i, s in enumerate(d['seq']):
    if s['m']:
        med = int(statistics.median_low(s['m'])); u = ML[med][0]
        if cu <= u <= cu + 3:
            cu = u; inu = [j for j in s['m'] if ML[j][0] == u]; at = list(ML[max(inu)])
    if at is None: continue
    out.append({'id': f'{k}-{i}', 'n': K[k][at[0]]['n'], 'at': at, 'lab': s['lab'], 'raw': clean(s['t'])})
json.dump(out, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0)
if only:
    for x in out:
        if x['n'] in only: print(f"[{x['id']}|{x['n']}|{x['lab']}] {x['raw']}")
