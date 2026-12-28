"""शब्द-स्तर पर स्कैन से प्रमाणित (miss==0) श्लोक → srb_verified.json
स्रोत: satishsanthanam/subhashita-ratna-bhandagaram (MIT) — संस्कृत पाठ vishvAsa/kAvyam से; हिन्दी अर्थ उस संग्रह का।
उपयोग: python3 -I export_verified.py <repo_out_dir> <vc.json> <out.json>"""
import json, sys, re, os
R, VC, O = sys.argv[1:4]
ok = {(x['f'], x['id']) for x in json.load(open(VC)) if x['miss'] == 0}
V = 'a A i I u U R RR e ai o au'.split()
VS = dict(zip(V, 'अ आ इ ई उ ऊ ऋ ॠ ए ऐ ओ औ'.split())); VM = dict(zip(V, ['', 'ा', 'ि', 'ी', 'ु', 'ू', 'ृ', 'ॄ', 'े', 'ै', 'ो', 'ौ']))
CO = {'kh': 'ख', 'gh': 'घ', 'Ch': 'छ', 'ch': 'च', 'jh': 'झ', 'Th': 'ठ', 'Dh': 'ढ', 'th': 'थ', 'dh': 'ध', 'ph': 'फ', 'bh': 'भ', 'sh': 'श', 'Sh': 'ष',
      'k': 'क', 'g': 'ग', 'j': 'ज', 'T': 'ट', 'D': 'ड', 'N': 'ण', 't': 'त', 'd': 'द', 'n': 'न', 'p': 'प', 'b': 'ब', 'm': 'म', 'y': 'य', 'r': 'र', 'l': 'ल', 'v': 'व', 's': 'स', 'h': 'ह', 'x': 'क्ष', 'GY': 'ज्ञ', 'j~n': 'ज्ञ', '~n': 'ञ', '~N': 'ङ'}
def dev(s):
    o = ''; i = 0; prevc = False
    vk = sorted(V, key=len, reverse=True); ck = sorted(CO, key=len, reverse=True)
    while i < len(s):
        if s[i] in '_- ': o += ('्' if prevc else '') + ' '; prevc = False; i += 1; continue
        if s[i] in 'MH':
            if prevc: o += ''  # (inherent a)
            o += 'ं' if s[i] == 'M' else 'ः'; prevc = False; i += 1; continue
        m = next((v for v in vk if s.startswith(v, i)), None)
        if m:
            o += VM[m] if prevc else VS[m]; prevc = False; i += len(m); continue
        c = next((c for c in ck if s.startswith(c, i)), None)
        if c:
            if prevc: o += '्'
            x = CO[c]
            if c == 'n' and o.endswith('्') is False and s.startswith(('k', 'g'), i + 1) and prevc is False: x = 'ङ'
            o += x; prevc = True; i += len(c); continue
        o += s[i]; prevc = False; i += 1
    if prevc: o += '्'
    o = re.sub(r'ङ(?=[गक])', 'ङ्', o)
    return o.replace('ङ्', 'ङ्')
def nm(p):
    p = re.sub(r'^\d+_', '', p); p = re.sub(r'_p\d+$', '', p); p = p.split('.')[0]
    return dev(p).strip()
out = []
for root, ds, fs in os.walk(R):
    ds.sort()
    for f in sorted(fs):
        if not f.endswith('.json') or f in ('failures.json', 'restored_output.json'): continue
        rel = os.path.relpath(os.path.join(root, f), R)
        parts = rel[:-5].split('/')
        pr = int(re.match(r'0?(\d+)_', parts[0]).group(1))
        tp = [nm(x) for x in parts[1:] if x != '_index']
        vs = []
        for v in json.load(open(os.path.join(R, rel))):
            if (rel, v['verse_id']) not in ok: continue
            sa = re.sub(r'\s*॥\s*\d+\s*॥\s*$', '', v['sanskrit']).strip()
            hi = re.sub(r'\s*\[cite[^\]]*\]', '', v['hindi_meaning']).strip()
            # संदेह वाले अर्थ (अनुमानित उत्तर / विकल्प / 'संभवतः') — नहीं रखते
            if re.search(r"'[^']*'\s*/\s*'|संभवतः|सम्भवतः|शायद|\?\s*—|\(\?\)|अस्पष्ट", hi): continue
            if not re.search(r'[\u0900-\u097F]', hi) or re.search(r'[A-Za-z]{4,}', hi): continue
            vs.append({'n': v['verse_id'], 'sa': sa, 'hi': hi})
        if vs: out.append({'pr': pr, 'key': rel, 't': ' › '.join(tp), 'v': vs})
out.sort(key=lambda t: t['key'])
json.dump(out, open(O, 'w'), ensure_ascii=False, separators=(',', ':'))
print('topics', len(out), 'verses', sum(len(t['v']) for t in out))
print([t['t'] for t in out[:6]], [t['t'] for t in out[300:304]])
