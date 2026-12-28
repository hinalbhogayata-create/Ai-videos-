"""सुभाषितरत्नभाण्डागार (निर्णयसागर) OCR → विषयवार श्लोक। श्लोक-संख्या ॥ १ ॥ से पुनः आरम्भ = नया विषय;
विषय-नाम = उससे ठीक पहले की छोटी अकेली पंक्ति। उपयोग: python3 -I parse.py <djvu.txt> <out.json>"""
import re, sys, json
D = str.maketrans('०१२३४५६७८९', '0123456789')
L = open(sys.argv[1], encoding='utf-8').read().split('\n')
dev = lambda l: len(re.findall(r'[\u0900-\u097F]', l))
def junk(l):
    s = re.sub(r'\s', '', l)
    return not s or dev(l) < .5 * len(s) or re.search(r'भाण्डागारम्|प्रकरणम्\s*$|^\W*[०-९]+\W*$', l)
st = next(i for i, l in enumerate(L) if i > 2000 and re.search(r'॥\s*१\s*॥', l))
st = max(0, st - 40)
NUM = re.compile(r'॥\s*([०-९]{1,3})\s*॥')
T = []; cur = None; buf = []; prev_short = None; sec = ''
for l in L[st:]:
    if re.search(r'([०-९]\.?\s*)?\S*प्रकरणम्\s*$', l.strip()) and len(l.strip()) < 30 and not re.search(r'^\W*\[|भाण्डागार', l): sec = re.sub(r'[^\u0900-\u097F\s]', '', l).strip(); continue
    if junk(l): continue
    x = l.strip()
    pos = 0
    if len(x) < 28 and not re.search(r'[।|॥]', x):
        prev_short = x; continue
    for m in NUM.finditer(x):
        n = int(m.group(1).translate(D)); seg = x[pos:m.start()]; pos = m.end()
        buf.append(seg)
        verse = re.sub(r'\s+', ' ', ' '.join(buf)).strip(' -')
        buf = []
        last = cur['v'][-1]['n'] if cur and cur['v'] else 0
        if cur is None or (n <= 3 and last > n) or (prev_short and n <= 3 and n != last + 1 or prev_short and n == 1):
            cur = {'t': prev_short or '?', 'sec': sec, 'v': []}; T.append(cur)
        cur['v'].append({'n': n, 't': verse})
        prev_short = None
    buf.append(x[pos:])
json.dump(T, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('topics', len(T), 'verses', sum(len(t['v']) for t in T))
for t in T[:5] + T[300:305]: print(t['sec'], '|', t['t'], len(t['v']), t['v'][0]['t'][:70])
