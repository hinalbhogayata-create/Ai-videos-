"""BPHS अध्याय 'next' कड़ी के सहारे क्रम से — fetch_chain.py <out-dir> <start-file> <count>"""
import sys, os, re, time, urllib.parse, subprocess
O, start, cnt = sys.argv[1], sys.argv[2], int(sys.argv[3])
U = "NiyatiGranthalaya/1.0 (offline reader)"
D = '०१२३४५६७८९'
def raw(t):
    for k in range(6):
        s = subprocess.run(['curl', '-s', '-A', U, 'https://sa.wikisource.org/w/index.php?action=raw&title=' + urllib.parse.quote(t)], capture_output=True, text=True).stdout
        if s and '{{header' in s: return s
        time.sleep(30 * (k + 1))
    raise SystemExit('fail ' + t)
s = open(start, encoding='utf-8').read()
for _ in range(cnt):
    m = re.search(r'\|\s*next\s*=\s*\[\[([^\]|]+)', s)
    if not m: break
    t = 'बृहत्पाराशरहोराशास्त्रम्/' + m.group(1).strip()
    n = int(''.join(str(D.index(c)) for c in re.search(r'अध्यायः\s*([०-९]+)', t).group(1)))
    f = os.path.join(O, f'bphs{n:02d}.txt')
    if os.path.exists(f) and '{{header' in open(f, encoding='utf-8').read(): s = open(f, encoding='utf-8').read(); continue
    time.sleep(6); s = raw(t); open(f, 'w', encoding='utf-8').write(s); print(n, len(s), t, flush=True)
