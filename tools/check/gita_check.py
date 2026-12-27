"""गीता पेजों के हर श्लोक (r="श्रीमद्भगवद्गीता अ.श्लो") का संदर्भ-पाठ (divine-books npm, 700 श्लोक) से मिलान।
उपयोग: python3 gita_check.py <ghp> <divine-books dist/gita/Data>"""
import sys, re, json, glob, difflib
G, R = (sys.argv + ['', ''])[1:3]
REF = {}
for f in glob.glob(R + '/chapter-*.json') if __name__ == '__main__' else []:
    d = json.load(open(f)); c = d['chapter_number']
    for v in d['verses']: REF[f"{c}.{int(float(v['verse_number']))}"] = v['sanskrit']
def norm(t):
    t = re.sub(r'\S*(?:उवाच|ुवाच)', '', t)
    t = re.sub(r'ङ्(?=[कखगघ])|ञ्(?=[चछजझ])|ण्(?=[टठडढ])|न्(?=[तथदध])|म्(?=[पफबभ])', 'ं', t)
    t = t.replace('ऽऽ', 'ऽ').replace('ः', '').replace('ॐ', '')
    return ''.join(c for c in t if '\u0900' <= c <= '\u097f' and c not in '।॥|ऽ०१२३४५६७८९')
D = '०१२३४५६७८९'
if __name__ == '__main__':
 for page in ['shrimad-bhagavad-gita', 'gita-pravachan-note']:
     s = open(f'{G}/granthalaya/{page}/index.html', encoding='utf-8').read()
     n = bad = 0
     for m in re.finditer(r'\{"k":"sh","t":"((?:[^"\\]|\\.)*)"[^{}]*?"r":"श्रीमद्भगवद्गीता ([0-9०-९]+)[.:]([0-9०-९]+)(?:[-–]([0-9०-९]+))?"', s):
         t = json.loads('"' + m.group(1) + '"'); dg = lambda x: int(''.join(str(D.index(c)) if c in D else c for c in x))
         a, b = dg(m.group(2)), dg(m.group(3)); e = dg(m.group(4)) if m.group(4) else b
         n += 1; x = norm(t)
         # संदर्भ-पाठ में अध्याय 11/13 की क्रम-संख्या गीता प्रेस से ±1 खिसकी है — पास के श्लोकों में सर्वोत्तम
         cands = [norm(''.join(REF.get(f'{a}.{v + o}', '') for v in range(b, e + 1))) for o in (0, -1, 1, -2)]
         y = max(cands, key=lambda c: difflib.SequenceMatcher(None, x, c).ratio())
         if x != y:
             bad += 1; sm = difflib.SequenceMatcher(None, x, y)
             ops = [(x[i1:i2], y[j1:j2]) for op, i1, i2, j1, j2 in sm.get_opcodes() if op != 'equal']
             print(page, f'{a}.{b}' + (f'-{e}' if e != b else ''), round(sm.ratio(), 3), ops[:6])
     print('##', page, 'shlok', n, 'diff', bad)
