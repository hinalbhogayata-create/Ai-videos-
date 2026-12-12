#!/usr/bin/env python3
"""Dakshin puja paddhati: authentic shodashopachara order + separate abhisheka mantras (vedokta + puranokta)
+ deity-specific sukta abhisheka (Purusha/Shri, Rudram, Lalita Sahasranama).
Usage: patch.py <gh-pages worktree>   (idempotent: renderPuja is replaced, constants re-inserted)"""
import sys, os, re, html, json
G = sys.argv[1] + '/granthalaya/'
HERE = os.path.dirname(os.path.abspath(__file__))
p = G + 'dakshin-puja-paddhati/index.html'
t = open(p, encoding='utf-8').read()

# Lalita Sahasranama text from the Shrichakra granth (same site)
s = open(G + 'shrichakra-nityarchan/index.html', encoding='utf-8').read()
i = s.index('॥ अथ श्रीललितासहस्रनामस्तोत्रम् ॥')
j = s.index('सम्पूर्णम् ॥', i) + len('सम्पूर्णम् ॥')
x = html.unescape(re.sub(r'<[^>]+>', '\n', s[i:j]))
x = re.sub(r'[ \t]+\n', '\n', x)
x = re.sub(r'\n\s*\n+', '\n', x).strip()
x = re.sub(r'\s*\n(॥ [०-९]+ ॥)', r' \1', x)          # verse number on the same line
x = re.sub(r'(॥ [०-९]+ ॥)\n', r'\1\n\n', x)          # blank line between verses
assert x.count('॥') > 300, 'LSN too short'
LSN = 'const LSN=' + json.dumps(x, ensure_ascii=False) + ';\n'

R = open(os.path.join(HERE, 'render.js'), encoding='utf-8').read()
a = t.index('/*dk-new*/') if '/*dk-new*/' in t else t.index('function renderPuja(){')
b = t.index('\nfunction render(){', a)
t = t[:a] + '/*dk-new*/' + LSN + R + t[b:]
t = t.replace('<!--dk-new-->', '')

# step labels 〔वेदोक्त〕 → badge
old = '<p class="sh">${esc(s[1])}</p>'
if old in t:
    t = t.replace(old, '<p class="sh">${esc(s[1]).replace(/〔([^〕]+)〕\\n?/g,\'<span class="lb">$1</span>\')}</p>', 1)
css = ('<style id="dkNew">.step .sh .lb{display:table;margin:2px 0 3px;padding:0 9px;border-radius:999px;font:600 12px/1.7 Mukta,sans-serif;'
       'background:color-mix(in srgb,var(--red) 12%,var(--paper));color:var(--red)}h4.sub{font-family:Mukta,sans-serif;font-weight:700;font-size:17px;'
       'color:var(--red);margin:18px 0 6px;padding-top:8px;border-top:1px dashed var(--line)}details.suk{margin:6px 0 0;grid-column:2/4}details.suk summary{cursor:pointer;'
       'color:var(--red);font:600 14px/1.6 Mukta,sans-serif}details.suk .sh{max-height:none}</style>')
t = re.sub(r'<style id="dkNew">.*?</style>', '', t, flags=re.S)
t = t.replace('</head>', css + '</head>', 1)
t = t.replace('हर देवता का अपना ध्यान, अभिषेक, षोडशोपचार, पूरी १०८ नामावली और अलग मन्त्रपुष्पाञ्जलि यहाँ पहले से भरी है।',
              'शास्त्रीय षोडशोपचार क्रम — ध्यान, आवाहन, आसन, पाद्य, अर्घ्य, आचमनीय, फिर स्नान व अभिषेक (हर द्रव्य के वेदोक्त व पुराणोक्त मन्त्र, देवता-विशेष सूक्त अभिषेक), वस्त्र से नीराजन तक। हर देवता की पूरी १०८ नामावली व मन्त्रपुष्पाञ्जलि सहित।')
open(p, 'w', encoding='utf-8').write(t)
print('dakshin ok', len(t))
