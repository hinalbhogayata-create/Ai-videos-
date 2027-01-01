"""विष्णुपुराणम् — sa.wikisource से संस्कृत मूल (raw wikitext) धीरे-धीरे लाना। उपयोग: fetch.py <out-dir>"""
import sys, os, re, time, json, urllib.parse, subprocess
O = sys.argv[1]; os.makedirs(O, exist_ok=True)
U = "NiyatiGranthalaya/1.0 (offline reader)"
ANSH = ['प्रथमांशः', 'द्वितीयांशः', 'तृतीयांशः', 'चतुर्थांशः', 'पञ्चमांशः', 'षष्टांशः']
def get(t):
    for k in range(5):
        s = subprocess.run(['curl', '-s', '-A', U, 'https://sa.wikisource.org/w/index.php?action=raw&title=' + urllib.parse.quote(t)], capture_output=True, text=True).stdout
        if s and not s.lstrip().startswith('<!DOCTYPE'): return s
        time.sleep(20 * (k + 1))
    raise SystemExit('fail ' + t)
idx = {}
for ai, a in enumerate(ANSH, 1):
    base = 'विष्णुपुराणम्/' + a
    links = re.findall(r'\[\[/([^|\]]+)', get(base)); time.sleep(2)
    idx[ai] = links
    for ci, l in enumerate(links, 1):
        f = os.path.join(O, f'{ai}_{ci:02d}.txt')
        if os.path.exists(f): continue
        open(f, 'w', encoding='utf-8').write(get(base + '/' + l)); time.sleep(2.5)
json.dump(idx, open(os.path.join(O, 'index.json'), 'w'), ensure_ascii=False)
print('done', {k: len(v) for k, v in idx.items()})
