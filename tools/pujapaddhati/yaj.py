"""याज्ञवल्क्यस्मृति (vishvAsa/kalpAntaram) — प्रकरण-फ़ाइल से श्लोक (मूलम्) + मिताक्षरा (विज्ञानेश्वर)।"""
import re
ROOT = '/home/user/sanskrit/raw_etexts/mixed/vishvAsa/kalpAntaram/content/dharmaH/smRtiH/yAJNavalkyaH/sarva-prastutiH/01_AchAraH'
def blk(x, k):
    m = re.search(r'<summary>' + re.escape(k) + r'</summary>\s*(.*?)</details>', x, re.S); return m.group(1).strip() if m else ''
def yaj(fn):
    s = open(f'{ROOT}/{fn}', encoding='utf-8').read(); out = []
    for x in re.split(r'<details open><summary>विश्वास-प्रस्तुतिः - ', s)[1:]:
        ref = x.split()[0]
        m = blk(x, 'मूलम्'); mt = blk(x, 'विज्ञानेश्वरः')
        m = re.sub(r'\s*\n\s*', '\n', m.replace('  \n', '\n')).strip()
        mt = re.sub(r'^>.*$', '', mt, flags=re.M); mt = re.sub(r'[_*]', '', mt); mt = re.sub(r'\s+', ' ', mt).strip()
        if m: out.append((ref, m, mt))
    return out
MAT = dict(zip('आइईउऊऋॠऌएऐओऔ', 'ािीुूृॄॢेैोौ'))
def join(t):
    """विश्वास-प्रस्तुति के पद-विभाग (‘-’, ‘्␠’) हटाकर पारम्परिक संहित रूप।"""
    t = t.replace('+', '').replace('"', '')
    t = re.sub(r'्[-\s]?अ', '', t)                         # क्-अ → क
    t = re.sub(r'्[-\s]?([आइईउऊऋॠऌएऐओऔ])', lambda m: MAT[m.group(1)], t)
    t = re.sub(r'्[- ]', '्', t)                           # क्-त → क्त
    t = re.sub(r'(?<=[\u0900-\u097F])-(?=[\u0900-\u097F])', '', t)
    return t
