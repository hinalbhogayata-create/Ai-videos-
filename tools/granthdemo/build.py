"""ग्रंथालय का मुख्य रूप — हल्की पृष्ठभूमि पर जिल्द वाले ग्रंथ (श्रेणी-पट्टियाँ, खोज)। उपयोग: build.py <gh-pages dir>
सूची granthalaya/index.html के .bk कार्डों से ली जाती है (हमेशा मेल में रहे)। ताला वही जो ग्रंथालय में है।"""
import re, sys, json, html
G = sys.argv[1]
S = open(f'{G}/granthalaya/index.html', encoding='utf-8').read()
def txt(x): return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', x))).strip()
B = []
for m in re.finditer(r'<a class="bk" href="([^"]+)">(.*?)</a>', S, re.S):
    h, body = m.group(1), m.group(2)
    t = re.search(r'<b>(.*?)</b>', body, re.S); sm = re.search(r'<small>(.*?)</small>', body, re.S)
    tags = [txt(x) for x in re.findall(r'<span class="tg">(.*?)</span>', body, re.S)]
    if not t: continue
    B.append({'h': '/granthalaya/' + h, 'id': h.strip('/'), 't': txt(t.group(1)), 's': txt(sm.group(1)) if sm else '', 'g': tags})
B.append({'h': '/granthalaya/nirnay-sindhu/', 'id': 'nirnay-sindhu', 't': 'निर्णयसिन्धु', 's': 'कमलाकर भट्ट कृत · व्रत-पर्व निर्णय · खोज', 'g': []})
TOOLS = []
for m in re.finditer(r'<a class="tool" href="([^"]+)"[^>]*><em>(.*?)</em><b>(.*?)</b><small>(.*?)</small></a>', S):
    h = m.group(1); h = h if h.startswith('/') else '/granthalaya/' + h
    tid = 'tool-' + h.strip('/').replace('/', '-')
    if any(x['h'] == h for x in B): continue
    B.append({'h': h, 'id': tid, 't': txt(m.group(3)), 's': txt(m.group(2)) + ' ' + txt(m.group(4)), 'g': ['उपकरण']}); TOOLS.append(tid)
CAT = [('पुराण · इतिहास · कथा', '#8e1d29', ['shrimad-bhagavad-gita', 'shrimad-bhagavat', 'devi-bhagavat', 'shiv-puran', 'ramcharitmanas', 'sundarkand-katha', 'bhaktamal']),
       ('उपासना · तन्त्र · सुभाषित', '#5b2a86', ['shrividya-rahasya', 'shrichakra-nityarchan', 'shrichakra-anukramanika', 'subhashit-ratna-bhandagar']),
       ('कर्मकाण्ड · संस्कार · पद्धति', '#b4570b', ['puja-paddhati', 'sanskar-paddhati', 'vivah-paddhati', 'saptapadi', 'nitya-tarpan-vidhi', 'markandeya-pujan', 'tulsi-vivah-pujan', 'dakshin-puja-paddhati']),
       ('पञ्चाङ्ग · निर्णय', '#1f5e3a', ['nirnay-sindhu', 'aaj-ka-panchang'])]
CAT.insert(4, ('उपकरण · ज्योतिष', '#7a3b0c', TOOLS))
used = {i for _, _, l in CAT for i in l}
CAT.append(('प्रचार-सामग्री · अन्य', '#3c4a63', [b['id'] for b in B if b['id'] not in used]))
BY = {b['id']: b for b in B}
import os as _os
POTHI = [b['id'] for b in B if _os.path.exists(f"{G}/granthalaya/{b['id']}/index.html") and any(x in open(f"{G}/granthalaya/{b['id']}/index.html", encoding='utf-8').read() for x in ('const DAYS=[', 'var RM={"N"', 'var SK={"F"'))]
for i in POTHI: BY[i]['p'] = 1
CLOTH = ['#8e1d29', '#1f3a68', '#7a3b0c', '#6b1d5e', '#1f4d3a', '#9a4a0b', '#4b2a7a', '#a3122a', '#3c4a63', '#5c3a12']
SYM = {'shrimad-bhagavad-gita': 'ॐ', 'shrimad-bhagavat': 'श्री', 'ramcharitmanas': 'राम', 'sundarkand-katha': 'राम', 'devi-bhagavat': 'ह्रीं', 'shiv-puran': 'ॐ', 'shrividya-rahasya': 'श्रीं', 'shrichakra-nityarchan': 'श्रीं', 'shrichakra-anukramanika': 'श्रीं', 'puja-paddhati': 'ॐ', 'nirnay-sindhu': 'श्री'}
shelves = []; chips = ['<button class="chip on" data-c="">सब ग्रंथ</button>']; k = 0
for ci, (name, col, ids) in enumerate(CAT):
    items = []
    for i in ids:
        if i not in BY: continue
        b = BY[i]; c = CLOTH[k % len(CLOTH)]; k += 1
        sy = SYM.get(i, '🧭' if i in TOOLS else 'श्री')
        items.append(f'<button class="pothi" style="--c:{c}" data-i="{i}" aria-label="{html.escape(b["t"])}"><span class="sy">{sy}</span><b>{html.escape(b["t"])}</b><small>{html.escape(b["s"])}</small><i>{"📜 पोथी" if b.get("p") else ("उपकरण" if i in TOOLS else "ग्रंथ")}</i></button>')
    if items:
        shelves.append(f'<section class="shelf" data-c="{ci}"><h2><span>{name}</span></h2><div class="row">{"".join(items)}</div></section>')
        chips.append(f'<button class="chip" data-c="{ci}">{name.split(" · ")[0]}</button>')
# ताला — ग्रंथालय मुख्य पेज से अक्षरशः
lk_js1 = re.search(r'<script>try\{if\(localStorage\.getItem\("niyati-acharya"\).*?</script>', S).group(0)
lk_css = re.search(r'<style>html\.nlock body>\*.*?</style>', S, re.S).group(0)
lk_div_orig = re.search(r'<div id="nLock">.*?</form></div>', S, re.S).group(0); lk_div = lk_div_orig.replace('src="../images/', 'src="/images/').replace('href="../', 'href="/')
lk_js2 = re.search(r'<script>document\.getElementById\("nLockF"\).*?</script>', S, re.S).group(0)
DATA = json.dumps(BY, ensure_ascii=False)
PAGE = f'''<!DOCTYPE html>
<html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>ग्रंथालय · नियति</title><meta name="robots" content="noindex"><meta name="color-scheme" content="only light">
<link rel="manifest" href="/granthalaya/app.webmanifest"><link rel="apple-touch-icon" href="/images/app/apple-touch-icon.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
{lk_js1}{lk_css}<link rel="stylesheet" href="/granthalaya/fonts/trad.css">
<style>
*{{box-sizing:border-box}}html,body{{margin:0}}
body{{min-height:100vh;font-family:'Tiro Devanagari Hindi','Rasa',serif;color:#3b1d0e;background:#f7f1e6;
 background-image:radial-gradient(circle at 20% 8%,#fff 0,transparent 40%),radial-gradient(circle at 85% 55%,#efe4d0 0,transparent 50%);background-attachment:fixed;padding:env(safe-area-inset-top) 0 40px}}
.wrap{{max-width:980px;margin:0 auto;padding:14px}}
.crown{{text-align:center;padding:12px 0 4px}}.crown .om{{font:400 30px/1 "Tiro Devanagari Sanskrit",serif;color:#b8862b}}
.crown h1{{margin:4px 0 0;font:400 36px/1.2 "Yatra One",serif;color:#7a1508}}.crown p{{margin:2px 0 4px;color:#8a6a3a;font-size:15px}}.crown .orn{{color:#b8862b;letter-spacing:8px}}
.tools{{display:flex;gap:8px;align-items:center;margin:12px 0 10px}}
.tools input{{flex:1;min-width:0;padding:10px 14px;border-radius:24px;border:1px solid #d8bd85;background:#fffaf0;font:inherit;font-size:16px;color:#3b1d0e}}
.tools a{{flex:none;color:#7a1508;font-size:14px;text-decoration:none;border-bottom:1px dashed #b8862b}}
.chips{{display:flex;gap:8px;overflow-x:auto;margin:0 -14px 10px;padding:2px 14px 6px;scrollbar-width:none}}.chips::-webkit-scrollbar{{display:none}}
.chip{{flex:none;padding:7px 15px;border-radius:20px;border:1px solid #c9a35a;background:#fffaf0;color:#7a1508;font:inherit;font-size:15px}}.chip.on{{background:#7a1508;color:#ffe7a8;border-color:#7a1508}}
.shelf h2{{margin:18px 0 12px;text-align:center;font:400 20px "Yatra One",serif;color:#7a1508}}
.shelf h2 span{{padding:0 12px;background:linear-gradient(90deg,transparent,#f7f1e6 15%,#f7f1e6 85%,transparent)}}
.shelf h2{{background:linear-gradient(#d8bd85,#d8bd85) center/100% 1px no-repeat}}
.row{{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:18px 14px}}
.pothi{{position:relative;aspect-ratio:3/4.1;border:0;cursor:pointer;font:inherit;border-radius:4px 10px 10px 4px;background:var(--c);
 background-image:linear-gradient(90deg,rgba(0,0,0,.35) 0 7%,rgba(255,255,255,.12) 7.5%,transparent 9%),radial-gradient(120% 80% at 50% 40%,rgba(255,255,255,.13),transparent 60%);
 box-shadow:6px 8px 16px rgba(60,30,10,.32),inset 0 0 0 1px rgba(0,0,0,.3);padding:13% 9% 11% 15%;display:flex;flex-direction:column;align-items:center;justify-content:space-between;text-align:center;color:#f3d27a;transition:transform .15s}}
.pothi:active{{transform:scale(.97)}}
.pothi:before{{content:"";position:absolute;inset:6% 6% 6% 12%;border:1.5px solid rgba(243,210,122,.75);border-radius:3px;box-shadow:inset 0 0 0 4px transparent,inset 0 0 0 5px rgba(243,210,122,.35);pointer-events:none}}
.pothi .sy{{font:400 27px/1 "Tiro Devanagari Sanskrit",serif;text-shadow:0 1px 0 rgba(0,0,0,.4)}}
.pothi b{{font:400 19px/1.25 "Yatra One",serif;text-shadow:0 1px 0 rgba(0,0,0,.5);word-break:break-word}}
.pothi small{{font-size:12.5px;line-height:1.35;opacity:.92;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}}
.pothi i{{font-style:normal;font-size:12px;border-top:1px solid rgba(243,210,122,.55);padding-top:3px}}
.pothi.hid{{display:none}}
#open{{position:fixed;inset:0;z-index:50;display:none;align-items:center;justify-content:center;padding:18px;background:rgba(40,20,8,.55)}}#open.on{{display:flex}}
.patra{{position:relative;width:min(460px,100%);max-height:90vh;overflow:auto;background:#fbf4e4;border-radius:10px;padding:26px 22px 20px;text-align:center;box-shadow:0 20px 40px rgba(0,0,0,.4);border-top:6px solid #7a1508}}
.patra .x{{position:absolute;right:10px;top:8px;border:0;background:none;font-size:20px;color:#7a1508}}
.patra .sri{{color:#b8862b;font:400 15px "Tiro Devanagari Sanskrit",serif}}
.patra h3{{margin:6px 0 8px;font:400 26px/1.25 "Yatra One",serif;color:#7a1508}}.patra .rule{{height:1px;background:#d8bd85;margin:0 20% 12px}}
.patra p{{margin:0 0 12px;font-size:17px;line-height:1.7}}
.patra .tg{{display:inline-block;margin:0 6px 6px 0;padding:2px 10px;border-radius:20px;font-size:13px;background:#7a1508;color:#ffe7a8}}
.patra .go{{display:block;margin:16px auto 4px;width:max-content;max-width:100%;padding:12px 28px;border-radius:40px;text-decoration:none;font:400 19px "Yatra One",serif;color:#fff8e7;background:linear-gradient(135deg,#a3122a,#7a1508);box-shadow:0 6px 14px rgba(122,21,8,.35)}}
.patra .go.alt{{margin-top:8px;padding:9px 22px;font-size:16px;background:#fffaf0;color:#7a1508;border:1.5px solid #b8862b;box-shadow:none}}
.foot{{text-align:center;color:#8a6a3a;font-size:14px;margin-top:24px}}.foot b{{display:block;font:400 18px "Yatra One",serif;color:#7a1508}}
.none{{display:none;text-align:center;color:#8a6a3a;padding:20px}}
</style></head><body>
{lk_div}
<div class="wrap">
<header class="crown"><div class="om">ॐ</div><h1>ग्रंथालय</h1><p>नियति · ॥ गुरु कृपा ही केवलम् ॥</p><div class="orn">❖ ❖ ❖</div></header>
<div class="tools"><input id="q" type="search" placeholder="🔍 ग्रंथ खोजें…" autocomplete="off"><a href="/granthalaya/#old" onclick="try{{localStorage.setItem('gview','old')}}catch(e){{}}">पुराना रूप</a></div>
<div class="chips">{''.join(chips)}</div>
{''.join(shelves)}
<p class="none" id="none">कोई ग्रंथ नहीं मिला।</p>
<div class="foot"><b>नियति · ग्रंथालय</b>किसी ग्रंथ को छुएँ, फिर “पाठ आरम्भ करें” दबाएँ।</div>
</div>
<div id="open" role="dialog" aria-modal="true"><div class="patra"><button class="x" aria-label="बंद करें">✕</button><div class="sri">॥ श्रीः ॥</div><h3 id="ot"></h3><div class="rule"></div><p id="os"></p><div id="og"></div><a class="go" id="op" href="#">📜 पोथी-रूप में पढ़ें</a><a class="go alt" id="oh" href="#">📖 पुराने रूप में खोलें</a></div></div>
{lk_js2}
<script>
const D={DATA};const O=document.getElementById('open');
document.querySelectorAll('.pothi').forEach(b=>b.addEventListener('click',()=>{{const d=D[b.dataset.i];ot.textContent=d.t;os.textContent=d.s;og.innerHTML=d.g.map(x=>'<span class="tg">'+x.replace(/[<&]/g,'')+'</span>').join('');oh.href=d.h;op.style.display=d.p?'':'none';op.href='pothi.html?g='+b.dataset.i;oh.textContent=d.p?'📖 पुराने रूप में खोलें':(d.g.includes('उपकरण')?'🧭 खोलें':'📖 पाठ आरम्भ करें');O.classList.add('on')}}));
O.addEventListener('click',e=>{{if(e.target===O||e.target.classList.contains('x'))O.classList.remove('on')}});
document.addEventListener('keydown',e=>{{if(e.key==='Escape')O.classList.remove('on')}});
let CC='';function flt(){{const v=q.value.trim();let n=0;document.querySelectorAll('.shelf').forEach(s=>{{let c=0;const inC=!CC||s.dataset.c===CC;s.querySelectorAll('.pothi').forEach(b=>{{const d=D[b.dataset.i];const ok=inC&&(!v||(d.t+' '+d.s).includes(v));b.classList.toggle('hid',!ok);c+=ok}});s.style.display=c?'':'none';n+=c}});none.style.display=n?'none':'block'}}
q.addEventListener('input',flt);document.querySelectorAll('.chip').forEach(c=>c.addEventListener('click',()=>{{CC=c.dataset.c;document.querySelectorAll('.chip').forEach(x=>x.classList.toggle('on',x===c));flt()}}));
</script>
</body></html>'''
import os
os.makedirs(f'{G}/granthalaya/granth-demo', exist_ok=True)
open(f'{G}/granthalaya/granth-demo/index.html', 'w', encoding='utf-8').write(PAGE)
READER = open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'pothi.html'), encoding='utf-8').read()
READER = READER.replace('/*LOCK_HEAD*/', lk_js1 + lk_css).replace('<!--LOCK_DIV-->', lk_div).replace('<!--LOCK_JS-->', lk_js2).replace('/*ALLOWED*/', json.dumps({i: BY[i]['t'] for i in POTHI}, ensure_ascii=False))
open(f'{G}/granthalaya/granth-demo/pothi.html', 'w', encoding='utf-8').write(READER)
print('pothi-reader', POTHI)
# मुख्य ग्रंथालय → नया रूप (गृह-पृष्ठ); “पुराना रूप” चुनने पर याद रहता है
IX = f'{G}/granthalaya/index.html'; s0 = open(IX, encoding='utf-8').read()
s1 = re.sub(r'<!--gview-->.*?<!--/gview-->', '', s0, flags=re.S)
red = '<!--gview--><script>try{if(location.hash==="#old")localStorage.setItem("gview","old");if(localStorage.getItem("gview")!=="old")location.replace("/granthalaya/granth-demo/")}catch(e){}</script><!--/gview-->'
s1 = s1.replace(lk_js1, lk_js1 + red, 1)
btn = '<!--gview--><a href="/granthalaya/granth-demo/" onclick="try{localStorage.removeItem(\'gview\')}catch(e){}" style="position:fixed;left:12px;bottom:calc(env(safe-area-inset-bottom) + 12px);z-index:30;padding:10px 16px;border-radius:30px;background:linear-gradient(135deg,#7a1508,#3e0804);color:#ffe7a8;border:1.5px solid #c99a3a;font:400 15px \'Yatra One\',serif;text-decoration:none;box-shadow:0 6px 16px rgba(0,0,0,.4)">📜 ग्रंथमय रूप</a><!--/gview-->'
s1 = s1.replace(lk_div_orig, lk_div_orig + btn, 1)
if s1 != s0: open(IX, 'w', encoding='utf-8').write(s1)
print('main-switch', s1.count('<!--gview-->'))
print('granth-demo', len(B), 'books', len(PAGE) // 1024, 'KB')
