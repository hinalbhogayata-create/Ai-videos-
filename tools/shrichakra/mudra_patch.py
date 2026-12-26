"""श्रीचक्र नित्यार्चन: हर "गुरुपादुका मन्त्र" भाग के बाद पञ्च-मुद्रा बॉक्स (क्रमशः):
१ सुमुखम्  २ सुवृत्तम्  ३ चतुरश्रम्  ४ मुद्गरम्  ५ योनिमुद्रा  — चित्र आचार्य जी की पुस्तक से (tools/shrichakra/mudra/)।
मूल पाठ नहीं बदलता। Idempotent. Usage: mudra_patch.py <gh-pages worktree>"""
import os, re, shutil, sys
G = sys.argv[1]
SRC = os.path.join(os.path.dirname(__file__), 'mudra')
DST = f'{G}/granthalaya/shrichakra-nityarchan/mudra'
os.makedirs(DST, exist_ok=True)
for f in os.listdir(SRC):
    shutil.copy(os.path.join(SRC, f), DST)
M = [('sumukha', 'सुमुखम्'), ('suvritta', 'सुवृत्तम्'), ('chaturasra', 'चतुरश्रम्'), ('mudgara', 'मुद्गरम्'), ('yoni', 'योनिमुद्रा')]
NUM = '१२३४५'
CSS = '''<!--mdrcss--><style>
.mdr{margin:12px 0 16px;border:1.5px solid #d9ad3c;border-radius:14px;background:linear-gradient(180deg,#fffaf0,#fff4dc);padding:10px 10px 12px;font-family:Mukta,'Noto Serif Devanagari',system-ui,sans-serif;box-shadow:0 2px 8px rgba(120,60,0,.06)}
.mdr .mt{text-align:center;font:400 17px "Yatra One","Tiro Devanagari Sanskrit",serif;color:#8e1d29;margin:0 0 2px}
.mdr .ms{text-align:center;font-size:13px;color:#7a6650;margin:0 0 8px}
.mdr .mg{display:flex;flex-wrap:wrap;justify-content:center;gap:8px}
.mdr figure{margin:0;flex:0 0 calc(33.333% - 6px);max-width:150px;background:#fff;border:1px solid #efdcb2;border-radius:12px;padding:6px 4px 6px;text-align:center}
.mdr img{display:block;width:100%;height:auto;aspect-ratio:1;object-fit:contain}
.mdr figcaption{font-size:14.5px;font-weight:600;color:#2b1d12;line-height:1.2;margin-top:2px}
.mdr figcaption b{display:inline-block;min-width:20px;height:20px;line-height:20px;border-radius:50%;background:#8e1d29;color:#fff;font-size:12px;margin-right:4px}
@media (min-width:640px){.mdr figure{flex-basis:calc(20% - 7px)}}
</style><!--/mdrcss-->'''
BOX = ('<!--mdr--><div class="mdr"><p class="mt">॥ गुरुपादुका पञ्चमुद्राः ॥</p><p class="ms">पादुका-मन्त्र के बाद क्रमशः ये पाँच मुद्राएँ दिखाकर श्रीगुरु को प्रणाम करें</p><div class="mg">'
       + ''.join(f'<figure><img src="/granthalaya/shrichakra-nityarchan/mudra/{k}.webp" alt="{n}" loading="lazy"><figcaption><b>{NUM[i]}</b>{n}</figcaption></figure>' for i, (k, n) in enumerate(M))
       + '</div></div><!--/mdr-->')
IDS = {'shrichakra-nityarchan': ['saparya-5', 'jap-0', 'sahasranam-gp', 'trishati-gp'],
       'shrichakra-anukramanika': ['saparya-5', 'jap-0']}
for f, ids in IDS.items():
    p = f'{G}/granthalaya/{f}/index.html'
    s = open(p, encoding='utf-8').read()
    s = re.sub(r'<!--mdr-->.*?<!--/mdr-->', '', s, flags=re.S)
    s = re.sub(r'<!--mdrcss-->.*?<!--/mdrcss-->', '', s, flags=re.S)
    for x in ids:
        i = s.index(f'id="{x}"')
        if s.rfind('<div class="step"', 0, i) > s.rfind('<', 0, i) - 1:   # anukramanika: step div
            nx = s.index('<div class="step"', i); k = s.rfind('</div>', i, nx)
        else:
            j = s.index('class="band"', i + 30); k = s.rfind('<', 0, j)
            m = s.rfind('<!--/gp:', i, k)
            if m != -1: k = s.index('-->', m) + 3
        s = s[:k] + BOX + s[k:]
    s = s.replace('</head>', CSS + '</head>', 1)
    open(p, 'w', encoding='utf-8').write(s)
    print(f, s.count('<!--mdr-->'))
