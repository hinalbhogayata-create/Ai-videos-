"""शुक्लयजुर्वेद माध्यन्दिन संहिता (vishvAsa/vedAH_yajuH — sanskrit/raw_etexts का submodule) से मन्त्र।
vs(अ, म) → (पाठ, स्रोत-लेबल, महीधर-भाष्य)। प्राथमिकता: 'मूलम् - माध्यन्दिनम्' / 'मूलम्' ; वह न हो तो 'मूलम् - शाकलम्' (लेबल में स्पष्ट)।"""
import re, functools
ROOT = '/home/user/sanskrit/raw_etexts/mixed/vishvAsa/vedAH/yajus/content/vAjasaneyam/mAdhyandinam/saMhitA/sarva-prastutiH'
D = '०१२३४५६७८९'; dv = lambda x: ''.join(D[int(c)] if c.isdigit() else c for c in str(x))
ACC = re.compile('[\u0951\u0952\u1CD0-\u1CFF\uA8E0-\uA8FF]')
def blocks(x, key): return [re.sub(r'\s+', ' ', m).strip() for m in re.findall(r'<summary>' + re.escape(key) + r'</summary>\s*(.*?)</details>', x, re.S)]
@functools.lru_cache(None)
def chap(a):
    s = open(f'{ROOT}/{a:02d}.md', encoding='utf-8').read(); out = {}
    for x in re.split(r'\n## ', s)[1:]:
        h = x.split('\n')[0].split()[0]
        n = int(''.join(str(D.index(c)) for c in h if c in D) or 0)
        lab = 'शुक्लयजुर्वेद (माध्यन्दिन)'; parts = []
        for y in re.split(r'title="विश्वास-प्रस्तुतिः|<summary>विश्वास-प्रस्तुतिः', x)[1:] or [x]:
            b = blocks(y, 'मूलम् - माध्यन्दिनम्') or blocks(y, 'मूलम्')
            if not b:
                b = blocks(y, 'मूलम् - शाकलम्')[:1]
                if b: lab = 'शुक्लयजुर्वेद (माध्यन्दिन; जहाँ अलग मूल नहीं वहाँ ऋग्वेद-शाकल पाठ)'
            parts += b
        t = re.sub(r'\s*॥\s*[०-९]*\s*॥?', ' ', ' '.join(parts)).strip()
        out[n] = (t, lab, ' '.join(blocks(x, 'महीधर-टीका')))
    return out
def vs(a, n):
    t, lab, mh = chap(a)[n]
    t = ACC.sub('', t).replace('  ', ' ')
    return t.rstrip(' ।॥') + ' ॥', f'{lab} {dv(a)}.{dv(n)}', re.sub(r'\[\[[^|\]]*\|([^\]]*)\]\]', r'\1', mh)
