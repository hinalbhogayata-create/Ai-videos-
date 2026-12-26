"""s*.json → इकाई-वार टीका समूह; उपयोग: python3 grp.py s.json k out.txt [इकाई-सूची]"""
import json, sys, re, statistics
d = json.load(open(sys.argv[1])); ML = d['ML']; k = sys.argv[2]
only = set(map(int, sys.argv[4].split(','))) if len(sys.argv) > 4 else None
K = json.load(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__)) + '/../manas_all.json'))
def clean(t):
    t = t.replace('\u200c', '').replace('\u200d', '')
    t = re.sub(r'(चौ|चो|ची|दो|सो|छं)[०o0]\s*[-~—]*.*?(॥|$)', '', t)
    t = re.sub(r'[|¦_~`]+', ' ', t); t = re.sub(r'[A-Za-z]{1,3}\b', '', t)
    return re.sub(r'\s+', ' ', t).strip()
cu = 1; G = {}
for s in d['seq']:
    if s['m']:
        u = ML[int(statistics.median_low(s['m']))][0]
        if cu <= u <= cu + 3: cu = u
    G.setdefault(cu, []).append(((s['lab'] + ': ') if s['lab'] else '') + clean(s['t']))
with open(sys.argv[3], 'w') as f:
    for u in sorted(G):
        if only and K[k][u]['n'] not in only: continue
        f.write(f"### {k}.{K[k][u]['n']}\n" + '\n'.join(G[u]) + '\n')
print({K[k][u]['n']: sum(map(len, G[u])) for u in sorted(G)})
