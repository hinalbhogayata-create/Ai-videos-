"""data/d*.txt के हर श्लोक का S (मूल संस्कृत OCR) व N (वेङ्कटेश्वर OCR) से मिलान — कम समानता वाले दिखाता है।"""
import re, json, glob, difflib
from dossier import nmatch, S
D = '०१२३४५६७८९'
dev = lambda t: ''.join(c for c in t if '\u0900' <= c <= '\u097f' and c not in '।॥०१२३४५६७८९' and c != '\u093d')
out = []
for f in sorted(glob.glob('data/d*.txt')):
    for ln in open(f, encoding='utf-8'):
        if not ln.startswith('s|'): continue
        _, r, t = ln.rstrip('\n').split('|', 2)
        m = re.match(r'^(\d+)\.(\d+)\.(\d+)', r)
        mine = dev(t.replace('…', ''))
        best = 0; src = ''
        if m:
            k = '.'.join(m.groups()); v = int(m.group(3))
            for kk in [k, f'{m.group(1)}.{m.group(2)}.{v-1}', f'{m.group(1)}.{m.group(2)}.{v+1}']:
                if kk in S:
                    x = dev(S[kk]); sm = difflib.SequenceMatcher(None, mine, x)
                    rr = max(sm.ratio(), sum(b.size for b in sm.get_matching_blocks()) / max(1, len(mine)))
                    if rr > best: best, src = rr, kk
        n = nmatch(t) ; nr = difflib.SequenceMatcher(None, mine, dev(n)).find_longest_match(0, len(mine), 0, len(dev(n))).size / max(1, len(mine)) if n else 0
        out.append((round(best, 2), round(nr, 2), f, r, src))
for o in sorted(out)[:25]: print(o)
print('total', len(out), 'S>=.8', sum(1 for o in out if o[0] >= .8))
