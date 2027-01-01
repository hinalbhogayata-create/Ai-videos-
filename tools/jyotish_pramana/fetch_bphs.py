"""बृहत्पाराशरहोराशास्त्र के अध्याय sa.wikisource से (raw) — उपयोग: fetch_bphs.py <out-dir> <अध्याय-संख्याएँ...>"""
import sys, os, re, time, urllib.parse, subprocess
O = sys.argv[1]; os.makedirs(O, exist_ok=True)
U = "NiyatiGranthalaya/1.0 (offline reader)"
def raw(t):
    for k in range(5):
        s = subprocess.run(['curl', '-s', '-A', U, 'https://sa.wikisource.org/w/index.php?action=raw&title=' + urllib.parse.quote(t)], capture_output=True, text=True).stdout
        if s and not s.lstrip().startswith('<!DOCTYPE'): return s
        time.sleep(20 * (k + 1))
    raise SystemExit('fail ' + t)
idx = raw('बृहत्पाराशरहोराशास्त्रम्'); time.sleep(3)
links = dict((int(a), b) for a, b in re.findall(r'\[\[बृहत्पाराशरहोराशास्त्र (\d+)\|([^\]]+)\]\]', idx))
for n in map(int, sys.argv[2:]):
    f = os.path.join(O, f'bphs{n:02d}.txt')
    if os.path.exists(f) and os.path.getsize(f) > 500: continue
    s = raw(f'बृहत्पाराशरहोराशास्त्र {n:02d}'); time.sleep(3)
    m = re.search(r'#(?:पुनर्निदेशन|REDIRECT)\s*\[\[([^\]]+)\]\]', s)
    if m: s = raw(m.group(1)); time.sleep(3)
    open(f, 'w', encoding='utf-8').write(s); print(n, len(s), links.get(n, '')[:40], flush=True)
