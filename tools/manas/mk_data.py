#!/usr/bin/env python3
"""श्रीरामचरितमानस — सातों काण्डों का मूल पाठ, दोहा-इकाइयों में (manas_all.json)।
स्रोत: DharmicData (IIT कानपुर पाठ, ODbL) मुख्य; हर काण्ड के अन्तिम दोहे/छन्द जो उसमें नहीं हैं,
वे गीताप्रेस मूल-पाठ (archive.org OCR, हाथ से शुद्ध) व WirelessAlien (Unlicense) से; सुन्दरकाण्ड
पहले से शुद्ध किया हुआ tools/sundarkand/manas.json से।
Usage: mk_data.py <sk dir with dd/ and WirelessAlien_Ramcharitmanas/>"""
import sys, json, glob, re, os
H = os.path.dirname(os.path.abspath(__file__)); S = sys.argv[1]
D2A = str.maketrans('०१२३४५६७८९', '0123456789')
WAK = ['balkanda','ayodhyakanda','aranyakanda','kishkindhakanda','sundarkanda','lankakanda','uttarakanda']
def lines(t): return [re.sub(r'\s+', ' ', l).strip() for l in t.replace('\r', '').split('\n') if l.strip()]
def wa_blocks(c):
    out = []; cur = None
    for l in lines(c):
        if l in ('चौपाई', 'छंद', 'दोहा/सोरठा', 'श्लोक'): cur = [l, []]; out.append(cur)
        else: cur[1].append(l)
    return out
TAIL = json.load(open(f'{H}/tails.json', encoding='utf-8'))
fs = sorted(glob.glob(f'{S}/dd/Ramcharitmanas/*.json'))
K = {}
for k in range(1, 8):
    if k == 5: continue
    d = json.load(open(fs[k-1])); U = [{'n': 0, 'b': []}]; n = 0; cur = U[0]
    started = False
    for b in d:
        t = b['type']; c = lines(b['content'])
        if t == 'दोहा/सोरठा':
            nums = re.findall(r'([0-9]+)\s*(?:\(?[कखगघ]\)?)?\s*।{1,2}\s*$', c[-1].translate(D2A))
            cur['b'].append([t, c])
            if not started:   # काण्ड-आरम्भ के मंगल-सोरठे (पहली चौपाई से पहले)
                continue
            started = True; n += 1; cur['n'] = n
            if nums and int(nums[0]) != n: print('WARN', k, 'seq', n, 'text', nums[0])
            cur = {'n': None, 'b': []}; U.append(cur)
        else:
            if t == 'चौपाई' and not started:
                started = True
                if cur is U[0]: cur = {'n': None, 'b': []}; U.append(cur)
            cur['b'].append([t, c])
    if not U[-1]['b']: U.pop()
    if not U[0]['b'] or U[0]['n'] != 0: pass
    # अन्तिम इकाई(याँ) जो DD में नहीं
    for tail in TAIL.get(str(k), []):
        if tail.get('wa'):   # WirelessAlien की अन्तिम प्रविष्टि का चौपाई-भाग
            wa = json.load(open(f'{S}/WirelessAlien_Ramcharitmanas/main/data/verses/{WAK[k-1]}.json'))
            bl = [x for x in wa_blocks(wa[-1]['content']) if tail.get('all') or x[0] == 'चौपाई']
            if tail.get('drop'): bl = [x for x in bl if x[0] not in tail['drop']]
        else: bl = []
        bl += tail['b']
        U.append({'n': tail['n'], 'b': bl})
    K[k] = U
    print(k, 'units', len(U), 'last', U[-1]['n'])
M = json.load(open(f'{H}/../sundarkand/manas.json', encoding='utf-8'))
U = [{'n': 0, 'b': [['श्लोक', M['mang']]]}]
for u in M['u']:
    b = []
    if u['c']: b.append(['चौपाई', u['c']])
    if u['h']: b.append(['छंद', u['h']])
    b.append(['दोहा/सोरठा', u['d']])
    U.append({'n': u['n'], 'b': b})
K[5] = U; print(5, 'units', len(U), 'last', U[-1]['n'])
# गीताप्रेस मूल-पाठ (दो स्वतंत्र प्रतियों) से मिलान के बाद शब्द-सुधार — verify.py/vote.py, हाथ से जाँचे
miss = 0
for k, ui, bi, li, w, g in json.load(open(f'{H}/fixes.json', encoding='utf-8')):
    L = K[int(k)][ui]['b'][bi][1]; s = L[li]
    s2 = re.sub(r'(?<![\u0900-\u0963])' + re.escape(w) + r'(?![\u0900-\u0963])', g, s, count=1)
    if s2 == s: miss += 1; print('MISS', k, ui, w, '|', s)
    L[li] = s2
print('fixes miss', miss)
WORDS = {'बडप्पनु': 'बड़प्पनु', 'उडावनिहारी': 'उड़ावनिहारी', 'गरुड': 'गरुड़', 'तडित': 'तड़ित', 'बडे': 'बड़े', 'बड': 'बड़', 'ठाढें': 'ठाढ़ें', 'उडाई': 'उड़ाई', 'छाँडत': 'छाँड़त', 'जानिन': 'जानि न'}
GLOBAL = [('बहु निधि', 'बहु बिधि'), ('सिद्धाःस्वान्तः', 'सिद्धाः स्वान्तः'), ('कबीश्वरकपीश्वरौ', 'कवीश्वरकपीश्वरौ'), ('यन्मायावशवर्तिं', 'यन्मायावशवर्ति'), ('यत्सत्वाद', 'यत्सत्त्वाद'), ('सद्धर्मवर्मौं', 'सद्धर्मवर्मौ'), ('विनिच्श्रितं', 'विनिश्चितं'), ('भूपालचूड़ामणिम्', 'भूपालचूडामणिम्'), ('मनभृङ्गसड्गिनौ', 'मनभृङ्गसङ्गिनौ'), ('ज़', 'ज'), ('क़', 'क'), ('फ़', 'फ'), ('ग़', 'ग'), ('धरी न काहूँ धिर', 'धरी न काहूँ धीर'), ('राम सरुप तुम्हार', 'राम सरूप तुम्हार')]
for k in K:
    for u in K[k]:
        for b in u['b']:
            b[1] = [__import__('functools').reduce(lambda s, ab: s.replace(*ab), GLOBAL, l) for l in b[1]]
            b[1] = [re.sub(r'(?<![\u0900-\u0963])(' + '|'.join(WORDS) + r')(?![\u0900-\u0963])', lambda m: WORDS[m.group(1)], l) for l in b[1]]
json.dump(K, open(f'{H}/manas_all.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
