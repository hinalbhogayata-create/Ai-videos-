"""ग्रंथालय का दूसरा (डेमो) रूप — लकड़ी की अलमारी में वस्त्र-लिपटी पोथियाँ। उपयोग: build.py <gh-pages dir>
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
CLOTH = ['#a3122a', '#c2410c', '#b8860b', '#7c1d6f', '#14532d', '#1e3a8a', '#9a3412', '#7f1d1d']
shelves = []; k = 0
for name, col, ids in CAT:
    items = []
    for i in ids:
        if i not in BY: continue
        b = BY[i]; c = CLOTH[k % len(CLOTH)]; k += 1
        items.append(f'<button class="pothi" style="--cl:{c}" data-i="{i}" aria-label="{html.escape(b["t"])}"><i class="pt"></i><span class="vs"><span class="lb">{html.escape(b["t"])}</span></span><i class="pt b"></i><i class="dr"></i></button>')
    if items: shelves.append(f'<section class="shelf" style="--sc:{col}"><h2><span>{name}</span></h2><div class="row">{"".join(items)}</div><div class="plank"></div></section>')
# ताला — ग्रंथालय मुख्य पेज से अक्षरशः
lk_js1 = re.search(r'<script>try\{if\(localStorage\.getItem\("niyati-acharya"\).*?</script>', S).group(0)
lk_css = re.search(r'<style>html\.nlock body>\*.*?</style>', S, re.S).group(0)
lk_div_orig = re.search(r'<div id="nLock">.*?</form></div>', S, re.S).group(0); lk_div = lk_div_orig.replace('src="../images/', 'src="/images/').replace('href="../', 'href="/')
lk_js2 = re.search(r'<script>document\.getElementById\("nLockF"\).*?</script>', S, re.S).group(0)
DATA = json.dumps(BY, ensure_ascii=False)
PAGE = f'''<!DOCTYPE html>
<html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>ग्रंथ-भण्डार · ग्रंथालय</title><meta name="robots" content="noindex"><meta name="color-scheme" content="only light">
<link rel="manifest" href="/granthalaya/app.webmanifest"><link rel="apple-touch-icon" href="/images/app/apple-touch-icon.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
{lk_js1}{lk_css}<link rel="stylesheet" href="/granthalaya/fonts/trad.css">
<style>
*{{box-sizing:border-box}}html,body{{margin:0}}
body{{min-height:100vh;font-family:'Tiro Devanagari Hindi','Rasa',serif;color:#3b1d0e;background:#2a140a;
 background-image:repeating-linear-gradient(90deg,rgba(0,0,0,.18) 0 2px,transparent 2px 9px,rgba(255,255,255,.03) 9px 11px,transparent 11px 23px),linear-gradient(180deg,#4a230f,#2a140a 40%,#1d0d06);padding:env(safe-area-inset-top) 0 40px}}
.wrap{{max-width:980px;margin:0 auto;padding:14px 12px}}
/* अलमारी का शिखर */
.crown{{position:relative;text-align:center;padding:26px 14px 18px;margin:6px 0 18px;border-radius:120px 120px 14px 14px/60px 60px 14px 14px;
 background:radial-gradient(120% 140% at 50% 0%,#7a1508,#4a0c06 60%,#2b0703);border:3px solid #c99a3a;box-shadow:inset 0 0 0 6px #4a0c06,inset 0 0 0 8px #e2b85a,0 14px 30px rgba(0,0,0,.55)}}
.crown .om{{font:400 46px/1 "Tiro Devanagari Sanskrit",serif;color:#f4cf6b;text-shadow:0 0 18px rgba(255,190,80,.6)}}
.crown h1{{margin:6px 0 2px;font:400 clamp(30px,8vw,46px)/1.15 "Yatra One",serif;color:#ffe7a8;letter-spacing:.02em;text-shadow:0 2px 0 #3a0a04,0 0 20px rgba(255,180,60,.35)}}
.crown p{{margin:0;color:#f1d7a0;font-size:15px;opacity:.92}}
.toran{{display:flex;justify-content:center;gap:6px;margin-top:12px}}.toran i{{width:14px;height:20px;border-radius:0 0 50% 50%;background:linear-gradient(#2f7d32,#1b4d1e);box-shadow:inset 0 -3px 0 #f2b233}}
.tools{{display:flex;gap:8px;margin:0 0 16px}}
.tools input{{flex:1;padding:12px 16px;border-radius:30px;border:2px solid #c99a3a;background:#fbf1d8;font:inherit;font-size:17px;color:#3b1d0e}}
.tools a{{flex:none;display:flex;align-items:center;padding:0 14px;border-radius:30px;background:#c99a3a;color:#2b0703;text-decoration:none;font-weight:700;font-size:14px}}
/* खाना (shelf) */
.shelf{{position:relative;margin:0 0 26px;padding:44px 10px 0;border-radius:10px;background:linear-gradient(180deg,#1a0b05,#3a1b0b 30%,#2b1308);box-shadow:inset 0 10px 18px rgba(0,0,0,.7),inset 8px 0 14px rgba(0,0,0,.5),inset -8px 0 14px rgba(0,0,0,.5);border:6px solid #6b3a17;border-bottom:0}}
.shelf h2{{position:absolute;top:8px;left:50%;transform:translateX(-50%);margin:0;white-space:nowrap}}
.shelf h2 span{{display:inline-block;padding:3px 18px;font:400 17px/1.4 "Yatra One",serif;color:#fff3d0;background:var(--sc);border:1.5px solid #e2b85a;border-radius:4px;box-shadow:0 3px 6px rgba(0,0,0,.5)}}
.row{{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:18px 14px;align-items:end;padding:10px 4px 6px}}
.plank{{height:20px;margin:0 -16px;border-radius:3px;background:linear-gradient(180deg,#a8642a,#7a4119 45%,#4d270e);box-shadow:0 8px 14px rgba(0,0,0,.6),inset 0 2px 0 rgba(255,220,160,.35)}}
/* पोथी */
.pothi{{position:relative;display:block;width:100%;padding:0;border:0;background:none;cursor:pointer;transform-origin:50% 100%;transition:transform .25s;-webkit-tap-highlight-color:transparent}}
.pothi:hover,.pothi:focus-visible{{transform:translateY(-4px) rotate(-1deg)}}.pothi:focus-visible{{outline:2px dashed #f4cf6b;outline-offset:4px}}
.pothi .pt{{display:block;height:9px;margin:0 6px;border-radius:3px;background:linear-gradient(180deg,#c48a4a,#7a4a1f);box-shadow:inset 0 1px 0 rgba(255,230,180,.5)}}
.pothi .pt.b{{box-shadow:0 5px 7px rgba(0,0,0,.55)}}
.pothi .vs{{position:relative;display:flex;align-items:center;justify-content:center;min-height:74px;padding:10px 12px;border-radius:6px;
 background:var(--cl);background-image:repeating-linear-gradient(45deg,rgba(255,255,255,.07) 0 3px,transparent 3px 8px),linear-gradient(180deg,rgba(255,255,255,.18),transparent 40%,rgba(0,0,0,.25));
 box-shadow:inset 0 0 0 2px rgba(255,215,120,.55),inset 0 0 0 4px var(--cl),inset 0 0 0 5px rgba(255,215,120,.4)}}
.pothi .lb{{position:relative;z-index:2;display:block;padding:5px 9px;max-width:100%;background:#fbf1d8;border:1px solid #b8862b;border-radius:2px;font:400 15.5px/1.3 "Yatra One",serif;color:#5c0f12;box-shadow:0 2px 4px rgba(0,0,0,.35)}}
.pothi .dr{{position:absolute;z-index:1;top:0;bottom:0;left:22%;width:5px;background:repeating-linear-gradient(180deg,#f2d27a 0 4px,#b8862b 4px 7px);box-shadow:0 0 2px rgba(0,0,0,.4)}}
.pothi .dr:after{{content:"";position:absolute;bottom:-12px;left:-4px;width:13px;height:14px;border-radius:50% 50% 40% 40%;background:#e9b949;box-shadow:inset 0 -3px 0 #a5761e}}
.pothi.hid{{display:none}}
/* खुली पोथी */
#open{{position:fixed;inset:0;z-index:50;display:none;place-items:center;padding:16px;background:rgba(20,8,3,.78);-webkit-backdrop-filter:blur(3px);backdrop-filter:blur(3px)}}
#open.on{{display:grid}}
.patra{{position:relative;width:min(680px,100%);max-height:88vh;overflow:auto;padding:26px 30px 24px 46px;border-radius:14px;color:#3b1d0e;
 background:#f6e6bf;background-image:radial-gradient(circle at 30px 50%,#7a4a1f 0 5px,transparent 6px),linear-gradient(90deg,transparent 36px,#c0392b 36px 37.5px,transparent 37.5px),radial-gradient(130% 100% at 50% 50%,#fbf1d8,#efd8a4 85%,#d9b673);
 box-shadow:0 0 0 3px #8a5a22,0 0 0 7px #4a2a10,0 30px 60px rgba(0,0,0,.6);animation:khul .35s ease-out}}
@keyframes khul{{from{{transform:scaleY(.15);opacity:0}}to{{transform:none;opacity:1}}}}@media(prefers-reduced-motion:reduce){{.patra{{animation:none}}}}
.patra .x{{position:absolute;top:8px;right:10px;width:38px;height:38px;border:0;border-radius:50%;background:#7a1508;color:#ffe7a8;font-size:20px;cursor:pointer}}
.patra .sri{{text-align:center;font:400 17px "Tiro Devanagari Sanskrit",serif;color:#a3122a}}
.patra h3{{margin:4px 0 8px;text-align:center;font:400 clamp(24px,6vw,32px)/1.25 "Yatra One",serif;color:#5c0f12}}
.patra .rule{{height:2px;margin:10px 0 14px;background:linear-gradient(90deg,transparent,#a3122a,transparent)}}
.patra p{{margin:0 0 12px;font-size:18px;line-height:1.75}}
.patra .tg{{display:inline-block;margin:0 6px 6px 0;padding:2px 10px;border-radius:20px;font-size:13px;background:#7a1508;color:#ffe7a8}}
.patra .go{{display:block;margin:16px auto 4px;width:max-content;padding:12px 28px;border-radius:40px;text-decoration:none;font:400 19px "Yatra One",serif;color:#fff8e7;background:linear-gradient(135deg,#c2410c,#7a1508);box-shadow:0 6px 14px rgba(122,21,8,.45)}}
.patra .go.alt{{margin-top:8px;padding:9px 22px;font-size:16px;background:#fbf1d8;color:#7a1508;border:1.5px solid #b8862b;box-shadow:none}}
.foot{{text-align:center;color:#e9cf98;font-size:14px;margin-top:6px}}.foot b{{display:block;font:400 18px "Yatra One",serif;color:#ffe7a8}}
.none{{display:none;text-align:center;color:#f1d7a0;padding:20px}}
</style></head><body>
{lk_div}
<div class="wrap">
<header class="crown"><div class="om">ॐ</div><h1>ग्रंथ-भण्डार</h1><p>नियति ग्रंथालय · ॥ गुरु कृपा ही केवलम् ॥</p><div class="toran">{'<i></i>' * 11}</div></header>
<div class="tools"><input id="q" type="search" placeholder="🔍 ग्रंथ खोजें…" autocomplete="off"><a href="/granthalaya/#old" onclick="try{{localStorage.setItem('gview','old')}}catch(e){{}}">पुराना रूप</a></div>
{''.join(shelves)}
<p class="none" id="none">कोई ग्रंथ नहीं मिला।</p>
<div class="foot"><b>नियति · ग्रंथालय</b>किसी पोथी को छुएँ — वह खुलेगी, फिर “पाठ आरम्भ करें” दबाएँ।</div>
</div>
<div id="open" role="dialog" aria-modal="true"><div class="patra"><button class="x" aria-label="बंद करें">✕</button><div class="sri">॥ श्रीः ॥</div><h3 id="ot"></h3><div class="rule"></div><p id="os"></p><div id="og"></div><a class="go" id="op" href="#">📜 पोथी-रूप में पढ़ें</a><a class="go alt" id="oh" href="#">📖 पुराने रूप में खोलें</a></div></div>
{lk_js2}
<script>
const D={DATA};const O=document.getElementById('open');
document.querySelectorAll('.pothi').forEach(b=>b.addEventListener('click',()=>{{const d=D[b.dataset.i];ot.textContent=d.t;os.textContent=d.s;og.innerHTML=d.g.map(x=>'<span class="tg">'+x.replace(/[<&]/g,'')+'</span>').join('');oh.href=d.h;op.style.display=d.p?'':'none';op.href='pothi.html?g='+b.dataset.i;oh.textContent=d.p?'📖 पुराने रूप में खोलें':(d.g.includes('उपकरण')?'🧭 खोलें':'📖 पाठ आरम्भ करें');O.classList.add('on')}}));
O.addEventListener('click',e=>{{if(e.target===O||e.target.classList.contains('x'))O.classList.remove('on')}});
document.addEventListener('keydown',e=>{{if(e.key==='Escape')O.classList.remove('on')}});
q.addEventListener('input',()=>{{const v=q.value.trim();let n=0;document.querySelectorAll('.shelf').forEach(s=>{{let c=0;s.querySelectorAll('.pothi').forEach(b=>{{const d=D[b.dataset.i];const ok=!v||(d.t+' '+d.s).includes(v);b.classList.toggle('hid',!ok);c+=ok}});s.style.display=c?'':'none';n+=c}});none.style.display=n?'none':'block'}});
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
