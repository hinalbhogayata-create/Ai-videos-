"""satishsanthanam (MIT, स्रोत vishvAsa/kAvyam) के संस्कृत पाठ को तीन स्कैन-पाठों (1911, 1952 archive OCR, tesseract) से मिलाना।
स्कोर = श्लोक के व्यञ्जन-ढाँचे के 8-अक्षरी खण्डों में से कितने स्कैन में मिले। उपयोग: python3 -I vcheck.py <repo_out_dir> <srb_dir> <out.json>"""
import json, glob, re, sys, os
R, W, O = sys.argv[1:4]; KW = int(os.environ.get('KW', 5))
def N(s):
    s = re.sub(r'[ङञणनम]्(?=[\u0915-\u0939])', 'ं', s)
    s = s.replace('ब', 'व').replace('श', 'स').replace('ष', 'स')  # OCR में प्रायः भ्रम
    return re.sub(r'[^\u0915-\u0939]', '', s)
corp = open(f'{W}/s1952.txt').read() + open(f'{W}/s1911.txt').read() + ''.join(open(f).read() for f in glob.glob(f'{W}/ocr/*.txt'))
C = N(corp); K = 8
S = set(C[i:i + K] for i in range(len(C) - K)); CS = set(); C4 = set(C[i:i + 4] for i in range(len(C) - 4))
# शब्द-स्तर: OCR के शब्दों (स्थानीय) के 4-खण्ड
C4 = set()
for w in re.split(r'[\s।|॥,\-]+', corp):
    x = N(w)
    for i in range(len(x) - KW + 1): C4.add(x[i:i + KW])
out = []
for f in sorted(glob.glob(R + '/**/*.json', recursive=True)):
    if f.endswith('failures.json'): continue
    rel = os.path.relpath(f, R)
    for v in json.load(open(f)):
        s = N(re.sub(r'॥.*?॥', '', v['sanskrit']))
        g = [s[i:i + K] for i in range(0, len(s) - K, 2)]
        r = sum(x in S for x in g) / max(1, len(g))
        txt = re.sub(r'॥.*?॥', '', v['sanskrit'])
        ws = [N(w) for w in re.split(r'[\s।ऽ,]+', txt)]
        bad = [w for w in ws if len(w) >= 3 and not any(w[i:i + 6] in CS for i in range(0, max(1, len(w) - 5)) ) ]
        # शब्द-जाँच: हर शब्द के सभी 4-अक्षरी खण्ड स्कैन में
        miss = [w for w in ws if len(w) >= KW and not all(w[i:i + KW] in C4 for i in range(len(w) - KW + 1))]
        out.append({'f': rel, 'id': v['verse_id'], 'sc': round(r, 3), 'miss': len(miss), 'nw': len(ws), 'restored': 'Restor' in (v.get('note') or '')})
json.dump(out, open(O, 'w'), ensure_ascii=False)
import collections
print(len(out), sorted(collections.Counter(int(x['sc'] * 10) for x in out).items()))
print('miss0', sum(1 for x in out if x['miss'] == 0), 'miss<=1', sum(1 for x in out if x['miss'] <= 1), 'miss0&sc>=.5', sum(1 for x in out if x['miss'] == 0 and x['sc'] >= .5))
print('restored', sorted(collections.Counter(int(x['sc'] * 10) for x in out if x['restored']).items()))
