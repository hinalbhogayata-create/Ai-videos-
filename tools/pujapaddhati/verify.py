"""पूजा-पद्धति पाठ की तिहरी जाँच। जाँच १: मूल स्रोत से अक्षरशः। जाँच २: स्वतंत्र साक्ष्य (पदपाठ / टीका में उद्धृत मूल)। जाँच ३: छन्द (अनुष्टुभ् श्लोक)।"""
import re, json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'subhashit')); from meter import syl
import pp_content as C, vs as VS, yaj as YJ
F = C.FILL
NR = open('/home/user/sanskrit/raw_etexts/mixed/vishvAsa/vedAH/yajus/content/vAjasaneyam/sUtram/kAtyAyanaH/paddhatiH/rAmadatta-vivAha-paddhatiH/viShNudattaH.md', encoding='utf-8').read()
L = lambda t: re.sub(r'[^\u0905-\u0939\u093e-\u094d\u0902\u0903\u0950]', '', t)   # केवल अक्षर
nrL = L(NR)
OCRFIX = {'इह तिष्ठ': 'इहतिष्ट', 'कुलदेव्यन्तर्गत': 'कुलदेव्यंत्तर्गत', 'श्री कुलदेव्यंत्तर्गत': 'श्री कुलदेव्यंत्तर्गत', 'तैर्नित्यं': 'तैनित्यं'}   # स्पष्ट OCR-त्रुटियाँ (README में सूचीबद्ध)   # ज्ञात OCR-भेद जो हमने ठीक किए (स्पष्ट टंकण)
bad = 0; n = {'vs': 0, 'nrp': 0, 'yaj': 0, 'adi': 0, 'other': 0}
for k, bl in F.items():
    for b in bl:
        if b['k'] != 'sh': continue
        t, r = b['t'], b['r']
        if r.startswith('शुक्लयजुर्वेद'):
            n['vs'] += 1
            a, m = re.search(r'([०-९]+)\.([०-९]+)$', r).groups(); a = int(''.join(str('०१२३४५६७८९'.index(c)) for c in a)); m = int(''.join(str('०१२३४५६७८९'.index(c)) for c in m))
            # १: स्रोत से पुनः निकालकर तुलना
            src = VS.vs(a, m)[0]
            if L(src).find(L(t).rstrip()) != 0 and L(t) != L(src): print('VS-1 FAIL', k, r); bad += 1
            # २: पदपाठ (दयानन्दादि) के हर पद का मूल अक्षर-क्रम में होना
            x = re.split(r'\n## ', open(f'{VS.ROOT}/{a:02d}.md', encoding='utf-8').read())
            sec = [y for y in x[1:] if y.split()[0] == VS.dv(f'{m:02d}') or y.split()[0] == VS.dv(m)]
            pads = ' '.join(VS.blocks(sec[0], 'पदपाठः - दयानन्दादि')) if sec else ''
            pads = VS.ACC.sub('', pads)
            words = [w for w in re.split(r'[।\s]+', pads) if w and 'इति' not in w and 'ऽ' not in w]
            core = lambda w: re.sub(r'(म्|ः|्)$', '', re.sub(r'^[अआइईउऊएओ]', '', L(w)))
            miss = [w for w in words if len(core(w)) >= 3 and core(w)[:3] not in L(t)]
            if words and len(miss) > len(words) * 0.15: print('VS-2 FAIL', k, r, miss[:5]); bad += 1
        elif r.startswith('नवरत्न'):
            n['nrp'] += 1
            tt = t
            for a2, b2 in OCRFIX.items(): tt = tt.replace(a2, b2)
            parts = [L(p) for p in re.split(r'[।॥\n()]+', tt) if len(L(p)) > 3]
            for p in parts:
                if p not in nrL: print('NRP-1 FAIL', k, '|', p); bad += 1
        elif r.startswith('याज्ञवल्क्य'):
            n['yaj'] += 1
            # २: मिताक्षरा/अपरार्क में उद्धृत मूल (> **...**) से मिलान
            s = open(f'{YJ.ROOT}/12_graha-shAnti-prakaraNam.md', encoding='utf-8').read()
            q = L(YJ.join(' '.join(re.findall(r'> \*\*(.*?)\*\*', s))))
            for line in t.split('\n'):
                p = L(re.sub(r'॥.*', '', line))
                if len(p) > 4 and p not in q and p.replace('ऽ', '') not in q: print('YAJ-2 diff', k, '|', line)
            # ३: छन्द — प्रत्येक पाद ८ अक्षर
            body = re.sub(r'॥.*', '', t).replace('\n', ' ')
            sy = len(syl(body))
            if sy != 32 and not r.endswith(('१.३०३', '१.३०८', '१.३०९.१')): print('YAJ-3 meter', r, sy)
            elif sy not in (32, 33, 16): print('YAJ-3 meter', r, sy)
        elif 'आदित्यहृदय' in r:
            n['adi'] += 1
            body = re.sub(r'॥.*', '', t).replace('\n', ' ')
            sy = len(syl(body)); nn = r.split('·')[-1].strip()
            if nn != '३१' and sy != 32: print('ADI-3 meter', r, sy, body[:60])
        else: n['other'] += 1
print('checked', n, 'fail', bad)
