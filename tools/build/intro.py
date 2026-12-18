# usage: python3 intro.py <ghp>  — नियति 3D इंट्रो: केवल पंडित पोर्टल (portal.html) में प्रवेश होते ही (पासवर्ड से खुलते ही),
# एक सत्र में एक बार। बाकी सभी पेजों से पुराना इंट्रो हटा दिया जाता है। Idempotent.
# रूप: केसरिया-गेरुआ आकाश में धीरे बहते तारे; बीच में नियति लोगो एक असली 3D सुनहरे सिक्के की तरह (मोटाई सहित)
# धीरे-धीरे घूमकर आता है और फिर हल्का-हल्का दाएँ-बाएँ झूलता है (लोगो सदा पढ़ने योग्य); केवल चार बीज — ॐ ऐं ह्रीं श्रीं — दूर से धीरे-धीरे उड़कर आते हैं और लोगो की 3D परिक्रमा करते हैं
# (पीछे जाने पर लोगो के पीछे छिपते हैं)। फिर "स्वागत है, पंडित जी 🙏", "नियति पंडित पोर्टल"। छूकर आगे बढ़ें।
import glob, json, re, sys
S = sys.argv[1]

CSS = r'''
#nIntro{position:fixed;inset:0;z-index:2147483000;overflow:hidden;cursor:pointer;-webkit-tap-highlight-color:transparent;
 background:radial-gradient(90% 70% at 50% 40%,#7a2c09 0%,#431304 48%,#140401 100%);color:#fbe7b5;text-align:center;
 font-family:"Mukta","Tiro Devanagari Hindi","Kohinoor Devanagari",serif;opacity:0;animation:niIn 1.2s ease forwards;transition:opacity 1.2s ease}
#nIntro.out{opacity:0!important;pointer-events:none}
#nIntro canvas{position:absolute;inset:0;width:100%;height:100%}
#nIntro .ni-sc{position:absolute;inset:0;perspective:1100px;perspective-origin:50% 38%}
#nIntro .ni-w{position:absolute;left:50%;top:38%;width:0;height:0;transform-style:preserve-3d;transform:rotateX(-8deg)}
#nIntro .ni-coin{position:absolute;left:calc(var(--D)/-2);top:calc(var(--D)/-2);width:var(--D);height:var(--D);transform-style:preserve-3d;
 opacity:0;transform:translateZ(-900px);transition:transform 3.2s cubic-bezier(.2,.8,.2,1),opacity 2.4s ease}
#nIntro.on .ni-coin{opacity:1;transform:translateZ(0)}
#nIntro .ni-rot{position:absolute;inset:0;transform-style:preserve-3d;transform:rotateY(-200deg);transition:transform 4s cubic-bezier(.2,.7,.2,1)}
#nIntro.on .ni-rot{transform:rotateY(-28deg)}
#nIntro.sw .ni-rot{animation:niSway 8s ease-in-out infinite alternate}
#nIntro .ni-e{position:absolute;inset:0;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffe7a6,#d9982e 55%,#8a5410);backface-visibility:visible}
#nIntro .ni-f{position:absolute;inset:0;border-radius:50%;overflow:hidden;background:#fff8ea;box-shadow:inset 0 0 0 4px #e6b34f,inset 0 0 0 7px #fff3cf,inset 0 0 18px rgba(150,80,0,.35);-webkit-backface-visibility:hidden;backface-visibility:hidden}
#nIntro .ni-f img{width:100%;height:100%;object-fit:contain;display:block}
#nIntro .ni-sh{position:absolute;left:50%;top:calc(38% + var(--D)*.62);width:calc(var(--D)*.9);height:calc(var(--D)*.14);transform:translateX(-50%);border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.45),rgba(0,0,0,0));opacity:0;transition:opacity 3s ease}
#nIntro.on .ni-sh{opacity:1}
#nIntro .ni-gl{position:absolute;left:50%;top:38%;width:calc(var(--D)*2.6);aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;background:radial-gradient(circle,rgba(255,196,100,.22),rgba(255,150,60,.07) 45%,rgba(255,150,60,0) 68%);opacity:0;transition:opacity 3s ease}
#nIntro.on .ni-gl{opacity:1}
#nIntro .ni-bj{position:absolute;left:0;top:0;font:400 var(--F)/1 "Tiro Devanagari Hindi","Kohinoor Devanagari",serif;white-space:nowrap;color:#ffe2a0;
 text-shadow:0 0 8px rgba(255,190,90,.55);pointer-events:none;will-change:transform,opacity;opacity:0}
#nIntro .ni-t{position:absolute;left:0;right:0;top:calc(38% + var(--D)*.5 + var(--R)*.34 + 34px);display:flex;flex-direction:column;align-items:center;gap:6px;padding:0 14px}
#nIntro .ni-wl{font:700 clamp(20px,5.8vw,27px)/1.3 "Amita","Tiro Devanagari Hindi",serif;color:#fff3dc;opacity:0;transform:translateY(12px);transition:opacity 1.8s ease,transform 1.8s ease}
#nIntro .ni-app{font:400 clamp(28px,8.4vw,42px)/1.25 "Yatra One","Tiro Devanagari Hindi",serif;color:#ffcf6e;text-shadow:0 2px 0 rgba(90,35,0,.6),0 0 18px rgba(255,170,60,.35);opacity:0;transform:translateY(12px);transition:opacity 1.8s .5s ease,transform 1.8s .5s ease}
#nIntro .ni-sub{font-size:clamp(14px,3.8vw,17px);letter-spacing:.12em;color:rgba(251,231,181,.85);opacity:0;transition:opacity 1.8s 1.1s ease}
#nIntro.tx .ni-wl,#nIntro.tx .ni-app{opacity:1;transform:none}#nIntro.tx .ni-sub{opacity:1}
#nIntro .ni-skip{position:absolute;left:0;right:0;bottom:max(18px,env(safe-area-inset-bottom));font-size:12.5px;letter-spacing:.06em;color:rgba(251,231,181,.45)}
@keyframes niIn{to{opacity:1}}
@keyframes niSway{from{transform:rotateY(-28deg)}to{transform:rotateY(28deg)}}
@media (max-height:520px) and (orientation:landscape){#nIntro .ni-w,#nIntro .ni-gl{left:32%;top:50%}#nIntro .ni-sh{left:32%;top:calc(50% + var(--D)*.62)}#nIntro .ni-sc{perspective-origin:32% 50%}#nIntro .ni-t{left:56%;right:3%;top:50%;transform:translateY(-50%)}}
@media (prefers-reduced-motion:reduce){#nIntro *{animation-duration:.01s!important;animation-iteration-count:1!important;transition-duration:.01s!important}}
'''

JS = r'''(function(){
var BIJ=["ॐ","ऐं","ह्रीं","श्रीं"];
function play(){try{
 var ss=window.sessionStorage;if(ss&&ss.getItem("nIntro:portal"))return;try{ss.setItem("nIntro:portal","1")}catch(e){}
 var st=document.createElement("style");st.textContent=__CSS__;document.documentElement.appendChild(st);
 var W=innerWidth,H=innerHeight,land=W>H&&H<=520,D=Math.round(Math.min(land?H*.42:W*.44,180)),T=Math.round(D*.09),R=Math.round(Math.min(land?H*.62:W*.4,200));
 var d=document.createElement("div");d.id="nIntro";d.setAttribute("role","img");d.setAttribute("aria-label","ॐ ऐं ह्रीं श्रीं · स्वागत है, पंडित जी · नियति पंडित पोर्टल");
 d.style.setProperty("--D",D+"px");d.style.setProperty("--R",R+"px");d.style.setProperty("--F",Math.round(Math.max(28,D*.22))+"px");
 // 3D सिक्का: किनारे की परतें + आगे-पीछे लोगो
 var L="",n=Math.max(8,Math.round(T/1.2));for(var i=0;i<n;i++)L+='<div class="ni-e" style="transform:translateZ('+(-T/2+i*T/(n-1)).toFixed(2)+'px)"></div>';
 var face='<div class="ni-f" style="transform:translateZ('+(T/2+.6)+'px)"><img src="/images/niyati-brand.webp" alt=""></div><div class="ni-f" style="transform:rotateY(180deg) translateZ('+(T/2+.6)+'px)"><img src="/images/niyati-brand.webp" alt=""></div>';
 d.innerHTML='<canvas></canvas><div class="ni-gl"></div><div class="ni-sh"></div><div class="ni-sc"><div class="ni-w"><div class="ni-coin"><div class="ni-rot">'+L+face+'</div></div>'+
  BIJ.map(function(x){return '<span class="ni-bj">'+x+'</span>'}).join("")+'</div></div>'+
  '<div class="ni-t"><div class="ni-wl">स्वागत है, पंडित जी 🙏</div><div class="ni-app">नियति पंडित पोर्टल</div><div class="ni-sub">॥ श्रीगुरुभ्यो नमः ॥</div></div><div class="ni-skip">छूकर आगे बढ़ें</div>';
 document.documentElement.appendChild(d);
 var gone=false,T0=[],t0=performance.now(),raf;
 function at(ms,f){T0.push(setTimeout(f,ms))}
 // धीरे बहते तारे
 var cv=d.querySelector("canvas"),cx=cv.getContext("2d"),dpr=Math.min(2,window.devicePixelRatio||1);
 cv.width=W*dpr;cv.height=H*dpr;cx.setTransform(dpr,0,0,dpr,0,0);
 var N=150,P=[];for(var i=0;i<N;i++)P.push({x:(Math.random()-.5)*2,y:(Math.random()-.5)*2,z:Math.random(),g:Math.random()<.4,tw:Math.random()*6.28});
 // बीज: दूर से धीरे-धीरे उड़कर लोगो की 3D परिक्रमा (पीछे जाने पर लोगो के पीछे)
 var B=[].slice.call(d.querySelectorAll(".ni-bj"));
 var S0=B.map(function(_,i){var a=(i/4)*6.28+.6;return{x:Math.cos(a)*W*.9,y:Math.sin(a)*H*.5-H*.15,z:-1600}});
 function ez(t){t=t<0?0:t>1?1:t;return t*t*(3-2*t)}
 function frame(now){
  var t=(now-t0)/1000;cx.clearRect(0,0,W,H);
  for(var i=0;i<N;i++){var p=P[i];p.z-=.0009;if(p.z<=.05){p.z=1;p.x=(Math.random()-.5)*2;p.y=(Math.random()-.5)*2}
   var k=.5/p.z,X=W/2+p.x*W*k,Y=H*.38+p.y*H*k;if(X<0||X>W||Y<0||Y>H)continue;
   var a=Math.min(1,(1-p.z)*1.2)*(.6+.4*Math.sin(t*1.5+p.tw));cx.fillStyle=p.g?"rgba(255,214,140,"+a+")":"rgba(255,244,228,"+a+")";
   cx.beginPath();cx.arc(X,Y,Math.max(.5,(1-p.z)*1.6),0,6.283);cx.fill()}
  for(var j=0;j<B.length;j++){var e=B[j],s=S0[j],ang=t*(6.283/18)+j*1.5708,
   ox=Math.sin(ang)*R,oy=Math.cos(ang)*R*.16+Math.sin(t*.8+j)*8-4,oz=Math.cos(ang)*R,f=ez((t-1.4-j*1.1)/3.6);
   var x=s.x+(ox-s.x)*f,y=s.y+(oy-s.y)*f,z=s.z+(oz-s.z)*f;
   e.style.opacity=(Math.min(1,f*1.4)*(.55+.45*(oz+R)/(2*R))).toFixed(3);
   e.style.transform="translate3d("+x.toFixed(1)+"px,"+y.toFixed(1)+"px,"+z.toFixed(1)+"px) translate(-50%,-50%)"}
  if(!gone)raf=requestAnimationFrame(frame)}
 raf=requestAnimationFrame(frame);
 at(300,function(){d.classList.add("on")});
 at(4400,function(){d.classList.add("sw")});
 at(6200,function(){d.classList.add("tx")});
 function end(){if(gone)return;gone=true;T0.forEach(clearTimeout);d.classList.add("out");setTimeout(function(){cancelAnimationFrame(raf);d.remove();st.remove()},1250)}
 d.addEventListener("click",end);at(12500,end);
}catch(e){var x=document.getElementById("nIntro");if(x)x.remove()}}
window.nIntroPlay=play;
// पोर्टल पासवर्ड से खुलते ही (या सहेजे पासवर्ड से अपने-आप खुलते ही) इंट्रो
if(typeof window.show==="function"){var _s=window.show;window.show=function(){var r=_s.apply(this,arguments);play();return r}}
})();'''

snippet = ('<!--intro--><script>/* नियति 3D इंट्रो: केवल पंडित पोर्टल में प्रवेश पर */' +
           JS.replace('__CSS__', json.dumps(re.sub(r'\n\s*', '', CSS))) + '</script><!--/intro-->')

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
