# usage: python3 intro.py <ghp>  — injects the Niyati intro (splash) into every portal page. Idempotent.
# Simple and calm: dark maroon, a soft breathing glow, the Niyati logo appearing with a light sweep, the app name.
# No borders, rings or frames anywhere.
import re, glob, sys, json
S = sys.argv[1]

CSS = r'''
#nIntro{position:fixed;inset:0;z-index:2147483000;display:flex;flex-direction:column;align-items:center;justify-content:center;overflow:hidden;
 background:radial-gradient(90% 70% at 50% 45%,#6e1018 0%,#3d070c 55%,#1e0306 100%);color:#f6e3b8;text-align:center;cursor:pointer;
 font-family:"Tiro Devanagari Hindi","Noto Serif Devanagari","Kohinoor Devanagari",serif;-webkit-tap-highlight-color:transparent;transition:opacity .7s ease,transform .7s ease}
#nIntro.out{opacity:0;transform:scale(1.04);pointer-events:none}
#nIntro .ni-glow{position:absolute;left:50%;top:44%;width:min(520px,120vw);aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;
 background:radial-gradient(circle,rgba(255,196,96,.38) 0%,rgba(255,150,60,.14) 38%,rgba(255,150,60,0) 66%);opacity:0;animation:niGlow 1.4s ease forwards,niBreath 4.5s 1.4s ease-in-out infinite}
#nIntro .ni-dust{position:absolute;inset:0;pointer-events:none}
#nIntro .ni-dust i{position:absolute;bottom:-10px;width:4px;height:4px;border-radius:50%;background:#ffd98a;box-shadow:0 0 8px 2px rgba(255,210,120,.7);opacity:0;animation:niRise 6s linear infinite}
#nIntro .ni-om{position:relative;font-size:clamp(14px,3.8vw,17px);letter-spacing:.08em;color:#e8c27a;opacity:0;animation:niUp 1s .2s ease forwards}
#nIntro .ni-lg{position:relative;width:min(190px,48vw);aspect-ratio:1;margin:18px 0 14px;border-radius:50%;overflow:hidden;opacity:0;transform:scale(.86);filter:blur(10px);
 animation:niLogo 1.3s .25s cubic-bezier(.2,.9,.3,1) forwards;box-shadow:0 18px 50px rgba(0,0,0,.45)}
#nIntro .ni-lg img{width:100%;height:100%;object-fit:contain;display:block}
#nIntro .ni-lg:after{content:"";position:absolute;top:-20%;bottom:-20%;left:-60%;width:40%;transform:skewX(-18deg) translateX(0);
 background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.55),rgba(255,255,255,0));animation:niShine 1.1s 1.3s ease-in-out forwards}
#nIntro .ni-tx{position:relative;display:flex;flex-direction:column;align-items:center}
#nIntro .ni-app{margin:0 18px;font:400 clamp(30px,8.5vw,46px)/1.2 "Yatra One","Tiro Devanagari Hindi",serif;color:#ffd77a;letter-spacing:0;text-shadow:0 0 24px rgba(255,190,80,.35);
 opacity:0;animation:niName 1.1s 1s ease forwards}
#nIntro .ni-sub{margin:8px 18px 0;font-size:clamp(13px,3.6vw,16px);letter-spacing:.12em;color:rgba(246,227,184,.85);opacity:0;animation:niUp 1s 1.35s ease forwards}
#nIntro .ni-skip{position:absolute;bottom:max(20px,env(safe-area-inset-bottom));font-size:12.5px;letter-spacing:.06em;color:rgba(246,227,184,.45);opacity:0;animation:niUp 1s 1.8s ease forwards}
#nIntro.q .ni-om{display:none}
#nIntro.q .ni-lg{width:min(150px,40vw);animation-delay:.05s;animation-duration:.8s}
#nIntro.q .ni-lg:after{animation-delay:.6s;animation-duration:.8s}
#nIntro.q .ni-app{animation-delay:.35s;animation-duration:.7s}
#nIntro.q .ni-sub{animation-delay:.55s;animation-duration:.7s}
#nIntro.q .ni-glow{animation-duration:.6s,4.5s;animation-delay:0s,.6s}
@keyframes niGlow{to{opacity:1}}
@keyframes niBreath{0%,100%{transform:translate(-50%,-50%) scale(1);opacity:1}50%{transform:translate(-50%,-50%) scale(1.08);opacity:.8}}
@keyframes niLogo{to{opacity:1;transform:none;filter:none}}
@keyframes niShine{to{transform:skewX(-18deg) translateX(520%)}}
@keyframes niUp{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
@keyframes niName{from{opacity:0;filter:blur(6px);transform:translateY(8px)}to{opacity:1;filter:none;transform:none}}
@keyframes niRise{0%{opacity:0;transform:translateY(0)}15%{opacity:.9}85%{opacity:.5}100%{opacity:0;transform:translateY(-100vh)}}
@media (max-height:520px) and (orientation:landscape){#nIntro{flex-direction:row;flex-wrap:wrap;align-content:center;column-gap:36px}#nIntro .ni-om{width:100%;margin-bottom:6px}#nIntro .ni-lg{width:min(46vh,190px);margin:0}#nIntro .ni-skip{bottom:8px}}
@media (prefers-reduced-motion:reduce){#nIntro *,#nIntro *:after{animation-duration:.01s!important;animation-delay:0s!important;animation-iteration-count:1!important}#nIntro .ni-dust{display:none}}
'''

JS = r'''(function(){try{
var P=location.pathname,K="nIntro:"+P,ss=window.sessionStorage;
if(ss&&ss.getItem(K))return;
var first=!(ss&&ss.getItem("nIntro:any"));
var M=[[/\/portal/,"पंडित पोर्टल"],[/granthalaya\/vastu/,"वास्तु विचार"],[/aaj-ka-panchang/,"सङ्कल्प पञ्चाङ्ग"],[/\/kundli/,"कुण्डली"],[/\/muhurat/,"मुहूर्त एवं पंचांग"],[/granthalaya\/?(index\.html)?$/,"नियति ग्रंथालय"]];
var app="";for(var i=0;i<M.length;i++)if(M[i][0].test(P)){app=M[i][1];break}
var mapped=!!app;if(!app)app=(document.title||"नियति ग्रंथालय").split(/\s[·|—–-]\s|\s\|\s/)[0];
var D=first?3300:1600;
var st=document.createElement("style");st.textContent=__CSS__;document.documentElement.appendChild(st);
var d=document.createElement("div");d.id="nIntro";if(!first)d.className="q";d.setAttribute("role","img");d.setAttribute("aria-label","नियति · "+app);
var dust="";for(var j=0;j<10;j++)dust+='<i style="left:'+(8+j*9.3)+'%;animation-delay:'+(j*0.55%5).toFixed(2)+'s;animation-duration:'+(5+j%3)+'s"></i>';
d.innerHTML='<div class="ni-glow"></div><div class="ni-dust">'+dust+'</div><div class="ni-om">॥ श्री गणेशाय नमः ॥</div><div class="ni-lg"><img src="/images/niyati-brand.webp" alt=""></div><div class="ni-tx"><div class="ni-app"></div><div class="ni-sub">NIYATI · HINDU RELIGIOUS WORK SERVICE</div></div><div class="ni-skip">छूकर आगे बढ़ें</div>';
d.querySelector(".ni-app").textContent=app;
if(!mapped)document.addEventListener("DOMContentLoaded",function(){var a=(document.title||"").split(/\s[·|—–-]\s|\s\|\s/)[0];if(a){var e=d.querySelector(".ni-app");if(e)e.textContent=a}});
document.documentElement.appendChild(d);
try{ss.setItem(K,"1");ss.setItem("nIntro:any","1")}catch(e){}
var gone=false;function end(){if(gone)return;gone=true;d.classList.add("out");setTimeout(function(){d.remove();st.remove()},750)}
d.addEventListener("click",end);setTimeout(end,D);
}catch(e){var x=document.getElementById("nIntro");if(x)x.remove()}})();'''

snippet = ('<!--intro--><script>/* नियति इंट्रो: ऐप खुलते ही */' +
           JS.replace('__CSS__', json.dumps(re.sub(r'\n\s*', '', CSS))) + '</script><!--/intro-->')

pages = [S + '/portal.html', S + '/granthalaya/index.html', S + '/kundli/index.html', S + '/muhurat/index.html'] + glob.glob(S + '/granthalaya/*/index.html')
n = 0
for f in pages:
    t = open(f, encoding='utf-8').read()
    if 'location.replace(' in t[:1500]:
        continue  # redirect stubs
    t = re.sub(r'<!--intro-->.*?<!--/intro-->', '', t, flags=re.S)
    m = re.search(r'<head[^>]*>', t)
    k = t.find('<!--/au-->')
    i = k + len('<!--/au-->') if k != -1 else m.end()
    t = t[:i] + snippet + t[i:]
    open(f, 'w', encoding='utf-8').write(t); n += 1
print('intro ->', n, 'pages')
