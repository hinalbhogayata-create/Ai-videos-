import os, shutil
W = '/home/user/Ai-videos-/website'
SRC = '/tmp/claude-0/-home-user-Ai-videos-/aaa54d12-cb61-5683-933c-c0ad20607f73/scratchpad/artifact-files/d62249f1-9ecb-4f2e-b7bf-7faedb528d25'
D = f'{W}/granthalaya/dakshin-puja-paddhati'
os.makedirs(D, exist_ok=True)
shutil.copy(f'{SRC}/acharya.jpg', f'{D}/acharya.jpg')

# Priest lock: same password/session as the Kundli app and Pandit Portal
LOCK_HEAD = '''<meta name="robots" content="noindex, nofollow">
<script>try{if(localStorage.getItem("niyati-acharya")!=="726641d49087d4c9ff612dbc80a9325ad3691e6d1ea4f00e681c08435c7a8b97")document.documentElement.classList.add("nlock")}catch(e){document.documentElement.classList.add("nlock")}</script>
<style>html.nlock body>*:not(#nLock){display:none!important}#nLock{display:none}html.nlock #nLock{display:grid;min-height:100vh;place-items:center;padding:2rem;background:radial-gradient(circle at 50% 0%,#8a1a2c,#3f0812 70%);font-family:Mukta,sans-serif}
#nLock form{width:min(400px,100%);background:#fff8ec;border-radius:22px;padding:2rem;text-align:center;border-top:5px solid #d4a437;box-shadow:0 30px 70px rgba(0,0,0,.45)}
#nLock img{width:90px}#nLock h1{color:#6b1020;font-family:"Yatra One",serif;font-weight:400;font-size:1.6rem;margin:.4rem 0}#nLock p{color:#6e5a4c;font-size:.9rem;margin:0 0 1rem}
#nLock input{width:100%;padding:.8rem;border:1px solid #e3cfb5;border-radius:10px;font:inherit;font-size:1rem}#nLock button{width:100%;margin-top:.8rem;padding:.8rem;border:0;border-radius:40px;background:linear-gradient(135deg,#f59e0b,#c4570b);color:#fff;font:inherit;font-weight:700;cursor:pointer}
#nLock .e{color:#b3261e;min-height:1.2em;margin:.6rem 0 0}#nLock a{color:#6b1020;font-size:.85rem}
.nbar{position:fixed;left:12px;bottom:12px;z-index:50;display:flex;gap:6px}.nbar a{background:#3f0812;color:#f1cf73;border:1px solid #d4a437;border-radius:30px;padding:8px 14px;text-decoration:none;font:600 14px Mukta,sans-serif;box-shadow:0 6px 16px rgba(0,0,0,.3)}</style>
'''
LOCK_BODY = '''<div id="nLock"><form id="nLockF"><img src="../../images/niyati-brand.webp" alt="Niyati"><h1>ग्रंथालय · Granthalaya</h1><p>केवल पुरोहितों के लिए · Priests only</p>
<input type="password" id="nLockP" placeholder="Password" autocomplete="current-password" required><button type="submit">🔓 खोलें · Open</button><p class="e" id="nLockE"></p><a href="../../index.html">🏠 Home</a> · <a href="../../portal.html">← Pandit Portal</a></form></div>
<div class="nbar"><a href="../../index.html">🏠 Home</a><a href="../../portal.html">🔐 Portal</a><a href="../">📚 ग्रंथालय</a></div>
<script>document.getElementById("nLockF").addEventListener("submit",async e=>{e.preventDefault();try{const b=await crypto.subtle.digest("SHA-256",new TextEncoder().encode("niyati-jyotish-karyalaya:"+document.getElementById("nLockP").value.trim()));const h=[...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,"0")).join("");if(h==="726641d49087d4c9ff612dbc80a9325ad3691e6d1ea4f00e681c08435c7a8b97"){localStorage.setItem("niyati-acharya",h);document.documentElement.classList.remove("nlock")}else document.getElementById("nLockE").textContent="पासवर्ड ग़लत है · Wrong password"}catch(x){document.getElementById("nLockE").textContent="https से खोलें"}});</script>
'''
s = open(f'{SRC}/index.html', encoding='utf-8').read()
s = s.replace('<head>', '<head>\n' + LOCK_HEAD, 1)
s = s.replace('<body>', '<body>\n' + LOCK_BODY, 1)
s = s.replace('<title>दक्षिण भारतीय वैदिक पूजा पद्धति</title>', '<title>दक्षिण भारतीय वैदिक पूजा पद्धति · Niyati ग्रंथालय</title><link rel="icon" href="../../images/favicon.png" type="image/png">', 1)
open(f'{D}/index.html', 'w', encoding='utf-8').write(s)

# Granthalaya index (locked)
BOOKS = [('dakshin-puja-paddhati', '📜', 'दक्षिण भारतीय वैदिक पूजा पद्धति', 'South Indian Vedic Puja Paddhati · पंचांग, संकल्प, अय्यप्पा, सुब्रह्मण्य, वेङ्कटेश्वर, ललिता')]
cards = ''.join(f'<a class="bk" href="{slug}/"><span class="i">{ic}</span><span><b>{hi}</b><small>{en}</small></span></a>' for slug, ic, hi, en in BOOKS)
idx = f'''<!DOCTYPE html>
<html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ग्रंथालय · Niyati Granthalaya</title><link rel="icon" href="../images/favicon.png" type="image/png">
<link href="https://fonts.googleapis.com/css2?family=Mukta:wght@400;600;700&family=Yatra+One&display=swap" rel="stylesheet">
{LOCK_HEAD.replace('../../', '../')}
<style>body{{margin:0;min-height:100vh;font-family:Mukta,sans-serif;background:radial-gradient(circle at 50% 0%,#8a1a2c,#3f0812 70%);color:#fff}}
.w{{max-width:860px;margin:0 auto;padding:2rem 1.2rem 5rem}}.top{{display:flex;align-items:center;gap:.8rem;margin-bottom:1.6rem}}.top img{{width:58px}}
h1{{font-family:"Yatra One",serif;font-weight:400;color:#f1cf73;margin:0;font-size:2rem}}.top small{{color:#e9d6c0}}
.bk{{display:flex;gap:1rem;align-items:center;background:#fff8ec;color:#2b1a12;border-radius:16px;padding:1.1rem 1.2rem;text-decoration:none;border-left:5px solid #e8731a;margin-bottom:1rem;transition:transform .2s}}
.bk:hover{{transform:translateY(-3px)}}.bk .i{{font-size:2rem;width:58px;height:58px;border-radius:50%;display:grid;place-items:center;background:#fbeed8;flex:none}}
.bk b{{display:block;color:#6b1020;font-size:1.25rem}}.bk small{{color:#6e5a4c}}</style></head>
<body>
{LOCK_BODY.replace('../../', '../').replace('<a href="../">📚 ग्रंथालय</a>', '')}
<div class="w"><div class="top"><img src="../images/niyati-brand.webp" alt=""><div><h1>📚 ग्रंथालय</h1><small>Niyati Granthalaya · पूजा पद्धति · Priests only</small></div></div>
{cards}</div>
</body></html>'''
open(f'{W}/granthalaya/index.html', 'w', encoding='utf-8').write(idx)

r = open(f'{W}/robots.txt').read()
if '/granthalaya/' not in r:
    r = r.replace('Disallow: /namkaran/', 'Disallow: /namkaran/\nDisallow: /granthalaya/')
    open(f'{W}/robots.txt', 'w').write(r)
print('ok')
