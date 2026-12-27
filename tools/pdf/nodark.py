#!/usr/bin/env python3
"""हर PDF बनाने वाले पेज में <head> की शुरुआत में /kundli/js/nodark.js — Dark Mode में भी PDF सामान्य। Idempotent.
Usage: nodark.py <gh-pages worktree>"""
import glob, hashlib, os, re, shutil, sys
G = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
shutil.copyfile(f'{HERE}/nodark.js', f'{G}/kundli/js/nodark.js')
V = hashlib.sha1(open(f'{HERE}/nodark.js', 'rb').read()).hexdigest()[:8]
TAG = f'<script src="/kundli/js/nodark.js?v={V}"></script>'
RXT = re.compile(r'<script src="/kundli/js/nodark\.js[^"]*"></script>\n?')
n = 0
for p in glob.glob(f'{G}/**/*.html', recursive=True):
    if '/.git/' in p: continue
    t = open(p, encoding='utf-8').read()
    if not re.search(r'html2canvas|npdf\.js|extras\.js|book\.js', RXT.sub('', t)): continue
    t2 = RXT.sub('', t); m = re.search(r'<head[^>]*>', t2)
    if not m: continue
    t2 = t2[:m.end()] + '\n' + TAG + t2[m.end():]
    if t2 != t: open(p, 'w', encoding='utf-8').write(t2); n += 1
print('nodark', V, 'pages', n)
