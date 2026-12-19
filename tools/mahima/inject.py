#!/usr/bin/env python3
"""पूजा-महिमा फ़ोल्डर: हर पूजा की शुरुआत में बन्द (details) फ़ोल्डर — Why / Purpose / How / Glory,
English text with the Gujarati pronunciation under every word (like the Vivah Paddhati).
Usage: inject.py <gh-pages dir>   (idempotent; run by au.py)"""
import sys, os, re, json, html
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from content import M
G = sys.argv[1] + '/granthalaya/'
D = json.load(open(os.path.join(HERE, 'gu.json'), encoding='utf-8'))
P = '.,;:!?()“”"‘’\'—–-'
def gu(tok):
    a = len(tok) - len(tok.lstrip(P)); b = len(tok.rstrip(P))
    lead, core, trail = tok[:a], tok[a:b], tok[b:]
    if not core: return tok
    g = D.get(core.lower())
    if g is None: raise SystemExit('no Gujarati for: ' + core)
    return lead + g + trail
def wl(text):
    out = []
    for w in text.split():
        parts = w.split('—')
        for i, p in enumerate(parts):
            t = p + ('—' if i < len(parts) - 1 else '')
            if not t: continue
            out.append(f'<span class="mh-w"><span class="mh-en">{html.escape(t)}</span><span class="mh-gu">{html.escape(gu(t))}</span></span>')
    return '<div class="mh-wl">' + ''.join(out) + '</div>'
def block(k):
    title, secs = M[k]
    body = f'<div class="mh-t">{wl(title)}</div>' + ''.join(f'<div class="mh-h">{wl(h)}</div>{wl(x)}' for h, x in secs)
    return (f'<details class="mahima"><summary><span class="mh-i">🪔</span><span class="mh-s"><b>Why this Puja? · Mahima</b>'
            f'<small>English · ગુજરાતી ઉચ્ચારણ — खोलने के लिए दबाएँ</small></span><span class="mh-c">▾</span></summary><div class="mh-b">{body}</div></details>')
CSS = ('<style id="mhCss">.mahima{margin:12px auto;max-width:760px;border:1px solid #e0c27a;border-radius:14px;background:#fffaf0;color:#1e2b4a;text-align:left}'
       '.mahima>summary{cursor:pointer;list-style:none;display:flex;align-items:center;gap:10px;padding:12px 14px;font-family:Mukta,system-ui,sans-serif;color:#7a1f1f}'
       '.mahima>summary::-webkit-details-marker{display:none}.mh-i{font-size:22px}.mh-s{flex:1;display:flex;flex-direction:column;line-height:1.35}.mh-s b{font-size:16px}.mh-s small{font-size:13px;color:#9a3a0a;font-weight:500}'
       '.mh-c{transition:transform .2s}.mahima[open] .mh-c{transform:rotate(180deg)}.mh-b{padding:4px 14px 14px;border-top:1px dashed #e0c27a}'
       '.mh-wl{display:flex;flex-wrap:wrap;gap:6px 9px;margin:6px 0}.mh-w{display:inline-flex;flex-direction:column;align-items:center;line-height:1.3}'
       '.mh-en{font:16px/1.35 Georgia,"Times New Roman",serif;color:#1e2b4a}.mh-gu{font:14px/1.3 "Noto Sans Gujarati","Shruti",sans-serif;color:#9a3a0a}'
       '.mh-t .mh-en{font-weight:700;font-size:18px;color:#7a1f1f}.mh-h{margin-top:12px}.mh-h .mh-en{font-weight:700;color:#b3122e}'
       '@media (prefers-color-scheme:dark){.mahima{background:#2a1a12;color:#f3e6d0}.mh-en{color:#f3e6d0}.mh-gu{color:#f2b26b}}'
       '@media print{.mahima{break-inside:avoid}}</style>')
def strip(t):
    t = re.sub(r'<!--mahima:[^>]*-->.*?<!--/mahima-->', '', t, flags=re.S)
    t = re.sub(r'<style id="mhCss">.*?</style>', '', t, flags=re.S)
    t = re.sub(r'<script id="mhData">.*?</script>', '', t, flags=re.S)
    return t
def put(t, k, at):
    return t[:at] + f'<!--mahima:{k}-->' + block(k) + '<!--/mahima-->' + t[at:]
n = 0
# 1) संस्कार पद्धति — हर संस्कार के header के बाद
f = G + 'sanskar-paddhati/index.html'; t = strip(open(f, encoding='utf-8').read())
for k in M:
    i = t.find(f'id="v-{k}"')
    if i < 0: continue
    j = t.index('</header>', i) + len('</header>'); t = put(t, k, j); n += 1
t = t.replace('</head>', CSS + '</head>', 1); open(f, 'w', encoding='utf-8').write(t)
# 2) दक्षिण भारतीय पूजा — render.js पढ़ता है window.MAHIMA[deity]
f = G + 'dakshin-puja-paddhati/index.html'; t = strip(open(f, encoding='utf-8').read())
data = {k: block(k) for k in ('ayyappa', 'murugan', 'venkatesha', 'lalita')}
t = t.replace('</head>', CSS + '<script id="mhData">window.MAHIMA=' + json.dumps(data, ensure_ascii=False).replace('</', '<\\/') + ';</script></head>', 1)
open(f, 'w', encoding='utf-8').write(t); n += 4
# 3) अन्य पूजा ग्रन्थ
def after(t, start, close):
    i = t.index(start); return t.index(close, i) + len(close)
for page, k, fn in [('markandeya-pujan', 'markandeya', lambda t: after(t, '<section class="gvb"', '</section>')),
                    ('nitya-tarpan-vidhi', 'tarpan', lambda t: after(t, '<section class="gvb"', '</section>')),
                    ('tulsi-vivah-pujan', 'tulsi-vivah', lambda t: t.index('<article class="doc">') + len('<article class="doc">')),
                    ('shrichakra-nityarchan', 'shrichakra', lambda t: after(t, '<header class="ghero"', '</header>'))]:
    f = G + page + '/index.html'; t = strip(open(f, encoding='utf-8').read())
    t = put(t, k, fn(t)); t = t.replace('</head>', CSS + '</head>', 1)
    open(f, 'w', encoding='utf-8').write(t); n += 1
print('mahima ->', n)
