# usage: python3 intro.py <ghp>  — नियति 3D इंट्रो: केवल पंडित पोर्टल (portal.html) में प्रवेश होते ही (पासवर्ड से खुलते ही),
# एक सत्र में एक बार। बाकी सभी पेजों से पुराना इंट्रो हटा दिया जाता है। Idempotent.
# रूप: गहरा केसरिया-गेरुआ आकाश, सामने की ओर उड़ते तारे (3D), सुनहरा श्रीयन्त्र पहले समतल बनता है, फिर झुककर
# परत-दर-परत ऊपर उठकर 3D श्रीमेरु बनता है और घूमता है; केवल चार बीज — ॐ ऐं ह्रीं श्रीं — दूर से उड़कर मेरु की
# परिक्रमा करते हैं, फिर एक पंक्ति में आ जाते हैं; फिर नियति लोगो, "स्वागत है, पंडित जी 🙏" और "नियति पंडित पोर्टल"।
import glob, json, math, re, sys
S = sys.argv[1]

# ---------- श्रीमेरु की परतें (हर परत अलग SVG; 3D में अलग ऊँचाई पर) ----------
R = 100
def petals(n, r0, r1, rot=-math.pi / 2):
    d = ''
    for i in range(n):
        t = 2 * math.pi * i / n + rot
        t1, t2 = t - math.pi / n, t + math.pi / n
        c = (r0 + r1) / 2 * 1.06
        d += (f'M{r0*math.cos(t1):.1f},{r0*math.sin(t1):.1f} '
              f'Q{c*math.cos(t-math.pi/n*.55):.1f},{c*math.sin(t-math.pi/n*.55):.1f} {r1*math.cos(t):.1f},{r1*math.sin(t):.1f} '
              f'Q{c*math.cos(t+math.pi/n*.55):.1f},{c*math.sin(t+math.pi/n*.55):.1f} {r0*math.cos(t2):.1f},{r0*math.sin(t2):.1f} ')
    return d
def tri(b, ap, r=R * .84):
    hw = r * math.sqrt(max(0, 1 - b * b))
    return f'M{-hw:.1f},{b*r:.1f} L{hw:.1f},{b*r:.1f} L0,{ap*r:.1f} Z'
a, g, w = 150, 22, 16
BP = f'M{-a},{-a} H{-w} V{-a-g} H{w} V{-a} H{a} V{-w} H{a+g} V{w} H{a} V{a} H{w} V{a+g} H{-w} V{a} H{-a} V{w} H{-a-g} V{-w} H{-a} Z'
UP = [(.78, -.94), (.56, -.66), (.36, -.40), (.16, -.14)]
DN = [(-.80, .96), (-.60, .70), (-.42, .50), (-.24, .30), (-.06, .14)]
LAYERS = [  # (z, svg-भीतरी)
    (0,  f'<path class="f0" d="{BP}"/><path class="s1" d="{BP}"/>'),
    (10, ''.join(f'<circle class="s2" r="{r}"/>' for r in (136, 130, 124))),
    (22, f'<circle class="f1" r="122"/><path class="p" d="{petals(16, 104, 122)}"/><circle class="s2" r="104"/>'),
    (36, f'<path class="p" d="{petals(8, R*.86, 104)}"/><circle class="s2" r="{R*.86:.1f}"/>'),
    (52, ''.join(f'<path class="t" d="{tri(b, ap)}"/>' for b, ap in (UP[0], DN[0]))),
    (68, ''.join(f'<path class="t" d="{tri(b, ap)}"/>' for b, ap in (UP[1], DN[1]))),
    (84, ''.join(f'<path class="t" d="{tri(b, ap)}"/>' for b, ap in (UP[2], DN[2], DN[3]))),
    (100, ''.join(f'<path class="t" d="{tri(b, ap)}"/>' for b, ap in (UP[3], DN[4]))),
    (116, '<circle class="bd" r="5"/>'),
]
def meru():
    return ''.join(f'<svg class="ni-l" data-z="{z}" style="--i:{i}" viewBox="-180 -180 360 360" aria-hidden="true">{body}</svg>'
                   for i, (z, body) in enumerate(LAYERS))

CSS = r'''
#nIntro{position:fixed;inset:0;z-index:2147483000;overflow:hidden;cursor:pointer;-webkit-tap-highlight-color:transparent;
 background:radial-gradient(90% 70% at 50% 42%,#8a3209 0%,#4a1404 45%,#140401 100%);color:#fbe7b5;text-align:center;
 font-family:"Mukta","Tiro Devanagari Hindi","Kohinoor Devanagari",serif;transition:opacity .9s ease,transform .9s ease}
#nIntro.out{opacity:0;transform:scale(1.08);pointer-events:none}
#nIntro canvas{position:absolute;inset:0;width:100%;height:100%}
#nIntro .ni-sc{position:absolute;inset:0;z-index:2;perspective:900px;perspective-origin:50% 42%}
#nIntro .ni-cam{position:absolute;left:50%;top:42%;width:min(300px,74vw);aspect-ratio:1;transform-style:preserve-3d;
 transform:translate(-50%,-50%) rotateX(0deg) rotateZ(0deg);transition:transform 2s cubic-bezier(.5,0,.2,1),opacity 1.2s ease}
#nIntro .ni-cam.up{transform:translate(-50%,-50%) rotateX(58deg) rotateZ(-40deg)}
#nIntro .ni-cam.dim{opacity:.32;transform:translate(-50%,-50%) rotateX(30deg) rotateZ(-140deg)}
#nIntro .ni-spin{position:absolute;inset:0;transform-style:preserve-3d;animation:niSpin 16s linear infinite}
#nIntro .ni-l{position:absolute;inset:0;width:100%;height:100%;overflow:visible;transform:translateZ(0);transition:transform 1.8s cubic-bezier(.3,1.3,.4,1);transition-delay:calc(var(--i)*.09s)}
#nIntro .ni-l path,#nIntro .ni-l circle{stroke:#f3c25a;stroke-linejoin:round;stroke-dasharray:1300;stroke-dashoffset:1300;animation:niDraw 1.9s cubic-bezier(.4,.1,.2,1) forwards;animation-delay:calc(.1s + var(--i)*.1s)}
#nIntro .ni-l .f0{fill:rgba(110,32,8,.85);stroke:none;stroke-dasharray:none;opacity:0;animation:niFade 1s .9s forwards}
#nIntro .ni-l .f1{fill:rgba(255,190,80,.10);stroke:none;stroke-dasharray:none;opacity:0;animation:niFade 1s 1s forwards}
#nIntro .ni-l .s1{fill:none;stroke-width:3}
#nIntro .ni-l .s2{fill:none;stroke-width:1.4}
#nIntro .ni-l .p{fill:rgba(255,170,60,.16);stroke-width:1.5;stroke:#ffcf73}
#nIntro .ni-l .t{fill:rgba(255,120,40,.14);stroke-width:2;stroke:#ffd98a}
#nIntro .ni-l .bd{fill:#fff1c2;stroke:none;stroke-dasharray:none;opacity:0;animation:niFade .8s 1.4s forwards}
#nIntro .ni-glow{position:absolute;left:50%;top:42%;width:min(420px,110vw);aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;
 background:radial-gradient(circle,rgba(255,196,90,.34),rgba(255,140,40,.12) 38%,rgba(255,140,40,0) 66%);opacity:0;animation:niFade 1.5s .3s forwards,niBreath 4s 2s ease-in-out infinite}
#nIntro .ni-bj{position:absolute;left:50%;top:42%;font:700 46px/1 "Tiro Devanagari Hindi","Kohinoor Devanagari",serif;white-space:nowrap;color:#ffe08f;
 text-shadow:0 0 10px rgba(255,200,90,.95),0 0 28px rgba(255,140,40,.7),0 2px 0 #8a4b00;pointer-events:none;will-change:transform,opacity;opacity:0}
#nIntro .ni-lg{z-index:4;position:absolute;left:50%;top:42%;width:min(132px,34vw);aspect-ratio:1;border-radius:50%;overflow:hidden;opacity:0;
 transform:translate(-50%,-50%) perspective(600px) translateZ(-500px) rotateY(-180deg);transition:transform 1.4s cubic-bezier(.2,1.1,.3,1),opacity .9s ease;
 box-shadow:0 0 50px 8px rgba(255,200,110,.5),0 18px 40px rgba(0,0,0,.55);background:#fff8ea}
#nIntro.lg .ni-lg{opacity:1;transform:translate(-50%,-50%) perspective(600px) translateZ(0) rotateY(0)}
#nIntro .ni-lg img{width:100%;height:100%;object-fit:contain;display:block}
#nIntro .ni-t{z-index:4;position:absolute;left:0;right:0;top:calc(42% + min(150px,37vw) + 18px);display:flex;flex-direction:column;align-items:center;gap:4px;padding:0 14px}
#nIntro .ni-w{font:700 clamp(22px,6.4vw,30px)/1.3 "Amita","Tiro Devanagari Hindi",serif;color:#fff;text-shadow:0 0 18px rgba(255,200,100,.55);opacity:0;transform:translateY(14px) scale(.96);transition:opacity .9s ease,transform .9s ease}
#nIntro .ni-app{font:400 clamp(30px,9vw,44px)/1.25 "Yatra One","Tiro Devanagari Hindi",serif;
 background:linear-gradient(180deg,#fff3c4,#ffc54d 55%,#ff8a1f);-webkit-background-clip:text;background-clip:text;color:transparent;
 filter:drop-shadow(0 3px 0 rgba(90,40,0,.55)) drop-shadow(0 0 16px rgba(255,170,60,.45));opacity:0;transform:translateY(16px) rotateX(70deg);transition:opacity 1s .25s ease,transform 1.1s .25s cubic-bezier(.2,1.2,.3,1)}
#nIntro .ni-sub{font-size:clamp(14px,3.8vw,17px);letter-spacing:.12em;color:rgba(251,231,181,.9);opacity:0;transition:opacity 1s .7s ease}
#nIntro.tx .ni-w,#nIntro.tx .ni-app{opacity:1;transform:none}#nIntro.tx .ni-sub{opacity:1}
#nIntro .ni-skip{position:absolute;left:0;right:0;bottom:max(18px,env(safe-area-inset-bottom));font-size:12.5px;letter-spacing:.06em;color:rgba(251,231,181,.45)}
@keyframes niDraw{to{stroke-dashoffset:0}}
@keyframes niFade{to{opacity:1}}
@keyframes niSpin{to{transform:rotateZ(360deg)}}
@keyframes niBreath{0%,100%{transform:translate(-50%,-50%) scale(1)}50%{transform:translate(-50%,-50%) scale(1.08)}}
@media (max-height:520px) and (orientation:landscape){#nIntro .ni-cam,#nIntro .ni-glow,#nIntro .ni-lg,#nIntro .ni-bj{left:30%;top:50%}#nIntro .ni-sc{perspective-origin:30% 50%}#nIntro .ni-cam{width:min(62vh,260px)}#nIntro .ni-t{left:52%;right:3%;top:50%;transform:translateY(-50%)}}
@media (prefers-reduced-motion:reduce){#nIntro *{animation-duration:.01s!important;animation-delay:0s!important;animation-iteration-count:1!important;transition-duration:.01s!important}}
'''

JS = r'''(function(){
var BIJ=["ॐ","ऐं","ह्रीं","श्रीं"];
function play(){try{
 var ss=window.sessionStorage;if(ss&&ss.getItem("nIntro:portal"))return;try{ss.setItem("nIntro:portal","1")}catch(e){}
 var st=document.createElement("style");st.textContent=__CSS__;document.documentElement.appendChild(st);
 var d=document.createElement("div");d.id="nIntro";d.setAttribute("role","img");d.setAttribute("aria-label","ॐ ऐं ह्रीं श्रीं · स्वागत है, पंडित जी · नियति पंडित पोर्टल");
 d.innerHTML='<canvas></canvas><div class="ni-glow"></div><div class="ni-sc"><div class="ni-cam"><div class="ni-spin">'+__Y__+'</div></div></div>'+
  BIJ.map(function(x){return '<span class="ni-bj">'+x+'</span>'}).join("")+
  '<div class="ni-lg"><img src="/images/niyati-brand.webp" alt=""></div>'+
  '<div class="ni-t"><div class="ni-w">स्वागत है, पंडित जी 🙏</div><div class="ni-app">नियति पंडित पोर्टल</div><div class="ni-sub">॥ श्रीगुरुभ्यो नमः ॥</div></div><div class="ni-skip">छूकर आगे बढ़ें</div>';
 document.documentElement.appendChild(d);
 var gone=false,T=[],t0=performance.now(),raf;
 function at(ms,f){T.push(setTimeout(f,ms))}
 var red=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;
 // ---- 3D तारे: सामने की ओर उड़ते ----
 var cv=d.querySelector("canvas"),cx=cv.getContext("2d"),dpr=Math.min(2,window.devicePixelRatio||1),W,H;
 function rs(){W=innerWidth;H=innerHeight;cv.width=W*dpr;cv.height=H*dpr;cx.setTransform(dpr,0,0,dpr,0,0)}rs();
 var N=260,P=[];for(var i=0;i<N;i++)P.push({x:(Math.random()-.5)*2,y:(Math.random()-.5)*2,z:Math.random(),g:Math.random()<.35});
 // ---- बीज: दूर से उड़कर परिक्रमा, फिर पंक्ति में ----
 var B=[].slice.call(d.querySelectorAll(".ni-bj")),cam=d.querySelector(".ni-cam");
 var L=[].slice.call(d.querySelectorAll(".ni-l"));
 var st0=B.map(function(_,i){var a=Math.random()*6.28;return{x:Math.cos(a)*900,y:Math.sin(a)*700-200,z:-2600-i*300}});
 function ez(t){return t<0?0:t>1?1:t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2}
 function lerp(a,b,t){return a+(b-a)*t}
 function frame(now){
  var t=(now-t0)/1000;
  // तारे
  var sp=t<1.6?.022:t<3?.010:.004;cx.clearRect(0,0,W,H);
  for(var i=0;i<N;i++){var p=P[i];var oz=p.z;p.z-=sp;if(p.z<=.02){p.z=1;p.x=(Math.random()-.5)*2;p.y=(Math.random()-.5)*2;oz=p.z}
   var k=.42/p.z,X=W/2+p.x*W*k,Y=H*.42+p.y*H*k,k2=.42/oz,X2=W/2+p.x*W*k2,Y2=H*.42+p.y*H*k2,a=Math.min(1,(1-p.z)*1.4);
   cx.strokeStyle=p.g?"rgba(255,206,110,"+a+")":"rgba(255,240,220,"+a+")";cx.lineWidth=Math.max(.6,(1-p.z)*2.4);
   cx.beginPath();cx.moveTo(X2,Y2);cx.lineTo(X+(X-X2)*(sp>.01?3:0)+.1,Y+(Y-Y2)*(sp>.01?3:0)+.1);cx.stroke()}
  // बीज
  var r=Math.min(W*.42,190),rowY=-Math.min(W*.37,150)-46,gap=Math.min(W*.2,82);
  for(var j=0;j<B.length;j++){var e=B[j],s=st0[j],ang=t*1.25+j*Math.PI/2;
   var ox=Math.sin(ang)*r,oy=Math.cos(ang)*r*.22-10,oz=Math.cos(ang)*r;
   var fi=ez((t-.3-j*.18)/1.5),x,y,z,o;
   if(t<4.4){x=lerp(s.x,ox,fi);y=lerp(s.y,oy,fi);z=lerp(s.z,oz,fi);o=Math.min(1,fi*1.6)*(.55+.45*(oz+r)/(2*r))}
   else{var q=ez((t-4.4)/1.0),ang2=4.4*1.25+j*Math.PI/2;
    var px=Math.sin(ang2)*r,py=Math.cos(ang2)*r*.22-10,pz=Math.cos(ang2)*r;
    x=lerp(px,(j-1.5)*gap,q);y=lerp(py,rowY,q);z=lerp(pz,0,q);o=lerp(.55+.45*(pz+r)/(2*r),1,q)}
   var sc=900/(900-z);e.style.opacity=o.toFixed(3);e.style.zIndex=z>0?3:1;
   e.style.transform="translate(-50%,-50%) translate("+(x*sc).toFixed(1)+"px,"+(y*sc).toFixed(1)+"px) scale("+sc.toFixed(3)+")"}
  if(!gone)raf=requestAnimationFrame(frame)}
 raf=requestAnimationFrame(frame);
 // ---- समय-रेखा ----
 at(red?0:1500,function(){cam.classList.add("up");L.forEach(function(l){l.style.transform="translateZ("+(+l.getAttribute("data-z"))*.8*(Math.min(innerWidth*.74,300)/300)+"px)"})});
 at(5000,function(){cam.classList.add("dim");d.classList.add("lg")});
 at(5600,function(){d.classList.add("tx")});
 function end(){if(gone)return;gone=true;T.forEach(clearTimeout);cancelAnimationFrame(raf);d.classList.add("out");setTimeout(function(){d.remove();st.remove()},950)}
 d.addEventListener("click",end);at(9000,end);
}catch(e){var x=document.getElementById("nIntro");if(x)x.remove()}}
window.nIntroPlay=play;
// पोर्टल पासवर्ड से खुलते ही (या सहेजे पासवर्ड से अपने-आप खुलते ही) इंट्रो
if(typeof window.show==="function"){var _s=window.show;window.show=function(){var r=_s.apply(this,arguments);play();return r}}
})();'''

snippet = ('<!--intro--><script>/* नियति 3D इंट्रो: केवल पंडित पोर्टल में प्रवेश पर */' +
           JS.replace('__CSS__', json.dumps(re.sub(r'\n\s*', '', CSS))).replace('__Y__', json.dumps(meru())) + '</script><!--/intro-->')

pages = [S + '/portal.html', S + '/granthalaya/index.html', S + '/kundli/index.html', S + '/muhurat/index.html', S + '/namkaran/index.html'] + glob.glob(S + '/granthalaya/*/index.html')
n = 0
for f in pages:
    try: t = open(f, encoding='utf-8').read()
    except FileNotFoundError: continue
    t2 = re.sub(r'<!--intro-->.*?<!--/intro-->', '', t, flags=re.S)
    if f.endswith('/portal.html'):
        # मुख्य पोर्टल स्क्रिप्ट (show/tryOpen) के ठीक बाद, ताकि show() को लपेट सकें
        m = re.search(r"if \(saved\) tryOpen\(saved, true\)[^\n]*\n</script>", t2)
        assert m, 'portal main script'
        t2 = t2[:m.end()] + '\n' + snippet + t2[m.end():]
        n += 1
    if t2 != t: open(f, 'w', encoding='utf-8').write(t2)
print('intro -> portal only', n)
