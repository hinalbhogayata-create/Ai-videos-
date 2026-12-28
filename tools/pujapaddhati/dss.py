"""श्रीदुर्गासप्तशती (मार्कण्डेयपुराण) — vishvAsa/purANam (गोरक्षपुर-पाठ) से केवल मूल संस्कृत।
हिन्दी अनुवाद (गीताप्रेस, कॉपीराइट) नहीं लिया। भास्करराय-पाठान्तर नहीं लिया।"""
import re, os
from yaj import join
ROOT = '/home/user/sanskrit/raw_etexts/mixed/vishvAsa/purANam/content/mArkaNDeya-purANam/durgA-saptashatI/sarva-prastutiH'
def clean(t):
    t = t.replace('**', '').replace('  \n', '\n')
    t = '\n'.join(join(x.strip()) if '-' in x or '् ' in x else x.strip() for x in t.strip().split('\n'))
    return re.sub(r' {2,}', ' ', t.strip())
def parse(rel):
    s = open(f'{ROOT}/{rel}', encoding='utf-8').read()
    s = re.sub(r'^---.*?---', '', s, flags=re.S)
    pdir = os.path.dirname(rel) if rel.endswith('_index.md') else rel[:-3]
    def inc(m):
        u = m.group(1).strip('/'); t = os.path.normpath(os.path.join(pdir, u))
        for c in (t + '.md', t + '/_index.md'):
            if os.path.exists(f'{ROOT}/{c}'): return '\n' + re.sub(r'^---.*?---|^\+\+\+.*?\+\+\+', '', open(f'{ROOT}/{c}', encoding='utf-8').read(), flags=re.S) + '\n'
        import glob
        g = glob.glob(f'{ROOT}/**/{os.path.basename(t)}.md', recursive=True)
        return '\n' + re.sub(r'^---.*?---|^\+\+\+.*?\+\+\+', '', open(g[0], encoding='utf-8').read(), flags=re.S) + '\n' if g else ''
    s = re.sub(r'<div class="js_include"[^>]*?url="([^"]+)"[^>]*>\s*</div>', inc, s)
    tok = re.finditer(r'^(#{2,4}) ([^\n]+)$|<details[^>]*><summary>(मूलम्[^<]*)</summary>\s*(.*?)</details>', s, re.M | re.S)
    out = []; lbl = os.path.basename(rel)
    for m in tok:
        if m.group(1):
            h = re.sub(r'[*_]', '', m.group(2)).strip()
            if h and not h.startswith('+'): out.append({'k': 'lbl', 't': h})
        else:
            k, b = m.group(3), clean(m.group(4))
            if not b: continue
            if k == 'मूलम् (भास्कररायः)': continue   # पाठान्तर-संरेखण अविश्वसनीय — नहीं लिया
            out.append({'k': 'sh', 'g': 1, 't': b, 'r': 'श्रीदुर्गासप्तशती (मार्कण्डेयपुराण) · गोरक्षपुर-पाठ'})
    return out
