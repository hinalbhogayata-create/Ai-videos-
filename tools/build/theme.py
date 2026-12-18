# usage: python3 theme.py <ghp> — पंडित पोर्टल (portal.html) का नया रंग-रूप: गहरा राजसी नीला (रात्रि-आकाश) + केसरिया + सुनहरा,
# और नई सुन्दर लिखावट: देवनागरी शीर्षक "Amita" (हस्तलिखित-सी सुलेख शैली), अंग्रेज़ी "Cinzel", सामान्य पाठ "Mukta".
# सब कुछ अन्त में एक <!--theme--> खण्ड में जुड़ता है, ताकि पुराने सभी नियम इसके नीचे दब जाएँ। Idempotent.
import re, sys
S = sys.argv[1]; P = S + '/portal.html'
FONTS = ('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Amita:wght@400;700&family=Cinzel:wght@600;700&family=Mukta:wght@400;500;700&display=swap" rel="stylesheet">')
CSS = r'''
:root{--m:#1d2b6b;--md:#0b1438;--g:#f0b23c;--gl:#ffd27a;--sf:#ff8a1f;--line:rgba(255,210,122,.26);--glass:rgba(255,255,255,.075);--dv:"Amita","Tiro Devanagari Hindi",serif;--tx:"Mukta","Poppins",sans-serif}
body{background:#060b26!important;font-family:var(--tx)!important;color:#f4f1ff}
.bg{background:radial-gradient(120% 70% at 50% -10%,#24358f 0%,#101a52 38%,#060b26 75%)!important}
.bg i:nth-child(1){background:#ff8a1f!important;opacity:.4!important}
.bg i:nth-child(2){background:#7b3fd6!important;opacity:.5!important}
.bg i:nth-child(3){background:#f0b23c!important;opacity:.35!important}
.bg::after{opacity:.07!important;filter:sepia(1) saturate(3) hue-rotate(5deg)}
/* ताला-पृष्ठ */
.box{background:linear-gradient(170deg,#fffaf0,#fff1d6)!important;border:1.5px solid #f0c36a;box-shadow:0 30px 80px rgba(0,0,10,.6),0 0 0 6px rgba(255,210,122,.10)!important}
.box h1{font-family:"Cinzel",serif!important;color:#1d2b6b!important;font-size:1.8rem!important;letter-spacing:.04em}
.box .hi{font-family:var(--dv)!important;color:#d0590a!important;font-size:1.05rem}
.box .sub{font-family:var(--tx)}
.go{background:linear-gradient(135deg,#ffb23e,#ff8a1f 55%,#e0560b)!important;box-shadow:0 8px 20px rgba(255,138,31,.35);font-family:var(--tx)!important;font-size:1.05rem!important;letter-spacing:.02em}
.box input:focus{outline:2px solid #ff8a1f!important}
.box .links{color:#1d2b6b!important}
/* डैशबोर्ड */
.top h2{font-family:"Cinzel",serif!important;color:#ffd27a!important;letter-spacing:.02em;font-size:1.35rem!important;white-space:nowrap}
.top small{font-family:var(--tx);color:#c9cdf2!important}
.btn{color:#ffd27a!important;border-color:rgba(255,210,122,.35)!important;background:rgba(255,255,255,.07)!important}
.glass{background:linear-gradient(150deg,rgba(255,255,255,.11),rgba(255,255,255,.04))!important;border-color:rgba(255,210,122,.28)!important}
.greet{background:linear-gradient(150deg,rgba(64,86,200,.38),rgba(20,30,90,.35))!important;border:1.5px solid rgba(255,210,122,.5)!important}
.greet .g1{font-family:var(--dv)!important;font-size:1.25rem!important;color:#ffd27a!important}
.pach .an{font-family:var(--dv)!important;font-weight:700;font-size:1.35rem!important;color:#fff}
.pach .ad{color:#ffb84d!important;font-family:var(--tx)!important}
.pach .as{font-family:var(--tx)!important;color:#d8dcff!important}
.pach .an:before{color:#ffb84d!important;font-family:var(--tx)!important}
.date,.india{font-family:var(--tx);color:#d8dcff!important}
.gk{background:radial-gradient(120% 90% at 50% 25%,rgba(255,200,100,.30),rgba(40,55,140,.35) 62%)!important;border-color:#f0b23c!important}
.gk *{font-family:var(--dv)}
.tile b,.folder b,.lnk b{font-family:var(--dv)!important;font-weight:700!important}
.tile span,.folder small,.lnk small{font-family:var(--tx)!important;color:#c9cdf2!important}
#portal .tile .ic{box-shadow:0 0 0 2px #ffd27a,0 8px 18px rgba(0,0,20,.45)!important}
.sec,.pskp h3{font-family:var(--dv)!important;color:#ffd27a!important;font-weight:700}
.folder .fi{background:linear-gradient(135deg,#ffb23e,#e0560b)!important}
.folder:hover,.folder.on,.lnk:hover{background:rgba(255,210,122,.14)!important}
.search input{font-family:var(--tx)!important}
.foot{font-family:var(--tx);color:#9aa2dd!important}
@media(max-width:420px){.top h2{font-size:1.12rem!important}.top img{width:44px!important;height:44px!important}.top .acts{gap:.35rem!important}.top .btn{padding:.45rem .75rem!important}}
'''
BLOCK = '<!--theme-->' + FONTS + '<style>' + re.sub(r'\n\s*', '', CSS) + '</style><!--/theme-->\n'
t = open(P, encoding='utf-8').read()
t = re.sub(r'<!--theme-->.*?<!--/theme-->\n?', '', t, flags=re.S)
i = t.rfind('</html>'); assert i > 0
t = t[:i] + BLOCK + t[i:]
# अभिवादन के साथ "पंडित जी"
OLD = "textContent = h < 12 ? '🌅 शुभ प्रभात' : h < 17 ? '☀️ शुभ दोपहर' : h < 21 ? '🪔 शुभ संध्या' : '🌙 शुभ रात्रि';"
t = t.replace(OLD, OLD.replace('= h', '= (h').rstrip(';') + ") + ', पंडित जी 🙏';")
assert ", पंडित जी 🙏'" in t, 'greet'
t = re.sub(r'<meta name="theme-color" content="[^"]*" />', '<meta name="theme-color" content="#0b1438" />', t)
open(P, 'w', encoding='utf-8').write(t)
m = S + '/portal.webmanifest'
w = open(m, encoding='utf-8').read(); w2 = re.sub(r'"theme_color": "[^"]*"', '"theme_color": "#0b1438"', w)
if w2 != w: open(m, 'w', encoding='utf-8').write(w2)
print('theme ok')
