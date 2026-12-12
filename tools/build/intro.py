# usage: python3 intro.py <ghp>  — injects the Niyati intro (splash) into every portal page. Idempotent.
import re, glob, sys
S = sys.argv[1]

CSS = r'''
#nIntro{position:fixed;inset:0;z-index:2147483000;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:0;overflow:hidden;
 background:radial-gradient(120% 80% at 50% 42%,#8e1b16 0%,#5c0a0a 45%,#2a0406 100%);color:#f6e3b8;text-align:center;cursor:pointer;
 font-family:"Tiro Devanagari Hindi","Noto Serif Devanagari","Kohinoor Devanagari",serif;-webkit-tap-highlight-color:transparent;transition:opacity .55s ease,transform .55s ease}
#nIntro.out{opacity:0;transform:scale(1.06);pointer-events:none}
#nIntro .ni-bg{position:absolute;inset:-20%;opacity:.13;background:repeating-conic-gradient(from 0deg at 50% 46%,#f1cf73 0 3deg,transparent 3deg 15deg);animation:niSpin 40s linear infinite}
#nIntro .ni-tor{position:absolute;top:0;left:0;right:0;height:26px;display:flex;justify-content:space-around;pointer-events:none}
#nIntro .ni-tor i{width:16px;height:16px;margin-top:-4px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#ffd36b,#f28c00 60%,#b55300);box-shadow:0 2px 4px rgba(0,0,0,.35);animation:niDrop .6s cubic-bezier(.3,1.6,.5,1) both}
#nIntro .ni-tor i:nth-child(even){background:radial-gradient(circle at 40% 35%,#fff1b0,#f1cf73 55%,#c99a2e)}
#nIntro .ni-om{font-size:clamp(15px,4vw,19px);letter-spacing:.06em;color:#f1cf73;opacity:0;animation:niUp .7s .15s ease forwards}
#nIntro .ni-st{position:relative;width:min(250px,62vw);aspect-ratio:1;margin:14px 0 10px;display:grid;place-items:center}
#nIntro .ni-st svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
#nIntro .ni-r1{animation:niSpin 14s linear infinite;transform-origin:50% 50%}
#nIntro .ni-r2{animation:niSpin 22s linear infinite reverse;transform-origin:50% 50%}
#nIntro .ni-pt{stroke-dasharray:420;stroke-dashoffset:420;animation:niDraw 1.3s .1s ease forwards}
#nIntro .ni-glow{position:absolute;width:74%;height:74%;border-radius:50%;background:radial-gradient(circle,rgba(255,214,120,.55),rgba(255,170,60,0) 70%);animation:niPulse 2.4s ease-in-out infinite}
#nIntro .ni-logo{position:relative;width:62%;height:62%;border-radius:50%;object-fit:contain;filter:drop-shadow(0 6px 18px rgba(0,0,0,.45));opacity:0;transform:scale(.6) rotate(-12deg);animation:niLogo .9s .25s cubic-bezier(.2,1.3,.4,1) forwards}
#nIntro .ni-app{margin:4px 18px 0;font:400 clamp(28px,8vw,44px)/1.2 "Yatra One","Tiro Devanagari Hindi",serif;color:#ffd77a;text-shadow:0 2px 0 #5c0a0a,0 0 22px rgba(255,190,80,.45);opacity:0;animation:niUp .7s .7s ease forwards}
#nIntro .ni-sub{margin:6px 18px 0;font-size:clamp(14px,3.8vw,17px);letter-spacing:.05em;color:#f6e3b8;opacity:0;animation:niUp .7s .9s ease forwards}
#nIntro .ni-ach{margin:12px 18px 0;font-size:clamp(13px,3.4vw,15px);color:#e9c98a;opacity:0;animation:niUp .7s 1.05s ease forwards}
#nIntro .ni-bar{width:min(220px,56vw);height:3px;margin-top:22px;border-radius:3px;background:rgba(241,207,115,.22);overflow:hidden}
#nIntro .ni-bar b{display:block;height:100%;width:100%;transform-origin:left;transform:scaleX(0);background:linear-gradient(90deg,#f28c00,#ffd77a);animation:niBar var(--nd,2.6s) linear forwards}
#nIntro .ni-skip{position:absolute;bottom:max(18px,env(safe-area-inset-bottom));font-size:13px;color:rgba(246,227,184,.6)}
#nIntro.q .ni-om,#nIntro.q .ni-ach{display:none}
@keyframes niSpin{to{transform:rotate(360deg)}}
@keyframes niUp{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
@keyframes niLogo{to{opacity:1;transform:none}}
@keyframes niDraw{to{stroke-dashoffset:0}}
@keyframes niPulse{0%,100%{transform:scale(.92);opacity:.75}50%{transform:scale(1.08);opacity:1}}
@keyframes niBar{to{transform:scaleX(1)}}
@keyframes niDrop{from{transform:translateY(-30px);opacity:0}}
@media (prefers-reduced-motion:reduce){#nIntro *{animation-duration:.01s!important;animation-delay:0s!important;animation-iteration-count:1!important}}
'''

# 16-petal lotus ring + dotted ring, drawn in gold
def petals():
    out = []
    import math
    for k in range(16):
        a = k * 22.5
        out.append(f'<path class="ni-pt" transform="rotate({a} 100 100)" d="M100 10 C110 24 110 36 100 46 C90 36 90 24 100 10Z"/>')
    return ''.join(out)

SVG = ('<svg viewBox="0 0 200 200" aria-hidden="true">'
       '<g class="ni-r2" fill="none" stroke="#f1cf73" stroke-width="1.2" opacity=".55">' + petals() + '</g>'
       '<g class="ni-r1" fill="none" stroke="#ffd77a"><circle cx="100" cy="100" r="62" stroke-width="1.6" stroke-dasharray="2 5"/>'
       '<circle cx="100" cy="100" r="68" stroke-width=".8" opacity=".7"/></g>'
       '<circle cx="100" cy="100" r="95" fill="none" stroke="#c99a2e" stroke-width=".8" opacity=".5"/></svg>')

JS = r'''(function(){try{
var P=location.pathname,K="nIntro:"+P,ss=window.sessionStorage;
if(ss&&ss.getItem(K))return;
var first=!(ss&&ss.getItem("nIntro:any"));
var M=[[/\/portal/,"पंडित पोर्टल"],[/granthalaya\/vastu/,"वास्तु विचार"],[/aaj-ka-panchang/,"सङ्कल्प पञ्चाङ्ग"],[/\/kundli/,"कुण्डली"],[/\/muhurat/,"मुहूर्त एवं पंचांग"],[/granthalaya\/?(index\.html)?$/,"नियति ग्रंथालय"]];
var app="";for(var i=0;i<M.length;i++)if(M[i][0].test(P)){app=M[i][1];break}
if(!app)app=(document.title||"नियति").split(/\s[·|—–-]\s|\s\|\s/)[0];
var D=first?2700:1300;
var st=document.createElement("style");st.textContent=__CSS__;document.documentElement.appendChild(st);
var d=document.createElement("div");d.id="nIntro";if(!first)d.className="q";d.setAttribute("role","img");d.setAttribute("aria-label","नियति · "+app);
d.style.setProperty("--nd",D+"ms");
var tor="";for(var j=0;j<13;j++)tor+='<i style="animation-delay:'+(j*0.04)+'s"></i>';
d.innerHTML='<div class="ni-bg"></div><div class="ni-tor">'+tor+'</div><div class="ni-om">॥ श्री गणेशाय नमः ॥</div><div class="ni-st"><div class="ni-glow"></div>'+__SVG__+'<img class="ni-logo" src="/images/niyati-brand.webp" alt=""></div><div class="ni-app"></div><div class="ni-sub">Niyati · Hindu Religious Work Service</div><div class="ni-ach">आचार्य श्री हिनलभाई भोगायता</div><div class="ni-bar"><b></b></div><div class="ni-skip">छूकर आगे बढ़ें · tap to skip</div>';
d.querySelector(".ni-app").textContent=app;
document.documentElement.appendChild(d);
try{ss.setItem(K,"1");ss.setItem("nIntro:any","1")}catch(e){}
var gone=false;function end(){if(gone)return;gone=true;d.classList.add("out");setTimeout(function(){d.remove();st.remove()},600)}
d.addEventListener("click",end);setTimeout(end,D);
}catch(e){var x=document.getElementById("nIntro");if(x)x.remove()}})();'''

import json
snippet = ('<!--intro--><script>/* नियति इंट्रो: ऐप खुलते ही */' +
           JS.replace('__CSS__', json.dumps(re.sub(r'\n\s*', '', CSS))).replace('__SVG__', json.dumps(SVG)) +
           '</script><!--/intro-->')

pages = [S + '/portal.html', S + '/granthalaya/index.html', S + '/kundli/index.html', S + '/muhurat/index.html'] + glob.glob(S + '/granthalaya/*/index.html')
n = 0
for f in pages:
    t = open(f, encoding='utf-8').read()
    if 'location.replace(' in t[:1500]:
        continue  # redirect stubs
    t = re.sub(r'<!--intro-->.*?<!--/intro-->', '', t, flags=re.S)
    m = re.search(r'<head[^>]*>', t)
    # place after the auto-update block if present, else right after <head>
    k = t.find('<!--/au-->')
    i = k + len('<!--/au-->') if k != -1 else m.end()
    t = t[:i] + snippet + t[i:]
    open(f, 'w', encoding='utf-8').write(t); n += 1
print('intro ->', n, 'pages')
