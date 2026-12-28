"""भावार्थ-समीक्षा: python3 -I rv.py <start> <count> — क्रमांकित श्लोक+अर्थ दिखाता है।"""
import json, sys, os
H = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f'{H}/srb_verified.json'))
V = [(t['t'], v) for t in T for v in t['v']]
a, n = int(sys.argv[1]), int(sys.argv[2])
for i in range(a, min(a + n, len(V))):
    t, v = V[i]; print(f"{i}|{t}|{v['sa']}\n  >{v['hi']}")
print('total', len(V))
