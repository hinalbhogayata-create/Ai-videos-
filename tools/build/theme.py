# usage: python3 theme.py <ghp> — पंडित पोर्टल (portal.html) का नया रंग-रूप: गहरा केसरिया-चन्दन (गेरुआ) + सुनहरा; फ़ोटो दाहिनी ओर, अभिवादन हटाया,
# पारंपरिक लिखावट: देवनागरी शीर्षक "Yatra One", अंग्रेज़ी शीर्षक "Cormorant Garamond", सामान्य पाठ "Lora" + "Noto Serif Devanagari".
# सब कुछ अन्त में एक <!--theme--> खण्ड में जुड़ता है, ताकि पुराने सभी नियम इसके नीचे दब जाएँ। Idempotent.
import re, sys
S = sys.argv[1]; P = S + '/portal.html'
FONTS = ('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Yatra+One&family=Cormorant+Garamond:wght@600;700&family=Lora:wght@400;500;600;700&family=Noto+Serif+Devanagari:wght@400;500;600;700&display=swap" rel="stylesheet">')
CSS = r'''
:root{--m:#7a2a08;--md:#3b1206;--g:#e0a83a;--gl:#ffd58a;--sf:#ff8c1a;--line:rgba(255,213,138,.28);--glass:rgba(255,255,255,.08);--dv:"Yatra One","Tiro Devanagari Hindi",serif;--tx:"Lora","Noto Serif Devanagari",serif;--en:"Cormorant Garamond","Lora",serif}
body{background:#2a0c04!important;font-family:var(--tx)!important;color:#fff7ea}
.bg{background:radial-gradient(120% 75% at 50% -10%,#a8430e 0%,#6a2208 34%,#2a0c04 72%)!important}
.bg i:nth-child(1){background:#ff9a2e!important;opacity:.42!important}
.bg i:nth-child(2){background:#c2361b!important;opacity:.45!important}
.bg i:nth-child(3){background:#f2b544!important;opacity:.35!important}
.bg::after{opacity:.08!important}
/* ताला-पृष्ठ */
.box{background:linear-gradient(170deg,#fffaf0,#fff0d4)!important;border:1.5px solid #e9b55a;box-shadow:0 30px 80px rgba(20,4,0,.6),0 0 0 6px rgba(255,213,138,.12)!important}
.box h1{font-family:var(--en)!important;font-weight:700!important;color:#7a2a08!important;font-size:2.1rem!important;letter-spacing:.02em}
.box .hi{font-family:var(--dv)!important;color:#c4500a!important;font-size:1.15rem;line-height:1.5}
.go{background:linear-gradient(135deg,#ffb23e,#ff8c1a 55%,#d2560b)!important;box-shadow:0 8px 20px rgba(255,140,26,.35);font-family:var(--tx)!important;font-size:1.05rem!important}
.box input:focus{outline:2px solid #ff8c1a!important}
.box .links{color:#7a2a08!important}
/* डैशबोर्ड */
.top h2{font-family:var(--en)!important;font-weight:700!important;color:#ffd58a!important;letter-spacing:.01em;font-size:1.55rem!important;white-space:nowrap}
.top small{font-family:var(--tx);color:#f6dcc0!important}
.btn{color:#ffd58a!important;border-color:rgba(255,213,138,.38)!important;background:rgba(255,255,255,.08)!important}
.glass{background:linear-gradient(150deg,rgba(255,255,255,.12),rgba(255,255,255,.04))!important;border-color:rgba(255,213,138,.3)!important}
.greet{background:linear-gradient(150deg,rgba(255,150,60,.28),rgba(90,25,5,.35))!important;border:1.5px solid rgba(255,213,138,.5)!important}
/* अभिवादन (शुभ रात्रि आदि) हटाया; फ़ोटो दाहिनी ओर, लिखावट बाईं ओर */
#g1,.greet .g1{display:none!important}
.greet .pach{flex-direction:row-reverse!important;justify-content:space-between!important;margin-top:0!important}
.greet .pach>div{text-align:left;flex:1;min-width:0}
.greet .pach img{margin-bottom:-1.4rem}
.pach .an{font-family:var(--dv)!important;font-weight:400;font-size:1.35rem!important;color:#fff}
.pach .ad{color:#ffc061!important;font-family:var(--tx)!important}
.pach .as{font-family:var(--tx)!important;color:#fbe3c8!important}
.pach .an:before{color:#ffc061!important;font-family:var(--tx)!important}
.date,.india{font-family:var(--tx);color:#fbe3c8!important}
.gk{background:radial-gradient(120% 90% at 50% 25%,rgba(255,210,120,.30),rgba(120,40,8,.35) 62%)!important;border-color:#e0a83a!important}
.gk *{font-family:var(--dv)}
.tile b,.folder b,.lnk b{font-family:var(--dv)!important;font-weight:400!important;letter-spacing:.01em}
.tile span,.folder small,.lnk small{font-family:var(--tx)!important;color:#f6dcc0!important}
#portal .tile .ic{box-shadow:0 0 0 2px #ffd58a,0 8px 18px rgba(20,4,0,.45)!important}
.sec,.pskp h3{font-family:var(--dv)!important;color:#ffd58a!important;font-weight:400}
.folder .fi{background:linear-gradient(135deg,#ffb23e,#d2560b)!important}
.folder:hover,.folder.on,.lnk:hover{background:rgba(255,213,138,.15)!important}
.search input{font-family:var(--tx)!important}
.foot{font-family:var(--tx);color:#e9c7a5!important}
@media(max-width:420px){.top h2{font-size:1.3rem!important}.top img{width:44px!important;height:44px!important}.top .acts{gap:.35rem!important}.top .btn{padding:.45rem .75rem!important}}
'''
BLOCK = '<!--theme-->' + FONTS + '<style>' + re.sub(r'\n\s*', '', CSS) + '</style><!--/theme-->\n'
t = open(P, encoding='utf-8').read()
t = re.sub(r'<!--theme-->.*?<!--/theme-->\n?', '', t, flags=re.S)
i = t.rfind('</html>'); assert i > 0
t = t[:i] + BLOCK + t[i:]
t = t.replace("textContent = (h < 12 ?", "textContent = h < 12 ?").replace("'🌙 शुभ रात्रि') + ', पंडित जी 🙏';", "'🌙 शुभ रात्रि';")
t = re.sub(r'<meta name="theme-color" content="[^"]*" />', '<meta name="theme-color" content="#3b1206" />', t)
open(P, 'w', encoding='utf-8').write(t)
m = S + '/portal.webmanifest'
w = open(m, encoding='utf-8').read(); w2 = re.sub(r'"theme_color": "[^"]*"', '"theme_color": "#3b1206"', w)
if w2 != w: open(m, 'w', encoding='utf-8').write(w2)
print('theme ok')
