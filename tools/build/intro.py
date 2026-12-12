# usage: python3 intro.py <ghp>  — injects the Niyati intro (splash) into every portal page. Idempotent.
import re, glob, sys
S = sys.argv[1]

CSS = r'''
#nIntro{position:fixed;inset:0;z-index:2147483000;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:0;overflow:hidden;
 background:radial-gradient(120% 80% at 50% 42%,#8e1b16 0%,#5c0a0a 45%,#2a0406 100%);color:#f6e3b8;text-align:center;cursor:pointer;
 font-family:"Tiro Devanagari Hindi","Noto Serif Devanagari","Kohinoor Devanagari",serif;-webkit-tap-highlight-color:transparent;transition:opacity .55s ease,transform .55s ease}
#nIntro.out{opacity:0;transform:scale(1.06);pointer-events:none}
#nIntro .ni-bg{position:absolute;inset:-20%;opacity:.13;background:repeating-conic-gradient(from 0deg at 50% 46%,#f1cf73 0 3deg,transparent 3deg 15deg);animation:niSpin 120s linear infinite}
#nIntro .ni-orn{position:absolute;left:50%;width:min(340px,86vw);transform:translateX(-50%);opacity:0;animation:niFade 1.2s .2s ease forwards;pointer-events:none}
#nIntro .ni-orn.t{top:max(26px,env(safe-area-inset-top))}
#nIntro .ni-orn.b{bottom:max(46px,calc(env(safe-area-inset-bottom) + 30px));transform:translateX(-50%) scaleY(-1)}
#nIntro .ni-orn path,#nIntro .ni-orn line{stroke-dasharray:400;stroke-dashoffset:400;animation:niDraw 2s .3s ease forwards}
#nIntro .ni-cn{position:absolute;width:64px;height:64px;opacity:0;animation:niFade 1.2s .4s ease forwards;pointer-events:none}
#nIntro .ni-cn.a{top:10px;left:10px}#nIntro .ni-cn.b2{top:10px;right:10px;transform:scaleX(-1)}#nIntro .ni-cn.c{bottom:10px;left:10px;transform:scaleY(-1)}#nIntro .ni-cn.d{bottom:10px;right:10px;transform:scale(-1)}
@keyframes niFade{to{opacity:1}}
#nIntro .ni-om{font-size:clamp(15px,4vw,19px);letter-spacing:.06em;color:#f1cf73;opacity:0;animation:niUp .7s .15s ease forwards}
#nIntro .ni-st{position:relative;width:min(250px,62vw);aspect-ratio:1;margin:14px 0 10px;display:grid;place-items:center}
#nIntro .ni-st svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
#nIntro .ni-r1{animation:niSpin 40s linear infinite;transform-origin:50% 50%}
#nIntro .ni-r2{animation:niSpin 60s linear infinite reverse;transform-origin:50% 50%}
#nIntro .ni-pt{stroke-dasharray:420;stroke-dashoffset:420;animation:niDraw 1.8s .1s ease forwards}
#nIntro .ni-glow{position:absolute;width:74%;height:74%;border-radius:50%;background:radial-gradient(circle,rgba(255,214,120,.55),rgba(255,170,60,0) 70%);animation:niPulse 3.6s ease-in-out infinite}
#nIntro .ni-logo{position:relative;width:62%;height:62%;border-radius:50%;object-fit:contain;filter:drop-shadow(0 6px 18px rgba(0,0,0,.45));opacity:0;transform:scale(.6) rotate(-12deg);animation:niLogo 1.2s .25s cubic-bezier(.2,1.3,.4,1) forwards}
#nIntro .ni-app{margin:4px 18px 0;font:400 clamp(28px,8vw,44px)/1.2 "Yatra One","Tiro Devanagari Hindi",serif;color:#ffd77a;text-shadow:0 2px 0 #5c0a0a,0 0 22px rgba(255,190,80,.45);opacity:0;animation:niUp .7s .7s ease forwards}
#nIntro .ni-sub{margin:6px 18px 0;font-size:clamp(14px,3.8vw,17px);letter-spacing:.05em;color:#f6e3b8;opacity:0;animation:niUp .7s .9s ease forwards}
#nIntro .ni-ach{margin:12px 18px 0;font-size:clamp(13px,3.4vw,15px);color:#e9c98a;opacity:0;animation:niUp .7s 1.05s ease forwards}
#nIntro .ni-bar{width:min(220px,56vw);height:3px;margin-top:22px;border-radius:3px;background:rgba(241,207,115,.22);overflow:hidden}
#nIntro .ni-bar b{display:block;height:100%;width:100%;transform-origin:left;transform:scaleX(0);background:linear-gradient(90deg,#f28c00,#ffd77a);animation:niBar var(--nd,2.6s) linear forwards}
#nIntro .ni-skip{position:absolute;bottom:max(18px,env(safe-area-inset-bottom));font-size:13px;color:rgba(246,227,184,.6)}
#nIntro.q .ni-om,#nIntro.q .ni-ach{display:none}
#nIntro .ni-tx{display:flex;flex-direction:column;align-items:center}
@media (max-height:520px) and (orientation:landscape){#nIntro{flex-direction:row;flex-wrap:wrap;align-content:center;column-gap:34px}#nIntro .ni-om{width:100%;margin-bottom:4px}#nIntro .ni-st{width:min(52vh,220px);margin:0}#nIntro .ni-orn{display:none}#nIntro .ni-app{font-size:clamp(26px,7vh,38px)}#nIntro .ni-bar{margin-top:14px}#nIntro .ni-skip{bottom:8px}}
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
var mapped=!!app;if(!app)app=(document.title||"नियति ग्रंथालय").split(/\s[·|—–-]\s|\s\|\s/)[0];
var D=first?3400:1500;
var st=document.createElement("style");st.textContent=__CSS__;document.documentElement.appendChild(st);
var d=document.createElement("div");d.id="nIntro";if(!first)d.className="q";d.setAttribute("role","img");d.setAttribute("aria-label","नियति · "+app);
d.style.setProperty("--nd",D+"ms");
var orn=__ORN__;
d.innerHTML='<div class="ni-bg"></div>'+orn+'<div class="ni-om">॥ श्री गणेशाय नमः ॥</div><div class="ni-st"><div class="ni-glow"></div>'+__SVG__+'<img class="ni-logo" src="/images/niyati-brand.webp" alt=""></div><div class="ni-tx"><div class="ni-app"></div><div class="ni-sub">Niyati · Hindu Religious Work Service</div><div class="ni-ach">आचार्य श्री हिनलभाई भोगायता</div><div class="ni-bar"><b></b></div></div><div class="ni-skip">छूकर आगे बढ़ें · tap to skip</div>';
d.querySelector(".ni-app").textContent=app;
if(!mapped)document.addEventListener("DOMContentLoaded",function(){var a=(document.title||"").split(/\s[·|—–-]\s|\s\|\s/)[0];if(a){var e=d.querySelector(".ni-app");if(e)e.textContent=a}});
document.documentElement.appendChild(d);
try{ss.setItem(K,"1");ss.setItem("nIntro:any","1")}catch(e){}
var gone=false;function end(){if(gone)return;gone=true;d.classList.add("out");setTimeout(function(){d.remove();st.remove()},600)}
d.addEventListener("click",end);setTimeout(end,D);
}catch(e){var x=document.getElementById("nIntro");if(x)x.remove()}})();'''

import json
ORN_ALL = '<svg class="ni-orn t" viewBox="0 0 340 40" aria-hidden="true" fill="none" stroke="#e8c26a" stroke-width="1.3" stroke-linecap="round"><line x1="10" y1="20" x2="128" y2="20"/><line x1="212" y1="20" x2="330" y2="20"/><path d="M128 20c8-10 16-12 22-6M212 20c-8-10-16-12-22-6"/><path d="M170 6c6 6 10 10 10 14s-4 9-10 14c-6-5-10-10-10-14s4-8 10-14z" fill="rgba(241,207,115,.18)"/><path d="M158 20c-4-6-2-11 3-12M182 20c4-6 2-11-3-12M150 22c-6 2-10 0-12-3M190 22c6 2 10 0 12-3"/><circle cx="170" cy="20" r="2.4" fill="#ffd77a" stroke="none"/><circle cx="6" cy="20" r="2" fill="#e8c26a" stroke="none"/><circle cx="334" cy="20" r="2" fill="#e8c26a" stroke="none"/></svg><svg class="ni-orn b" viewBox="0 0 340 40" aria-hidden="true" fill="none" stroke="#e8c26a" stroke-width="1.3" stroke-linecap="round"><line x1="10" y1="20" x2="128" y2="20"/><line x1="212" y1="20" x2="330" y2="20"/><path d="M128 20c8-10 16-12 22-6M212 20c-8-10-16-12-22-6"/><path d="M170 6c6 6 10 10 10 14s-4 9-10 14c-6-5-10-10-10-14s4-8 10-14z" fill="rgba(241,207,115,.18)"/><path d="M158 20c-4-6-2-11 3-12M182 20c4-6 2-11-3-12M150 22c-6 2-10 0-12-3M190 22c6 2 10 0 12-3"/><circle cx="170" cy="20" r="2.4" fill="#ffd77a" stroke="none"/><circle cx="6" cy="20" r="2" fill="#e8c26a" stroke="none"/><circle cx="334" cy="20" r="2" fill="#e8c26a" stroke="none"/></svg><svg class="ni-cn a" viewBox="0 0 64 64" aria-hidden="true" fill="none" stroke="#c99a2e" stroke-width="1.2" opacity=".8"><path d="M4 60V14Q4 4 14 4h46"/><path d="M10 54V18q0-8 8-8h36" opacity=".6"/><path d="M14 14q8 2 10 10q-8-2-10-10z" fill="rgba(241,207,115,.25)"/></svg><svg class="ni-cn b2" viewBox="0 0 64 64" aria-hidden="true" fill="none" stroke="#c99a2e" stroke-width="1.2" opacity=".8"><path d="M4 60V14Q4 4 14 4h46"/><path d="M10 54V18q0-8 8-8h36" opacity=".6"/><path d="M14 14q8 2 10 10q-8-2-10-10z" fill="rgba(241,207,115,.25)"/></svg><svg class="ni-cn c" viewBox="0 0 64 64" aria-hidden="true" fill="none" stroke="#c99a2e" stroke-width="1.2" opacity=".8"><path d="M4 60V14Q4 4 14 4h46"/><path d="M10 54V18q0-8 8-8h36" opacity=".6"/><path d="M14 14q8 2 10 10q-8-2-10-10z" fill="rgba(241,207,115,.25)"/></svg><svg class="ni-cn d" viewBox="0 0 64 64" aria-hidden="true" fill="none" stroke="#c99a2e" stroke-width="1.2" opacity=".8"><path d="M4 60V14Q4 4 14 4h46"/><path d="M10 54V18q0-8 8-8h36" opacity=".6"/><path d="M14 14q8 2 10 10q-8-2-10-10z" fill="rgba(241,207,115,.25)"/></svg>'
snippet = ('<!--intro--><script>/* नियति इंट्रो: ऐप खुलते ही */' +
           JS.replace('__CSS__', json.dumps(re.sub(r'\n\s*', '', CSS))).replace('__SVG__', json.dumps(SVG)).replace('__ORN__', json.dumps(ORN_ALL)) +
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
