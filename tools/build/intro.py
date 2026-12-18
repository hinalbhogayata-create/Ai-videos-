# usage: python3 intro.py <ghp>  — नियति इंट्रो: केवल पंडित पोर्टल (portal.html) में प्रवेश होते ही (पासवर्ड से खुलते ही)।
# बाकी सभी पेजों से पुराना इंट्रो हटा दिया जाता है। Idempotent.
# रूप: गहरा रात्रि-मरून आकाश, सुनहरी रेखाओं से अपने-आप बनता श्रीयन्त्र, चारों ओर से उड़कर बिन्दु में समाते
# बीज-मन्त्र (ॐ ऐं ह्रीं श्रीं क्लीं सौः …), फिर बिन्दु से नियति लोगो और नाम।
import glob, json, math, re, sys
S = sys.argv[1]

# ---------- श्रीयन्त्र (शैलीगत) SVG ----------
def yantra():
    R = 100
    p = []
    # भूपुर (चार द्वार सहित)
    a, g, w = 150, 22, 16
    bp = (f'M{-a},{-a} H{-w} V{-a-g} H{w} V{-a} H{a} V{-w} H{a+g} V{w} H{a} V{a} H{w} V{a+g} H{-w} V{a} H{-a} V{w} H{-a-g} V{-w} H{-a} Z')
    p.append(f'<path class="y1" d="{bp}"/>')
    # वृत्त
    for r in (136, 130, 124):
        p.append(f'<circle class="y2" r="{r}"/>')
    # षोडशदल व अष्टदल कमल
    def petals(n, r0, r1, rot=0):
        d = ''
        for i in range(n):
            t = 2 * math.pi * i / n + rot
            t1, t2 = t - math.pi / n, t + math.pi / n
            x0, y0 = r0 * math.cos(t1), r0 * math.sin(t1)
            x2, y2 = r0 * math.cos(t2), r0 * math.sin(t2)
            xt, yt = r1 * math.cos(t), r1 * math.sin(t)
            c = (r0 + r1) / 2 * 1.06
            cx1, cy1 = c * math.cos(t - math.pi / n * .55), c * math.sin(t - math.pi / n * .55)
            cx2, cy2 = c * math.cos(t + math.pi / n * .55), c * math.sin(t + math.pi / n * .55)
            d += f'M{x0:.1f},{y0:.1f} Q{cx1:.1f},{cy1:.1f} {xt:.1f},{yt:.1f} Q{cx2:.1f},{cy2:.1f} {x2:.1f},{y2:.1f} '
        return d
    p.append(f'<path class="y3" d="{petals(16, 104, 122, -math.pi / 2)}"/>')
    p.append(f'<circle class="y2" r="104"/>')
    p.append(f'<path class="y3" d="{petals(8, R * .86, 104, -math.pi / 2)}"/>')
    p.append(f'<circle class="y2" r="{R * .86:.1f}"/>')
    # नौ त्रिकोण (४ ऊर्ध्वमुख शिव, ५ अधोमुख शक्ति) — शैलीगत
    r = R * .84
    def tri(base, apex):
        hw = r * math.sqrt(max(0, 1 - base * base))
        return f'M{-hw:.1f},{base * r:.1f} L{hw:.1f},{base * r:.1f} L0,{apex * r:.1f} Z'
    up = [(.78, -.94), (.56, -.66), (.36, -.40), (.16, -.14)]
    dn = [(-.80, .96), (-.60, .70), (-.42, .50), (-.24, .30), (-.06, .14)]
    for b, ap in up + dn:
        p.append(f'<path class="y4" d="{tri(b, ap)}"/>')
    p.append('<circle class="yb" r="4"/>')
    return '<svg class="ni-y" viewBox="-180 -180 360 360" aria-hidden="true"><g class="ni-yr">' + ''.join(p) + '</g></svg>'

CSS = r'''
#nIntro{position:fixed;inset:0;z-index:2147483000;overflow:hidden;cursor:pointer;-webkit-tap-highlight-color:transparent;
 background:radial-gradient(85% 65% at 50% 46%,#4a0a12 0%,#22040a 52%,#0b0103 100%);color:#f6e3b8;text-align:center;
 font-family:"Tiro Devanagari Hindi","Noto Serif Devanagari","Kohinoor Devanagari",serif;transition:opacity .8s ease,transform .8s ease}
#nIntro.out{opacity:0;transform:scale(1.06);pointer-events:none}
#nIntro .ni-st{position:absolute;inset:0;background-image:radial-gradient(1.4px 1.4px at 12% 18%,#ffe9b0 50%,transparent 51%),radial-gradient(1.2px 1.2px at 78% 12%,#ffe9b0 50%,transparent 51%),radial-gradient(1px 1px at 33% 72%,#ffe9b0 50%,transparent 51%),radial-gradient(1.3px 1.3px at 88% 64%,#ffe9b0 50%,transparent 51%),radial-gradient(1px 1px at 58% 88%,#ffe9b0 50%,transparent 51%),radial-gradient(1.2px 1.2px at 6% 58%,#ffe9b0 50%,transparent 51%),radial-gradient(1px 1px at 46% 8%,#ffe9b0 50%,transparent 51%),radial-gradient(1.1px 1.1px at 94% 36%,#ffe9b0 50%,transparent 51%);opacity:.55;animation:niTw 3s ease-in-out infinite alternate}
#nIntro .ni-c{position:absolute;left:50%;top:44%;width:min(330px,82vw);aspect-ratio:1;transform:translate(-50%,-50%)}
#nIntro .ni-halo{position:absolute;inset:-22%;border-radius:50%;background:radial-gradient(circle,rgba(255,190,90,.30) 0%,rgba(255,140,50,.10) 40%,rgba(255,140,50,0) 68%);opacity:0;animation:niFade 1.6s .2s ease forwards,niBreath 4s 1.8s ease-in-out infinite}
#nIntro .ni-y{position:absolute;inset:0;width:100%;height:100%;overflow:visible;filter:drop-shadow(0 0 6px rgba(255,200,110,.55))}
#nIntro .ni-yr{animation:niRot 40s linear infinite;transform-origin:0 0}
#nIntro .ni-y path,#nIntro .ni-y circle{fill:none;stroke:#e9b955;stroke-linejoin:round;stroke-dasharray:1200;stroke-dashoffset:1200;animation:niDraw 2.6s cubic-bezier(.4,.1,.2,1) forwards}
#nIntro .ni-y .y1{stroke-width:2.2;animation-delay:.2s}#nIntro .ni-y .y2{stroke-width:1.2;animation-delay:.5s}
#nIntro .ni-y .y3{stroke-width:1.3;stroke:#f2c76a;animation-delay:.8s}#nIntro .ni-y .y4{stroke-width:1.5;stroke:#ffd98a;animation-delay:1.2s}
#nIntro .ni-y .yb{fill:#fff2c4;stroke:none;stroke-dasharray:none;opacity:0;animation:niBindu 1s 2.3s ease forwards}
#nIntro.lg .ni-y{opacity:.28;transition:opacity 1s ease}
#nIntro .ni-lg{position:absolute;left:50%;top:50%;width:44%;aspect-ratio:1;border-radius:50%;overflow:hidden;transform:translate(-50%,-50%) scale(.2);opacity:0;box-shadow:0 0 0 0 rgba(255,210,120,.0),0 16px 44px rgba(0,0,0,.5);transition:transform 1.2s cubic-bezier(.2,1.2,.3,1),opacity .8s ease,box-shadow 1.4s ease}
#nIntro.lg .ni-lg{opacity:1;transform:translate(-50%,-50%) scale(1);box-shadow:0 0 46px 6px rgba(255,200,110,.45),0 16px 44px rgba(0,0,0,.5)}
#nIntro .ni-lg img{width:100%;height:100%;object-fit:contain;display:block}
#nIntro .ni-bj{position:absolute;left:0;top:0;font-weight:400;line-height:1;white-space:nowrap;color:#ffd98a;text-shadow:0 0 8px rgba(255,190,80,.9),0 0 22px rgba(255,150,50,.55);pointer-events:none;will-change:transform,opacity}
#nIntro .ni-t{position:absolute;left:0;right:0;top:calc(44% + min(165px,41vw) + 14px);display:flex;flex-direction:column;align-items:center;gap:6px;padding:0 16px}
#nIntro .ni-mn{font-size:clamp(20px,5.6vw,28px);letter-spacing:.12em;color:#ffe3a0;text-shadow:0 0 16px rgba(255,190,80,.6)}
#nIntro .ni-mn span{opacity:0;display:inline-block;transform:translateY(8px);transition:opacity .6s ease,transform .6s ease}
#nIntro .ni-mn span.on{opacity:1;transform:none}
#nIntro .ni-app{font:400 clamp(28px,8vw,42px)/1.2 "Yatra One","Tiro Devanagari Hindi",serif;color:#ffd77a;text-shadow:0 0 24px rgba(255,190,80,.4);opacity:0;transform:translateY(10px);transition:opacity 1s ease,transform 1s ease}
#nIntro .ni-sub{font-size:clamp(13px,3.6vw,16px);letter-spacing:.1em;color:rgba(246,227,184,.85);opacity:0;transition:opacity 1s .4s ease}
#nIntro.tx .ni-app{opacity:1;transform:none}#nIntro.tx .ni-sub{opacity:1}
#nIntro .ni-skip{position:absolute;left:0;right:0;bottom:max(18px,env(safe-area-inset-bottom));font-size:12.5px;letter-spacing:.06em;color:rgba(246,227,184,.45)}
@keyframes niDraw{to{stroke-dashoffset:0}}
@keyframes niBindu{0%{opacity:0}50%{opacity:1;filter:drop-shadow(0 0 10px #fff0b0)}100%{opacity:1}}
@keyframes niFade{to{opacity:1}}
@keyframes niBreath{0%,100%{transform:scale(1)}50%{transform:scale(1.07)}}
@keyframes niRot{to{transform:rotate(360deg)}}
@keyframes niTw{to{opacity:.25}}
@media (max-height:520px) and (orientation:landscape){#nIntro .ni-c{left:30%;top:50%;width:min(78vh,300px)}#nIntro .ni-t{left:52%;right:4%;top:50%;transform:translateY(-50%)}}
@media (prefers-reduced-motion:reduce){#nIntro *{animation-duration:.01s!important;animation-delay:0s!important;animation-iteration-count:1!important;transition-duration:.01s!important}#nIntro .ni-bj{display:none}}
'''

JS = r'''(function(){
var BIJ=["ॐ","ऐं","ह्रीं","श्रीं","क्लीं","सौः","ॐ","श्रीं","ह्रीं","ऐं","हंसः","सोऽहम्","ह्सौः","स्हौः","क्लीं","ॐ"];
function play(){try{
 var ss=window.sessionStorage;if(ss&&ss.getItem("nIntro:portal"))return;try{ss.setItem("nIntro:portal","1")}catch(e){}
 var st=document.createElement("style");st.textContent=__CSS__;document.documentElement.appendChild(st);
 var d=document.createElement("div");d.id="nIntro";d.setAttribute("role","img");d.setAttribute("aria-label","नियति पंडित पोर्टल");
 d.innerHTML='<div class="ni-st"></div><div class="ni-c"><div class="ni-halo"></div>'+__Y__+'<div class="ni-lg"><img src="/images/niyati-brand.webp" alt=""></div></div>'+
  '<div class="ni-t"><div class="ni-mn">'+"ॐ ऐं ह्रीं श्रीं".split(" ").map(function(x){return "<span>"+x+"</span>"}).join(" ")+'</div><div class="ni-app">नियति पंडित पोर्टल</div><div class="ni-sub">॥ श्रीगुरुभ्यो नमः ॥</div></div><div class="ni-skip">छूकर आगे बढ़ें</div>';
 document.documentElement.appendChild(d);
 var W=innerWidth,H=innerHeight,cx=W/2,cy=H*.44,gone=false,T=[];
 function at(ms,f){T.push(setTimeout(f,ms))}
 // उड़ते बीज-मन्त्र: किनारों से घूमते हुए बिन्दु में समाते हैं
 var anim=!!(d.animate)&&!(window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches);
 function fly(i,inward){
  var e=document.createElement("span");e.className="ni-bj";e.textContent=BIJ[i%BIJ.length];
  var fs=inward?18+Math.random()*22:14+Math.random()*16;e.style.fontSize=fs+"px";d.appendChild(e);
  var ang=Math.random()*Math.PI*2,R=Math.max(W,H)*.62,sx=cx+Math.cos(ang)*R,sy=cy+Math.sin(ang)*R;
  var mx=cx+Math.cos(ang+1.1)*R*.42,my=cy+Math.sin(ang+1.1)*R*.42,ex=inward?cx:cx+Math.cos(ang+2.4)*R*1.1,ey=inward?cy:cy+Math.sin(ang+2.4)*R*1.1-H*.2;
  var dur=inward?2600+Math.random()*1400:5200+Math.random()*2400,rot=(Math.random()-.5)*120;
  var a=e.animate([{transform:"translate("+sx+"px,"+sy+"px) translate(-50%,-50%) rotate("+rot+"deg) scale(.7)",opacity:0},
   {transform:"translate("+mx+"px,"+my+"px) translate(-50%,-50%) rotate("+(rot/3)+"deg) scale(1.15)",opacity:1,offset:.55},
   {transform:"translate("+ex+"px,"+ey+"px) translate(-50%,-50%) rotate(0deg) scale("+(inward?.2:.9)+")",opacity:0}],{duration:dur,easing:"cubic-bezier(.45,.05,.35,1)",fill:"forwards"});
  a.onfinish=function(){e.remove()};
 }
 if(anim){for(var i=0;i<14;i++)(function(i){at(150+i*170,function(){fly(i,true)})})(i);
  for(var k=0;k<10;k++)(function(k){at(2600+k*320,function(){fly(k+3,false)})})(k);}
 at(2500,function(){d.classList.add("lg")});
 var sp=d.querySelectorAll(".ni-mn span");for(var j=0;j<sp.length;j++)(function(j){at(2900+j*330,function(){sp[j].classList.add("on")})})(j);
 at(4100,function(){d.classList.add("tx")});
 function end(){if(gone)return;gone=true;T.forEach(clearTimeout);d.classList.add("out");setTimeout(function(){d.remove();st.remove()},850)}
 d.addEventListener("click",end);at(7200,end);
}catch(e){var x=document.getElementById("nIntro");if(x)x.remove()}}
window.nIntroPlay=play;
// पोर्टल पासवर्ड से खुलते ही (या सहेजे पासवर्ड से अपने-आप खुलते ही) इंट्रो
if(typeof window.show==="function"){var _s=window.show;window.show=function(){var r=_s.apply(this,arguments);play();return r}}
})();'''

snippet = ('<!--intro--><script>/* नियति इंट्रो: केवल पंडित पोर्टल में प्रवेश पर */' +
           JS.replace('__CSS__', json.dumps(re.sub(r'\n\s*', '', CSS))).replace('__Y__', json.dumps(yantra())) + '</script><!--/intro-->')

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
