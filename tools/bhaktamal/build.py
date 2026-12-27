#!/usr/bin/env python3
"""granthalaya/bhaktamal/ — श्रीभक्तमाल: श्रीनाभादास जी कृत मूल (छप्पय/दोहे) + श्रीप्रियादास जी कृत
भक्तिरसबोधिनी टीका (कवित्त)। प्रत्येक भक्त: नाम-मुद्रा → मूल पद → टीका-कवित्त (चरित्र)।
डेटा: bm.json (verse/blocks/assign/merge से; केवल प्राचीन पद्य — आधुनिक गद्य-टिप्पणी नहीं)
ढाँचा: granthalaya/shrimad-bhagavat/index.html । Usage: build.py <gh-pages worktree>"""
import sys, os, re, json
H = os.path.dirname(os.path.abspath(__file__)); G = sys.argv[1]
D = '०१२३४५६७८९'; dv = lambda x: ''.join(D[int(c)] if c.isdigit() else c for c in str(x))
B = json.load(open(f'{H}/bm.json', encoding='utf-8'))
MC = {int(k): v for k, v in B['c'].items()}; KV = {int(k): v for k, v in B['k'].items()}
VT = json.load(open(f'{H}/vt.json', encoding='utf-8')); VK = {int(k): v for k, v in VT['k'].items()}; VC = {int(k): v for k, v in VT['c'].items()}
def vclean(t):
    def ok(x):
        if re.fullmatch(r'[।॥,;!?”“"\'()]+', x): return True
        if re.search(r'[a-zA-Z0-9]', x): return False
        core = re.sub(r'[^\u0900-\u097F]', '', x)
        if not re.search(r'[\u0905-\u0939]', core): return False          # कोई अक्षर नहीं (केवल अंक/मात्रा)
        if re.fullmatch(r'[०-९]+', core): return False
        if re.search(r'[ािीुूेैोौ्]{2,}|ं्|्ं|(.)\1\1|^[ओऊखअ]{2,}|^[ािीुूेैोौंँ्]', core): return False
        return True
    t = ' '.join(x for x in t.split() if ok(x))
    t = re.sub(r'\s*\|\s*', '। ', t); t = re.sub(r'\s+([।,;!?])', r'\1', t)
    return t
VTAG = "चरित्र-कथा — वार्त्तिक तिलक (श्रीसीतारामशरण भगवानप्रसाद 'रूपकला' जी, सन् १९०४)"
devr = lambda s: len(re.findall(r'[\u0900-\u097F]', s)) / max(1, len(re.sub(r'[\s\W]', '', s)))
def ctitle(t):
    t = re.sub(r'[^\u0900-\u097F\s,\-–()]', '', t or '').strip(' ,-–()')
    t = re.sub(r'\s+[\u0900-\u097F]$', '', t); t = re.sub(r'\s*की कथा$', '', t).strip()
    return t if len(t) >= 4 and devr(t) > .9 and not re.search(r'(.)\1\1', t) else ''
def cline(l):
    l = re.sub(r'[^\u0900-\u097F\s,;!?\'"“”‘’()\-—.॥।]', '', l)
    l = re.sub(r'\s+([,;!?।॥])', r'\1', l); l = re.sub(r'\s+', ' ', l).strip(' .-')
    l = re.sub(r'॥\s*।|।\s*॥|॥\s*॥', '॥', l); l = re.sub(r'।\s*।', '।', l)
    return l
def vlines(ls, n=None):
    out = [cline(x) for x in ls if devr(x) > .8 and len(cline(x)) > 6]
    if out and n is not None:
        out[-1] = re.sub(r'[।॥\s]*$', '', out[-1]) + f' ॥{dv(n)}॥'
    return out
def name_of(n, x):
    t = ctitle(x['title'])
    if t and not re.search(r'छप्पय|मूल|मठाळ|मङ्गलाचरण', t): return t
    w = re.sub(r'[।॥(),]', '', vlines(x['lines'])[0] if vlines(x['lines']) else '').split()
    return ' '.join(w[:4]) + '…' if w else f'मूल पद {dv(n)}'
# कवित्त → मूल पद (कवित्त उस पद के बाद आता है जिसकी टीका है)
KBY = {}
for k, v in KV.items(): KBY.setdefault(v['c'], []).append(k)
def kblocks(c):
    out = []
    for k in sorted(KBY.get(c, [])):
        ls = vlines(KV[k]['lines'][-4:], k)
        if len(ls) >= 2:
            out.append({'k': 'sh', 'g': 1, 'h': f'टीका · कवित्त {dv(k)}', 't': '\n'.join(ls), 'r': f'श्रीभक्तमाल, प्रियादास टीका, कवित्त {dv(k)}'})
            if k in VK: out.append({'k': 'vt', 'h': 'कथा — कवित्त ' + dv(k) + ' का वार्त्तिक', 't': vclean(VK[k])})
    return out
GR = [(1, 4, 'मङ्गलाचरण', 'टीकाकार एवं मूलकार का मङ्गलाचरण, भक्तमाल की महिमा'),
      (5, 12, 'अवतार एवं महाभागवत', 'चौबीस अवतार, चरण-चिह्न, द्वादश महाभागवत, पारषद'),
      (13, 30, 'प्राचीन भक्त एवं सम्प्रदाय', 'नवयोगेश्वर, नवधा भक्ति, प्रसाद-रसिक भक्त, चारों सम्प्रदाय'),
      (31, 50, 'आचार्य परम्परा', 'श्रीरामानुज, श्रीरामानन्द आदि आचार्य एवं शिष्य'),
      (51, 70, 'श्रीरामानन्द-शिष्य एवं सन्त', 'कबीर, पीपा, रैदास, सेन, धना आदि'),
      (71, 90, 'श्रीकृष्णचैतन्य, सूर, व्यास आदि', 'गौड़ीय एवं व्रज के भक्त'),
      (91, 110, 'व्रज-रसिक एवं कलियुग के भक्त', 'हरिदास, व्यास, वृन्दावनवासी, नरसी आदि'),
      (111, 135, 'भक्तराज (भाग 1)', 'मध्यकालीन भक्त'),
      (136, 160, 'भक्तराज (भाग 2)', 'मध्यकालीन भक्त'),
      (161, 185, 'भक्तराज (भाग 3)', 'मध्यकालीन भक्त'),
      (186, 214, 'भक्तराज एवं उपसंहार', 'अन्तिम भक्त, भक्तमाल-फलश्रुति')]
DAYS = []
for a, b, nm, ds in GR:
    d = {'n': nm, 'd': f'मूल पद {dv(a)}–{dv(b)} · {ds}', 'ps': []}
    if a == 1:  # प्रियादास जी के आरम्भिक कवित्त (मूल से पहले)
        kb = kblocks(0)
        if kb: d['ps'].append({'id': 'tika-mangal', 't': 'टीकाकार श्रीप्रियादास जी का मङ्गलाचरण', 'ref': 'भक्तिरसबोधिनी — आरम्भ', 'b': [{'k': 'md', 'nm': 'श्रीप्रियादास जी', 's': 'टीकाकार'}] + kb})
    for n in range(a, b + 1):
        x = MC.get(n)
        if not x:
            continue
        ls = vlines(x['lines'], n)
        if not ls or sum(1 for y in ls if re.search(r'[।॥]\s*$|॥[०-९]+॥$', y)) < len(ls) / 2: continue
        nm2 = name_of(n, x)
        kind = 'दोहा' if len(ls) <= 3 else 'छप्पय'
        bl = [{'k': 'md', 'nm': nm2, 's': f'मूल {kind} {dv(n)}'},
              {'k': 'sh', 'g': 1, 'h': f'मूल {kind} {dv(n)}', 't': '\n'.join(ls), 'r': f'श्रीभक्तमाल, मूल {dv(n)}'}]
        if n in VC: bl.append({'k': 'vt', 'h': 'मूल का भाव — वार्त्तिक तिलक', 't': vclean(VC[n])})
        kb = kblocks(n)
        if kb: bl.append({'k': 'h', 't': 'टीका एवं चरित्र — श्रीप्रियादास जी कृत भक्तिरसबोधिनी'}); bl += kb
        d['ps'].append({'id': f'm{n}', 't': nm2, 'ref': f'मूल {kind} {dv(n)}' + (f' · टीका-कवित्त {len(kb)}' if kb else ''), 'b': bl})
    DAYS.append(d)
src = open(f'{G}/granthalaya/shrimad-bhagavat/index.html', encoding='utf-8').read()
j = src.find('const DAYS='); _, end = json.JSONDecoder().raw_decode(src[j + 11:])
s = src[:j] + 'const DAYS=' + json.dumps(DAYS, ensure_ascii=False, separators=(',', ':')) + src[j + 11 + end:]
for tid in ('sdData', 'shData'): s = re.sub(r'<script id="%s">.*?</script>' % tid, '', s, flags=re.S)
for tid in ('sdCss', 'shCss'): s = re.sub(r'<style id="%s">.*?</style>' % tid, '', s, flags=re.S)
a0 = "function blk(b){return blk0(b)+((b.k==='sh'||b.k==='ad')&&b.r&&window.sdBox?(window.shBox?shBox(b.r):'')+sdBox(b.r):'')}"
assert a0 in s
s = s.replace(a0, "function blk(b){return b.k==='md'?mdBox(b):b.k==='vt'?vtBox(b):blk0(b)}")
CSS = ('<style id="bmCss">.bmd{display:flex;align-items:center;gap:14px;margin:6px 0 16px}'
       '.bmd .med{flex:0 0 auto;width:92px;height:92px;border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;'
       'background:radial-gradient(circle at 35% 30%,#ffd98a,#e08a1e 55%,#8a3d06);box-shadow:0 0 0 3px #fff3d6,0 0 0 6px #c77700,0 4px 14px rgba(0,0,0,.25);color:#3a1404;padding:8px}'
       '.bmd .med i{font:700 13px/1 "Tiro Devanagari Sanskrit",serif;font-style:normal;opacity:.85}'
       '.bmd .med b{font:700 15px/1.15 "Tiro Devanagari Sanskrit",serif;margin-top:3px;word-break:break-word}'
       '.bmd .cap b{display:block;font:700 20px/1.35 "Tiro Devanagari Sanskrit",serif;color:light-dark(#8e1d12,#ffb38a)}'
       '.bmd .cap small{display:block;font-size:12px;color:light-dark(#6b7280,#9aa3b2)}'
       '.shlok.sh{text-align:center}'
       '.vtb{margin:-6px 0 18px;padding:12px 16px 10px;border-radius:12px;background:light-dark(#fffaf0,#231a10);border:1px solid light-dark(#ecd3a6,#5a4022);border-left:5px solid #b8560f}'
       '.vtb .tg{display:block;font:700 13px/1.4 "Noto Serif Devanagari",serif;color:light-dark(#8a4b00,#ffc870);margin-bottom:6px}'
       '.vtb p{font:17px/1.85 "Noto Serif Devanagari",serif;color:var(--ink);margin:0 0 8px;text-align:justify}'
       '.vtb .cr{display:block;font-size:11.5px;color:light-dark(#6b7280,#9aa3b2)}'
       '.say{float:right;margin:0 0 6px 8px;padding:7px 12px;border-radius:20px;border:1px solid #b8560f;background:light-dark(#fff1dc,#3a2410);color:light-dark(#7a3300,#ffc870);font:700 13.5px/1 "Noto Serif Devanagari",serif;cursor:pointer}'
       '.say.all{float:none;display:inline-block;margin-top:8px}.say.on{background:#b8560f;color:#fff}</style>'
       '<script>(function(){var S=window.speechSynthesis,cur=null;'
       'function rst(){if(cur){cur.classList.remove("on");cur.textContent=cur.dataset.l}cur=null}'
       'function txt(el){var c=el.cloneNode(true);c.querySelectorAll(".tag,.copy,cite,.say,.cr,.tg").forEach(function(x){x.remove()});return c.textContent}'
       'function gather(b){if(!b.classList.contains("all"))return txt(b.closest(".vtb"));var root=b.closest(".bmd").parentElement,o=[];'
       'root.querySelectorAll(".bmd .cap b,.shlok,.bh4,.vtb").forEach(function(e){o.push(txt(e))});return o.join("। ")}'
       'function say(b){if(!S){alert("इस ब्राउज़र में आवाज़ (Text-to-Speech) उपलब्ध नहीं है");return}'
       'if(cur===b){S.cancel();rst();return}S.cancel();rst();cur=b;b.classList.add("on");b.textContent="⏹ रोकें";'
       'var parts=gather(b).replace(/॥\\s*[०-९]+\\s*॥/g,"।").replace(/[“”"\'()]/g,"").split(/(?<=[।॥!?;])\\s*/).map(function(x){return x.trim()}).filter(function(x){return x.length>1});'
       'var vs=S.getVoices(),v=vs.filter(function(x){return /^hi/i.test(x.lang)})[0],i=0,me=b;'
       '(function nx(){if(cur!==me)return;if(i>=parts.length){rst();return}var u=new SpeechSynthesisUtterance(parts[i++]);u.lang="hi-IN";if(v)u.voice=v;u.rate=.9;'
       'u.onend=nx;u.onerror=function(e){if(e.error!=="interrupted"&&e.error!=="canceled")nx()};S.speak(u)})()}'
       'document.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest(".say");if(b){e.preventDefault();say(b)}});'
       'addEventListener("hashchange",function(){if(S)S.cancel();rst()});if(S&&S.onvoiceschanged!==undefined)S.onvoiceschanged=function(){};})();</script>'
       '<script>function _e(t){return String(t).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;"}[c]})}'
       'function mdBox(b){var n=b.nm.replace(/^श्री\\s*/,"").replace(/जी$/,"").replace(/…$/,"");var w=n.split(/\\s+/).slice(0,2).join(" ");'
       'return \'<div class="bmd"><div class="med" aria-hidden="true"><i>श्री</i><b>\'+_e(w)+\'</b></div><div class="cap"><b>\'+_e(b.nm)+\'</b><small>\'+_e(b.s)+\' · नाम-मुद्रा</small><button class="say all" data-l="🔊 पूरा प्रसंग सुनें">🔊 पूरा प्रसंग सुनें</button></div></div>\'}'
       'function vtBox(b){var ps=b.t.split(/(?<=[।!?])\\s+/),o=[],c="";ps.forEach(function(x){c+=(c?" ":"")+x;if(c.length>380){o.push(c);c=""}});if(c)o.push(c);'
       'return \'<div class="vtb"><button class="say" data-l="🔊 कथा सुनें">🔊 कथा सुनें</button><span class="tg">📜 \'+_e(b.h)+\'</span>\'+o.map(function(x){return "<p>"+_e(x)+"</p>"}).join("")+\'<span class="cr">— श्रीसीतारामशरण भगवानप्रसाद (रूपकला) जी कृत वार्त्तिक तिलक (१९०४) · स्कैन से; अपठित अंश छोड़ा गया</span></div>\'}</script>')
s = s.replace('</head>', CSS + '</head>', 1)
rep = [('<title>श्रीमद् भागवत सप्ताह अध्ययन', '<title>श्रीभक्तमाल'),
       ('<h1>श्रीमद् भागवत सप्ताह अध्ययन</h1>', '<h1>श्रीभक्तमाल</h1>'),
       ('<p>सप्ताह कथा — सात दिन, प्रसंगवार श्लोक और उदाहरण</p>', '<p>श्रीनाभादास जी कृत मूल · श्रीप्रियादास जी कृत भक्तिरसबोधिनी टीका — भक्तवार मूल छप्पय एवं चरित्र-कवित्त</p>'),
       ('<p class="title">श्रीमद् भागवत महापुराण</p>', '<p class="title">श्रीभक्तमाल</p>'),
       ('सप्ताह कथा — सात दिन</h2>', 'भक्तमाल — ग्यारह विभाग</h2>'),
       ('पुस्तक के क्रम से — पहले मंगलाचरण एवं स्तोत्र, फिर सात दिवस।', 'मूल भक्तमाल के क्रम से — पहले मङ्गलाचरण, फिर अवतार, आचार्य एवं भक्तगण।'),
       ('>सप्ताह</button>', '>विभाग</button>'),
       ("/^day-(\\d)(?:-([a-z-]+))?$/", "/^day-(\\d+)(?:-([a-z0-9-]+))?$/"),
       ("unit=i=>DAYS[i].tab?'स्तोत्र':'प्रसंग'", "unit=i=>'भक्त'"),
       ('जैसे अजामिल, ध्रुव, सुदामा', 'जैसे कबीर, पीपा, मीरा, नरसी, सूरदास'),
       ('॥ श्री गणेशाय नमः ॥</div>\n  <h1>', '॥ श्री गणेशाय नमः ॥ श्री सीतारामाभ्यां नमः ॥</div>\n  <h1>')]
for a, b in rep:
    if a in s: s = s.replace(a, b)
    else: print('WARN not found:', a[:50])
s = re.sub(r'<div class="note">.*?</div>', '<div class="note">मूल पाठ: श्रीभक्तमाल — श्रीनाभादास (नारायणदास) जी कृत मूल छप्पय एवं दोहे; टीका: श्रीप्रियादास जी कृत भक्तिरसबोधिनी (कवित्त, सं. १७६९)। '
           'पाठ archive.org पर उपलब्ध मुद्रित संस्करणों (मूल भक्तमाल — वेदान्ती जेठूदास सं.; श्रीभक्तमाल भक्तिरसबोधिनी — वृन्दावन सं.) के स्कैन से लिया गया है; केवल प्राचीन पद्य, आधुनिक गद्य-टिप्पणी नहीं। '
           'स्कैन की अशुद्धि कहीं-कहीं रह सकती है; जो पद/कवित्त स्कैन में पढ़ा नहीं जा सका वह छोड़ दिया है। भक्तों के वास्तविक चित्र उपलब्ध न होने से नाम-मुद्रा दी गई है।</div>', s, count=1, flags=re.S)
s = re.sub(r'<footer class="band">॥ नामसङ्कीर्तनं.*?</footer>', '<footer class="band">॥ भक्त भक्ति भगवन्त गुरु चतुर नाम वपु एक ।<br>इनके पद बन्दन किये नाशैं विघ्न अनेक ॥</footer>', s, count=1, flags=re.S)
s = re.sub(r'<figure class="poster">.*?</figure>', '', s, count=1, flags=re.S)
C9 = '["#7a3b1e","#6e5418","#2f5240","#24425f","#4a3466","#6a2440","#5c4a2a","#7a2a10","#1f4f6b","#3d3a6b","#5a1f4e"]'
s = re.sub(r'const C=\[[^\]]*\];', 'const C=' + C9 + ';', s, count=1)
out = f'{G}/granthalaya/bhaktamal'; os.makedirs(out, exist_ok=True)
for fn in ('app.webmanifest', 'guruji-cutout.webp'):
    p = f'{G}/granthalaya/shrimad-bhagavat/{fn}'
    if os.path.exists(p): open(f'{out}/{fn}', 'wb').write(open(p, 'rb').read())
open(f'{out}/index.html', 'w', encoding='utf-8').write(s)
nps = sum(len(d['ps']) for d in DAYS); nk = sum(1 for d in DAYS for p in d['ps'] for b in p['b'] if b.get('h', '').startswith('टीका ·'))
gi = f'{G}/granthalaya/index.html'; g = open(gi, encoding='utf-8').read()
g = re.sub(r'<a class="bk" href="bhaktamal/">.*?</a>', '', g, flags=re.S)
m = re.search(r'<a class="bk" href="shiv-puran/">(.*?)</a>', g, flags=re.S)
if m:
    card = (f'<a class="bk" href="bhaktamal/"><span class="i">भ</span><span><b>श्रीभक्तमाल — सटीक</b><small>श्रीनाभादास जी कृत मूल · श्रीप्रियादास जी कृत भक्तिरसबोधिनी टीका · {nps} भक्त-प्रसंग · {nk} टीका-कवित्त</small>'
            '<span class="tg app">ऐप</span><span class="tg">ऑफ़लाइन</span><span class="tg">भक्त-चरित्र</span></span></a>')
    g = g[:m.end()] + card + g[m.end():]
open(gi, 'w', encoding='utf-8').write(g)
print('built bhaktamal', len(s) // 1024, 'KB · sections', len(DAYS), '· prasang', nps, '· kavitt', nk, '· card', bool(m))
