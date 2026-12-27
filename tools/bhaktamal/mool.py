"""मूल भक्तमाल (नाभादास) — OCR पाठ से छप्पय/दोहे: [{n, title, lines}] → mool.json
उपयोग: python3 -I mool.py <mool.txt> <out.json>"""
import re, sys, json
D = str.maketrans('०१२३४५६७८९', '0123456789')
L = open(sys.argv[1], encoding='utf-8').read().split('\n')
END = re.compile(r'[।|॥]\s*[।|॥]?\s*([०-९]{1,3})\s*[।|॥]\s*[।|॥]?\s*[।|]*\s*$')
def dev(l): return len(re.findall(r'[\u0900-\u097F]', l))
def noise(l):
    s = re.sub(r'\s', '', l)
    return not s or dev(l) < .6 * len(s) or re.fullmatch(r'\(?[०-९0-9]+\)?', s) or re.fullmatch(r'[।|॥]+', s)
def clean(l):
    l = l.replace('\u200c', '').replace('\u200d', '')
    l = re.sub(r'\s*[|]\s*[|]\s*', ' ॥ ', l); l = re.sub(r'\s+\|\s*$', ' ।', l); l = l.replace('||', '॥').replace('।।', '॥')
    l = re.sub(r'\s+', ' ', l).strip(' |')
    return l
out = []; buf = []
for l in L:
    if noise(l): continue
    m = END.search(l)
    if m:
        n = int(m.group(1).translate(D)); buf.append(clean(END.sub('', l)) + ' ॥' + m.group(1) + '॥')
        lines = [x for x in buf if x]
        title = ''
        if lines and not re.search(r'[।॥]\s*$', lines[0]) and len(lines[0]) < 40: title = lines.pop(0)
        out.append({'n': n, 'title': title.strip('-— '), 'lines': lines}); buf = []
    else:
        c = clean(l)
        # शीर्षक-पंक्ति (छोटी, बिना दण्ड) आए और पिछले में पूरा छप्पय (≥6 पंक्ति) हो पर अन्त-अंक न पढ़ा गया हो → वहीं विभाजन
        istitle = len(c) < 35 and not re.search(r'[।॥]\s*$', c)
        verse = [x for x in buf if re.search(r'[।॥]\s*$', x)]
        if istitle and len(verse) >= 6:
            lines = [x for x in buf if x]; title = lines.pop(0) if lines and not re.search(r'[।॥]\s*$', lines[0]) and len(lines[0]) < 40 else ''
            out.append({'n': -1, 'title': title.strip('-— '), 'lines': lines}); buf = []
        buf.append(c)
# क्रम-जाँच: संख्या 1..N बढ़ती हो; टूटे/दोहराए हटाएँ
st = next(i for i, x in enumerate(out) if x['n'] == 1)
res = out[st:st + 214]
for i, x in enumerate(res): x['ocr'] = x['n']; x['n'] = i + 1
bad = [(x['n'], x['ocr']) for x in res if x['ocr'] not in (-1, x['n'])]
print('ocr-number mismatches', len(bad), bad[:30])
json.dump(res, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
ns = [x['n'] for x in res]; miss = [i for i in range(1, max(ns) + 1) if i not in ns]
print('units', len(res), 'max', max(ns), 'missing', miss[:40], 'no-title', sum(1 for x in res if not x['title']))
