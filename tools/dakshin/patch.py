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
VSN_T = open(os.path.join(HERE, 'vsn.txt'), encoding='utf-8').read().strip()   # sa.wikisource (sanskritdocuments) पाठ
assert VSN_T.count('॥१०८॥') == 1, 'VSN incomplete'
LSN += 'const VSN=' + json.dumps(VSN_T, ensure_ascii=False) + ';\n'

# श्रीचक्र नित्यार्चन (संक्षिप्त विधि) के देवी-मानसपूजा श्लोक — ललिता पूजा के हर उपचार में
_t = re.sub(r'<script.*?</script>|<style.*?</style>', '', s, flags=re.S)
_t = re.sub(r'<br\s*/?>', '\n', _t); _t = re.sub(r'</(p|h\d|div|li)>', '\n', _t)
_t = html.unescape(re.sub(r'<[^>]+>', '', _t))
_i = _t.index('॥ संक्षिप्त श्रीचक्र नित्यार्चन विधिः ॥'); _j = _t.index('‹ सपर्याक्रमः', _i)
DMK = {'ध्यानम्': 'dhyana', 'आवाहनम्': 'avahana', 'आसनम्': 'asana', 'पाद्यम्': 'padya', 'अर्घ्यम्': 'arghya', 'आचमनीयम्': 'achamana',
       'मधुपर्कः': 'madhuparka', 'स्नानम्': 'snana', 'वस्त्रम्': 'vastra', 'आभरणानि': 'abharana', 'गन्धम्': 'gandha', 'पुष्पाणि': 'pushpa',
       'धूपम्': 'dhupa', 'दीपम्': 'dipa', 'नैवेद्यम्': 'naivedya', 'नीराजनम्': 'nirajana', 'पुष्पाञ्जलिः': 'pushpanjali', 'वन्दनम्': 'vandana',
       'क्षमाप्रार्थना': 'kshama'}
DMP = {}
for b in re.split(r'\n\s*✿ ', '\n' + _t[_i:_j])[1:]:
    L = [x.strip() for x in b.split('\n') if x.strip()]
    ttl = re.sub(r'^[०-९]+\.\s*', '', L[0]); L = L[1:]
    if L and L[0] == '॥ वैदिक मन्त्र ॥':
        k = 1
        while k < len(L) and not L[k].endswith('॥'): k += 1
        L = L[k + 1:]
    L = [x for x in L if not x.startswith('❖')]
    if ttl in DMK and L: DMP[DMK[ttl]] = '\n'.join(L)
assert len(DMP) == 19, ('DMP', sorted(DMP))
LSN += 'const DMP=' + json.dumps(DMP, ensure_ascii=False) + ';\n'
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
       'color:var(--red);font:600 14px/1.6 Mukta,sans-serif}details.suk .sh{max-height:none}'
       '.pick{font:700 16px/1.5 Mukta,sans-serif;color:var(--red);margin:4px 0 8px}#tabs{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,150px),1fr));gap:10px}#tabs button{min-height:58px;font-size:17px;border-radius:14px}'
       '.dtitle{margin:6px 0 14px;padding:16px 18px;border-radius:14px;background:var(--red);color:#fff}.dtitle small{font:600 13px/1.4 Mukta,sans-serif;opacity:.85}.dtitle h2{color:#fff!important;margin:2px 0 4px;font-size:clamp(22px,6vw,30px)}.dtitle p{margin:0;font:500 14.5px/1.55 Mukta,sans-serif;opacity:.95}'
       '.dend{margin-top:18px;font-weight:600}.mabc{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}.mabc .mini{position:static}.mabc .rec{font-weight:700}.mabc [aria-pressed=true]{background:var(--red);color:#fff}.mabt{margin-top:6px;position:relative}.mabt .sh{padding-top:28px}.mabt .mabcp{position:absolute;right:0;top:0}</style>')
t = re.sub(r'<style id="dkNew">.*?</style>', '', t, flags=re.S)
t = t.replace('</head>', css + '</head>', 1)
t = t.replace('हर देवता का अपना ध्यान, अभिषेक, षोडशोपचार, पूरी १०८ नामावली और अलग मन्त्रपुष्पाञ्जलि यहाँ पहले से भरी है।',
              'शास्त्रीय षोडशोपचार क्रम — ध्यान, आवाहन, आसन, पाद्य, अर्घ्य, आचमनीय, फिर स्नान व अभिषेक (हर द्रव्य के वेदोक्त व पुराणोक्त मन्त्र, देवता-विशेष सूक्त अभिषेक), वस्त्र से नीराजन तक। हर देवता की पूरी १०८ नामावली व मन्त्रपुष्पाञ्जलि सहित।')
t = t.replace('देवता चुनें। शास्त्रीय षोडशोपचार', 'शास्त्रीय षोडशोपचार')
if 'class="pick"' not in t:
    t = t.replace('<div class="tabs" role="tablist" id="tabs"></div>', '<p class="pick">🙏 देवता चुनें — नीचे केवल उसी देवता की सम्पूर्ण पूजा (अभिषेक से महामन्त्र पुष्पाञ्जलि व आशीर्वाद तक) दिखेगी:</p><div class="tabs" role="tablist" id="tabs"></div>', 1)
# महाभिषेक विभाग (पहले "वैदिक सूक्त"): सभी स्तोत्र एक जगह
t = t.replace('<h2>वैदिक सूक्त</h2>', '<h2>महाभिषेक</h2>', 1)
t = re.sub(r'(<section id="sukta"[^>]*><div class="wrap">\n<h2>महाभिषेक</h2>\n<p class="lead">).*?(</p>)',
           r'\1पुरुषसूक्त, श्रीसूक्त, श्रीरुद्र (नमकम्–चमकम्), श्री ललिता सहस्रनाम और श्री विष्णु सहस्रनाम — सब एक जगह। खोलने के लिए नाम पर दबाएँ। हर पूजा के अभिषेक में भी “📁 अभिषेक मन्त्र” फ़ोल्डर से चुनकर पढ़ सकते हैं।\2', t, 1, flags=re.S)
if 'id="vs-lsn"' not in t:
    i = t.index('<section id="sukta"'); j = t.index('</div></section>', i)
    add = ('<details class="ash vs" id="vs-lsn"><summary><span class="vsn">श्री ललिता सहस्रनाम स्तोत्रम्</span><small>Lalita Sahasranama · ब्रह्माण्ड पुराण — श्रीचक्राभिषेक, देवी पूजा</small><button class="mini vsc" type="button">कॉपी</button></summary>\n<p class="sh vsh vs-fill" data-k="lsn"></p></details>\n'
           '<details class="ash vs" id="vs-vsn"><summary><span class="vsn">श्री विष्णु सहस्रनाम स्तोत्रम्</span><small>Vishnu Sahasranama · महाभारत अनुशासन पर्व — विष्णु/वेङ्कटेश्वर अभिषेक</small><button class="mini vsc" type="button">कॉपी</button></summary>\n<p class="sh vsh vs-fill" data-k="vsn"></p></details>\n')
    t = t[:j] + add + t[j:]
t = t.replace('<a href="#vidhi">पूजा विधान</a><a href="#ayyappa">', '<a href="#vidhi">पूजा विधान</a><a href="#sukta">महाभिषेक</a><a href="#ayyappa">', 1)
# सीधे शॉर्टकट: अभिषेकम् (चुने देवता का स्नान-अभिषेक अध्याय) और महामन्त्र पुष्पाञ्जलि
if 'href="#mpush"' not in t:
    t = t.replace('<a href="#vidhi">पूजा विधान</a>', '<a href="#vidhi">पूजा विधान</a><a href="#ch4">अभिषेकम्</a><a href="#mpush">महामन्त्र पुष्पाञ्जलि</a>', 1)
t = t.replace('<a href="#lalita">ललिता</a><a href="#sukta">वैदिक सूक्त</a>', '<a href="#lalita">ललिता</a>', 1)
open(p, 'w', encoding='utf-8').write(t)
print('dakshin ok', len(t))
