#!/usr/bin/env python3
"""granthalaya/tripurasundari-pujakalpa/ — श्रीमहात्रिपुरसुन्दरीपूजाकल्पः (वाविळ्ळ, मद्रास, 1952) अक्षरशः।
pages/pNNN.txt (PDF पृष्ठ NNN, मूल पृष्ठ = NNN-12) से; चिह्न README.md में।
ढाँचा shrividya/build.py जैसा (shrimad-bhagavat टेम्पलेट, वही लॉक)। Usage: build.py <gh-pages worktree>"""
import sys, os, re, json, glob
H = os.path.dirname(os.path.abspath(__file__)); G = sys.argv[1]
D = '०१२३४५६७८९'; dv = lambda x: ''.join(D[int(c)] if c.isdigit() else c for c in str(x))
# (PDF पृष्ठ, शीर्षक-अंश, नया भाग या None, प्रसंग-नाम)
SPLIT = [
 (13, 'कवचम्', ('न्यासप्रकरणम्', 'कवच, मातृका एवं चक्रादि न्यास'), 'श्रीमहात्रिपुरसुन्दरीकवचम्'),
 (16, 'मुन्यादिन्यासः', None, 'मुन्यादिन्यास एवं बहिर्मातृका'),
 (20, 'अन्तर्मातृका', None, 'अन्तर्मातृकान्यास'),
 (21, 'करशुद्धिन्यासः', None, 'करशुद्धि, आत्मरक्षा, चतुरासन, बाला-षडङ्ग न्यास'),
 (23, 'वाग्देवतान्यासः', None, 'वाग्देवता, मूलविद्या, तत्त्व न्यास'),
 (24, 'न्तश्चक्रन्यासः', None, 'अन्तश्चक्र एवं बहिश्चक्र न्यास'),
 (26, 'कामेश्वर्यादिन्यासः', None, 'कामेश्वर्यादि, षोडशाक्षरी, सम्मोहन न्यास'),
 (28, 'संहारन्यासः', None, 'संहार, सृष्टि, स्थिति न्यास'),
 (31, 'पूजाकल्पप्रारम्भः', ('श्रीदेवीपूजाकल्पः — पूर्वाङ्ग', 'प्रारम्भ, भूतशुद्धि, कलश, सामान्य व विशेष अर्घ्य'), 'पूजा-प्रारम्भ (घण्टा, गणेश, सङ्कल्प, मन्दिरपूजा)'),
 (35, 'भूतशुद्धिः', None, 'भूतशुद्धिः'),
 (36, 'वर्धनीकलश', None, 'वर्धनीकलश-स्थापन एवं शुद्धिसंस्कार'),
 (39, 'सामान्यार्घ्यविधिः', None, 'सामान्यार्घ्यविधिः'),
 (43, 'विशेषार्घ्यविधिः', None, 'विशेषार्घ्यविधिः (पञ्चदश ऋचः सहित)'),
 (53, 'पुरश्चरणखण्ड', ('पुरश्चरणखण्डः — षडाम्नाय मन्त्र', 'पूर्व, दक्षिण, पश्चिम, उत्तर, ऊर्ध्व, अनुत्तर आम्नाय'), 'पूर्वाम्नायः'),
 (57, 'दक्षिणाम्नायः', None, 'दक्षिणाम्नायः'),
 (63, 'पश्चिमाम्नायः', None, 'पश्चिमाम्नायः'),
 (73, 'उत्तराम्नायः', None, 'उत्तराम्नायः'),
 (78, 'ऊर्ध्वाम्नायः', None, 'ऊर्ध्वाम्नायः'),
 (80, 'अनुत्तराम्नायः', None, 'अनुत्तराम्नायः'),
 (84, 'ध्यानश्लोकाः', ('श्रीदेवीपूजा — ध्यान से नवावरण', 'ध्यान, आवाहन, उपचार, चतुरायतन, नवावरणार्चन'), 'ध्यान, आवाहन, प्राणप्रतिष्ठा, चतुःषष्टि उपचार'),
 (89, 'चतुरायतनपूजाविधिः', None, 'चतुरायतनपूजा (गणपति, सूर्य, विष्णु, शिव)'),
 (94, 'अथावरणार्चनम्', None, 'प्रथमावरणार्चनम् (त्रिकोण, तिथिनित्या, गुरुमण्डल, भूपुर)'),
 (99, 'द्वितीयावरणार्चनम्', None, 'द्वितीयावरणार्चनम्'),
 (99, 'तृतीयावरणार्चनम्', None, 'तृतीयावरणार्चनम्'),
 (100, 'तुरीयावरणार्चनम्', None, 'चतुर्थ (तुरीय) आवरणार्चनम्'),
 (101, 'पञ्चमावरणार्चनम्', None, 'पञ्चमावरणार्चनम्'),
 (102, 'षष्ठावरणार्चनम्', None, 'षष्ठावरणार्चनम्'),
 (102, 'सप्तमावरणार्चनम्', None, 'सप्तमावरणार्चनम्'),
 (103, 'ष्टमावरणार्चनम्', None, 'अष्टमावरणार्चनम्'),
 (104, 'नवमावरणार्चनम्', None, 'नवमावरणार्चनम्'),
 (105, 'पञ्चपञ्चिकापूजाविधिः', ('उत्तराङ्ग — पञ्चपञ्चिका से विसर्जन', 'पञ्चपञ्चिका, षड्दर्शन, नैवेद्य, बलि, आरती, विसर्जन, नित्यपूजा'), 'पञ्चपञ्चिका-पूजा (लक्ष्मी, कोश, कल्पलता, कामदुघा, रत्न)'),
 (109, 'षड्दर्शनविद्या', None, 'षड्दर्शनविद्या एवं दण्डनाथादि नामानि'),
 (111, 'घण्टानादं', None, 'घण्टानाद, गन्धादि उपचार, नैवेद्य, कर्पूरारती'),
 (114, 'भूतबलिः', None, 'भूतबलि, दीपमन्त्र, कर्पूरारती, पुष्पाञ्जलि'),
 (117, 'कुमारीपूजा', None, 'कुमारी-सुवासिनी पूजा, कामकलाध्यान, समर्पण, विसर्जन, शान्तिस्तव'),
 (121, 'देवीनित्यपूजाविधानम्', None, 'देवीनित्यपूजाविधानम् (संक्षिप्त)'),
 (126, 'श्रीविद्यादीपिका', ('श्रीविद्यादीपिका', 'अगस्त्य-विरचित पञ्चदशी-व्याख्या · शुद्धिपत्र'), 'श्रीविद्यादीपिका (पञ्चदशी-अर्थ)'),
 (132, 'शुद्धिपत्रम्', None, 'शुद्धिपत्रम् (मूल प्रकाशक का)'),
]
DAYS = []; P = None; si = 0; nsh = 0
def flush(buf):
    global nsh
    if not buf: return
    k, ls = buf[0], buf[1]
    if k == 'v': P['b'].append({'k': 'sh', 'g': 1, 't': '\n'.join(ls), 'r': buf[2]}); nsh += 1
    elif k == 'tb': P['b'].append({'k': 'tb', 'rows': ls})
    elif k == 'ln': P['b'].append({'k': 'ln', 't': '\n'.join(ls)})
    buf.clear()
files = sorted(glob.glob(f'{H}/pages/p[0-9][0-9][0-9].txt'))
assert len(files) == 120, len(files)
buf = []; pre = []
for f in files:
    pn = int(os.path.basename(f)[1:4]); bp = pn - 12
    lines = [l.rstrip() for l in open(f, encoding='utf-8')]
    pgmark = True
    for ln in lines:
        if not ln.strip(): continue
        if ln.startswith('## '):
            t = ln[3:].strip()
            if si < len(SPLIT) and SPLIT[si][0] == pn and SPLIT[si][1] in t:
                flush(buf)
                _, _, part, nm = SPLIT[si]; si += 1
                if part: DAYS.append({'n': part[0], 'd': part[1], 'ps': []})
                P = {'id': f'p{len(DAYS)}-{len(DAYS[-1]["ps"]) + 1}', 't': nm, 'ref': f'मूल पृष्ठ {dv(bp)} से', 'b': []}
                DAYS[-1]['ps'].append(P)
                if pre: P['b'] = pre; pre = []
                if pgmark: P['b'].append({'k': 'pg', 't': dv(bp)}); pgmark = False
                P['b'].append({'k': 'h', 't': t}); continue
        if P is None:  # p013 का आरम्भिक मङ्गल — पहले प्रसंग में जोड़ें
            if pgmark: pre.append({'k': 'pg', 't': dv(bp)}); pgmark = False
            pre.append({'k': 'p', 't': ln}); continue
        if pgmark: flush(buf); P['b'].append({'k': 'pg', 't': dv(bp)}); pgmark = False
        if ln.startswith('### ') or ln.startswith('## '):
            flush(buf); P['b'].append({'k': 'h', 't': ln.split(' ', 1)[1].strip()})
        elif ln.startswith('> '):
            if buf and buf[0] != 'v': flush(buf)
            if not buf: buf += ['v', [], f'मूल पृ. {dv(bp)}']
            buf[1].append(ln[2:].strip())
        elif ln.startswith('|'):
            if buf and buf[0] != 'tb': flush(buf)
            if not buf: buf += ['tb', []]
            buf[1].append([c.strip() for c in ln.strip().strip('|').split('|')])
        elif ln.startswith(',, ') or ln == ',,':
            if buf and buf[0] == 'ln': buf[1].append(ln)
            else:
                prev = None
                if buf: flush(buf)
                if P['b'] and P['b'][-1]['k'] == 'p': prev = P['b'].pop()['t']
                buf += ['ln', ([prev] if prev else []) + [ln]]
        elif ln.startswith('! '):
            flush(buf); P['b'].append({'k': 'nt', 't': ln[2:].strip()})
        elif ln.startswith('@ '):
            flush(buf); P['b'].append({'k': 'lbl', 't': ln[2:].strip()})
        else:
            flush(buf); P['b'].append({'k': 'p', 't': ln})
flush(buf)
assert si == len(SPLIT), ('split मिले नहीं', si, SPLIT[si] if si < len(SPLIT) else '')
intro = {'id': 'parichay', 't': 'परिचय — यह ग्रन्थ एवं इस संस्करण के नियम', 'ref': 'पोर्टल-टिप्पणी', 'b': [
 {'k': 'nt', 't': 'ग्रन्थ: श्रीमहात्रिपुरसुन्दरीपूजाकल्पः — श्रीविद्या-उपासना की सम्पूर्ण पद्धति (न्यास, पूजा-कल्प, पुरश्चरण-खण्ड के षडाम्नाय मन्त्र, नवावरणार्चन, उत्तराङ्ग) तथा अन्त में अगस्त्य-विरचित श्रीविद्यादीपिका। प्रकाशक: वावि़ळ्ळ रामस्वामि शास्त्रुलु एण्ड सन्स, मद्रास; संशोधित संस्करण 1952; सम्पादक: के. रामचन्द्र अय्यर।'},
 {'k': 'nt', 't': 'यह पाठ पुस्तक के पृष्ठ-चित्रों (archive.org पर उपलब्ध स्कैन) को देखकर अक्षरशः लिखा गया है — शब्द, बीज, संक्षेप-चिह्न (३, पा, ",,", "+", क ५ / ह ६ / स ४ आदि) और छपाई की भूलें भी जैसी छपी हैं वैसी ही रखी गयी हैं। हमने कोई अर्थ या मन्त्र अपनी ओर से नहीं जोड़ा। "…" = छपाई में अस्पष्ट/नष्ट अक्षर। पीले "टिप्पणी" खानों में केवल लिप्यन्तरण-सम्बन्धी सूचना है। प्रत्येक पृष्ठ के आरम्भ में मूल पुस्तक की पृष्ठ-संख्या दी है ताकि पुस्तक से मिलान हो सके।'},
 {'k': 'nt', 't': 'सम्पादक की अंग्रेज़ी भूमिका (पृष्ठ i–x) सम्मिलित नहीं की गयी। जहाँ बीजाक्षर बहुत छोटे/धुंधले छपे हैं वहाँ टिप्पणी दी है — ऐसे स्थलों को गुरु-परम्परा/अन्य शुद्ध प्रति से अवश्य मिलाएँ। मन्त्र-दीक्षा एवं पूजा सद्गुरु के मार्गदर्शन में ही करें।'}]}
DAYS.insert(0, {'tab': 'परिचय', 'n': 'परिचय', 'd': 'ग्रन्थ, संस्करण एवं लिप्यन्तरण-नियम', 'ps': [intro]})
# ---- टेम्पलेट
src = open(f'{G}/granthalaya/shrimad-bhagavat/index.html', encoding='utf-8').read()
j = src.find('const DAYS='); _, end = json.JSONDecoder().raw_decode(src[j + 11:])
s = src[:j] + 'const DAYS=' + json.dumps(DAYS, ensure_ascii=False, separators=(',', ':')) + src[j + 11 + end:]
for tid in ('sdData', 'shData'): s = re.sub(r'<script id="%s">.*?</script>' % tid, '', s, flags=re.S)
for tid in ('sdCss', 'shCss'): s = re.sub(r'<style id="%s">.*?</style>' % tid, '', s, flags=re.S)
OLD = "function blk(b){return blk0(b)+((b.k==='sh'||b.k==='ad')&&b.r&&window.sdBox?(window.shBox?shBox(b.r):'')+sdBox(b.r):'')}"
assert OLD in s
s = s.replace(OLD, "function blk(b){if(b.k==='pg')return `<div class=\"pkpg\">मूल पृष्ठ ${esc(b.t)}</div>`;"
  "if(b.k==='p')return `<p class=\"pkp\">${esc(b.t)}</p>`;"
  "if(b.k==='ln')return `<div class=\"pkln\">${b.t.split('\\n').map(x=>`<div>${esc(x)}</div>`).join('')}</div>`;"
  "if(b.k==='nt')return `<div class=\"pknt\"><b>टिप्पणी (लिप्यन्तरण):</b> ${esc(b.t)}</div>`;"
  "if(b.k==='tb')return `<div class=\"pktbw\"><table class=\"pktb\">${b.rows.map(r=>`<tr>${r.map(c=>`<td>${esc(c)}</td>`).join('')}</tr>`).join('')}</table></div>`;"
  "return blk0(b)}")
s = s.replace('</head>', '<style>.shlok{text-align:center}.pkp{text-align:left!important;font:18px/1.95 "Tiro Devanagari Sanskrit","Noto Serif Devanagari",serif;margin:8px 0;color:light-dark(#2a160c,#ffe9c9);word-break:break-word}'
  '.pkpg{margin:18px 0 6px;font:700 12px/1.4 "Noto Serif Devanagari",serif;color:light-dark(#8a6a3a,#d6b98a);border-top:1px dashed light-dark(#d9c3a0,#5a4a33);padding-top:6px}'
  '.pkln{text-align:left;font:18px/1.9 "Tiro Devanagari Sanskrit",serif;margin:8px 0 8px 6px;color:light-dark(#2a160c,#ffe9c9)}.pkln div{padding-left:4px}'
  '.pknt{text-align:left;margin:8px 0;padding:8px 12px;border-radius:10px;background:light-dark(#fff6d8,#3a3014);border-left:4px solid #c9a227;font:14px/1.7 "Noto Serif Devanagari",serif;color:light-dark(#4a3a10,#f3e2a8)}'
  '.pktbw{overflow-x:auto;margin:8px 0}.pktb{border-collapse:collapse;width:100%;font:17px/1.7 "Tiro Devanagari Sanskrit",serif;color:light-dark(#2a160c,#ffe9c9)}.pktb td{border:1px solid light-dark(#e0cfae,#5a4a33);padding:4px 8px;vertical-align:top}</style></head>', 1)
rep = [('<title>श्रीमद् भागवत सप्ताह अध्ययन', '<title>श्रीमहात्रिपुरसुन्दरीपूजाकल्पः'),
       ('<h1>श्रीमद् भागवत सप्ताह अध्ययन</h1>', '<h1 style="font-size:clamp(28px,8.5vw,56px)">श्रीमहात्रिपुरसुन्दरी<wbr>पूजाकल्पः</h1>'),
       ('<p>सप्ताह कथा — सात दिन, प्रसंगवार श्लोक और उदाहरण</p>', '<p>वाविळ्ळ, मद्रास (1952) संस्करण — अक्षरशः मूल पाठ</p>'),
       ('<p class="title">श्रीमद् भागवत महापुराण</p>', '<p class="title">श्रीमहात्रिपुरसुन्दरीपूजाकल्पः</p>'),
       ('सप्ताह कथा — सात दिन</h2>', 'भाग एवं प्रकरण</h2>'),
       ('पुस्तक के क्रम से — पहले मंगलाचरण एवं स्तोत्र, फिर सात दिवस।', 'पुस्तक के क्रम से — न्यास, पूजाकल्प, पुरश्चरणखण्ड, नवावरण, उत्तराङ्ग, श्रीविद्यादीपिका।'),
       ('>सप्ताह</button>', '>भाग</button>'),
       ("/^day-(\\d)(?:-([a-z-]+))?$/", "/^day-(\\d+)(?:-([a-z0-9-]+))?$/"),
       ("unit=i=>DAYS[i].tab?'स्तोत्र':'प्रसंग'", "unit=i=>'प्रकरण'"),
       ("ORDER=DAYS[L].tab?[L,...DAYS.slice(0,L).map((_,i)=>i)]:DAYS.map((_,i)=>i)", "ORDER=DAYS.map((_,i)=>i)"),
       ("tabOf=(d,i)=>d.tab||('दिन '+(i+1))", "tabOf=(d,i)=>d.tab||('भाग '+i)"),
       ('॥ श्री गणेशाय नमः ॥</div>\n  <h1>', '॥ श्री गणेशाय नमः ॥ श्रीललितायै नमः ॥</div>\n  <h1>')]
for a, b in rep:
    if a in s: s = s.replace(a, b)
    else: print('WARN not found:', a[:50])
s = re.sub(r'<div class="note">.*?</div>', '<div class="note">मूल: श्रीमहात्रिपुरसुन्दरीपूजाकल्पः, वावि़ळ्ळ प्रेस, मद्रास, 1952 (सं. के. रामचन्द्र अय्यर) — पृष्ठ-चित्रों से अक्षरशः। अपनी ओर से कोई अर्थ/मन्त्र नहीं जोड़ा; अस्पष्ट स्थलों पर टिप्पणी है। मन्त्र-दीक्षा एवं उपासना सद्गुरु के मार्गदर्शन में ही करें।</div>', s, count=1, flags=re.S)
s = re.sub(r'<footer class="band">॥ नामसङ्कीर्तनं.*?</footer>', '<footer class="band">॥ शुभम् ॥</footer>', s, count=1, flags=re.S)
s = re.sub(r'<figure class="poster">.*?</figure>', '', s, count=1, flags=re.S)
s = re.sub(r'const C=\[[^\]]*\];', 'const C=["#6e1d1d","#7a1f3d","#5c2a6b","#8a3b12","#2f4f6b","#4a3466","#7a5a12","#24425f","#6a2440"];', s, count=1)
out = f'{G}/granthalaya/tripurasundari-pujakalpa'; os.makedirs(out, exist_ok=True)
for fn in ('app.webmanifest', 'guruji-cutout.webp'):
    p = f'{G}/granthalaya/shrimad-bhagavat/{fn}'
    if os.path.exists(p): open(f'{out}/{fn}', 'wb').write(open(p, 'rb').read())
open(f'{out}/index.html', 'w', encoding='utf-8').write(s)
nps = sum(len(d['ps']) for d in DAYS)
gi = f'{G}/granthalaya/index.html'; g = open(gi, encoding='utf-8').read()
g = re.sub(r'<a class="bk" href="tripurasundari-pujakalpa/">.*?</a>', '', g, flags=re.S)
# नित्य कर्म एवं उपासना विभाग में, श्रीचक्र नित्यार्चन विधि के बाद (आचार्य जी का निर्देश)
m = re.search(r'<a class="bk" href="shrichakra-nityarchan/">(.*?)</a>', g, flags=re.S)
if m:
    card = ('<a class="bk" href="tripurasundari-pujakalpa/"><span class="i">श्री</span><span><b>श्रीमहात्रिपुरसुन्दरी<wbr>पूजाकल्पः</b><small>वाविळ्ळ, मद्रास 1952 · अक्षरशः · न्यास · पूजाकल्प · षडाम्नाय · नवावरण · श्रीविद्यादीपिका</small>'
            '<span class="tg app">ऐप</span><span class="tg">ऑफ़लाइन</span><span class="tg">श्रीविद्या</span></span></a>')
    g = g[:m.end()] + card + g[m.end():]
open(gi, 'w', encoding='utf-8').write(g)
print('built pujakalpa', len(s) // 1024, 'KB · parts', len(DAYS), '· prakaran', nps, '· verse-blocks', nsh, '· card', bool(m))
