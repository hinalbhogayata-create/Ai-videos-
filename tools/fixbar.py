#!/usr/bin/env python3
"""Site-wide: floating "⋯" menu (.nbar) — only the visible button / open menu take taps, so the
container's invisible box never blocks links or buttons beneath it; page buttons in the same
bottom-right corner (↑ top, A+/A−) move up above it. Idempotent. Usage: fixbar.py <gh-pages worktree>"""
import glob, re, sys
G = sys.argv[1]
TAG = '<style id="nbpe">.nbar{pointer-events:none!important}.nbar>.nb-t,.nbar.open>.nb-m{pointer-events:auto!important}button.top#up,.size-controls{bottom:calc(76px + env(safe-area-inset-bottom))!important}</style>'
n = 0
for f in glob.glob(G + '/**/*.html', recursive=True):
    if '/.git/' in f: continue
    s = open(f, encoding='utf-8').read()
    if 'class="nbar' not in s or '</head>' not in s: continue
    t = re.sub(r'<style id="nbpe">.*?</style>', '', s).replace('</head>', TAG + '</head>', 1)
    if t != s: open(f, 'w', encoding='utf-8').write(t); n += 1
print('fixbar', n)
