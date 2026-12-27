"""किसी पेज की हर संस्कृत पंक्ति (॥ पर समाप्त) को गीता के 700 श्लोकों में खोजकर मिलान। उपयोग: gita_lines.py <page.html> <divine-books gita/Data>"""
import sys, re, json, glob, difflib, html
P, R = sys.argv[1], sys.argv[2]
from gita_check import norm  # noqa
REF = {}
for f in glob.glob(R + '/chapter-*.json'):
    d = json.load(open(f))
    for v in d['verses']: REF[f"{d['chapter_number']}.{int(float(v['verse_number']))}"] = norm(v['sanskrit'])
s = html.unescape(re.sub(r'<[^>]+>', '\n', open(P, encoding='utf-8').read()))
bad = n = 0
for ln in s.split('\n'):
    ln = ln.strip()
    if not ln.endswith('॥') or len(norm(ln)) < 14: continue
    x = norm(ln); n += 1
    best = max(REF.items(), key=lambda kv: difflib.SequenceMatcher(None, x, kv[1]).find_longest_match(0, len(x), 0, len(kv[1])).size)
    sm = difflib.SequenceMatcher(None, x, best[1]); m = sm.find_longest_match(0, len(x), 0, len(best[1]))
    if m.size < len(x):  # पूरी पंक्ति गीता में अक्षरशः नहीं मिली
        seg = best[1][max(0, m.b - m.a): m.b - m.a + len(x) + 2]
        ops = [(x[i1:i2], seg[j1:j2]) for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, x, seg).get_opcodes() if op != 'equal']
        bad += 1; print(best[0], round(m.size / len(x), 2), ln[:70], ops[:4])
print('lines', n, 'not-exact', bad)
