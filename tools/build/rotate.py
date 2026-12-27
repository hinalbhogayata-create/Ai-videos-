# usage: python3 rotate.py <ghp> — adds the "घुमाव" (auto-rotate) control to every portal page. Idempotent.
# When the phone's own rotation already works (the page becomes wider than tall) nothing is done.
# When the installed app stays upright, auto-rotate (switched on by the user) reads the motion sensor
# and turns the page 90° to match how the phone is held.
import re, glob, sys, json
S = sys.argv[1]

CSS = r'''
html.nr90,html.nr270{overflow:hidden;height:100%;background:var(--nr-bg,#1c0509)}
html.nr90 body,html.nr270 body{position:fixed!important;top:0;left:0;margin:0;width:var(--nr-h)!important;height:var(--nr-w)!important;min-height:0!important;overflow-y:auto!important;overflow-x:hidden!important;-webkit-overflow-scrolling:touch;transform-origin:0 0;transition:transform .35s ease}
html.nr90 body{transform:translateX(var(--nr-w)) rotate(90deg)}
html.nr270 body{transform:translateY(var(--nr-h)) rotate(-90deg)}
#nRot{position:fixed;left:12px;bottom:max(14px,env(safe-area-inset-bottom));z-index:2147482000;width:46px;height:46px;border-radius:50%;border:1px solid rgba(241,207,115,.6);
 background:rgba(60,8,14,.82);color:#f1cf73;font:600 20px/1 system-ui,sans-serif;display:grid;place-items:center;box-shadow:0 4px 14px rgba(0,0,0,.3);cursor:pointer;-webkit-tap-highlight-color:transparent;touch-action:manipulation;-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px)}
#nRot svg{width:24px;height:24px}
#nRot.need{opacity:.75;border-style:dashed}#nRot.on{background:linear-gradient(145deg,#f2a93b,#c4570b);color:#fff;border-color:#ffe08a}
#nRot.on:after{content:"";position:absolute;inset:-4px;border-radius:50%;border:2px solid rgba(255,224,138,.6);animation:nRp 2.4s ease-out infinite}
#nRot:focus-visible{outline:3px solid #ffe08a;outline-offset:3px}
@keyframes nRp{from{transform:scale(.9);opacity:1}to{transform:scale(1.35);opacity:0}}
#nRotT{position:fixed;left:50%;bottom:max(70px,calc(env(safe-area-inset-bottom) + 56px));transform:translateX(-50%);z-index:2147482001;max-width:min(92vw,420px);padding:10px 16px;border-radius:14px;background:rgba(40,6,8,.92);color:#fff3dc;font:500 15px/1.45 system-ui,sans-serif;text-align:center;box-shadow:0 8px 24px rgba(0,0,0,.35);opacity:0;transition:opacity .3s;pointer-events:none}
#nRotT.show{opacity:1}
html.nr90 #nRotT{left:auto;right:max(70px,calc(env(safe-area-inset-right) + 56px));bottom:50%;transform:translateY(50%) translateX(50%) rotate(90deg);transform-origin:center}
html.nr270 #nRotT{left:max(70px,calc(env(safe-area-inset-left) + 56px));bottom:50%;transform:translateY(50%) translateX(-50%) rotate(-90deg)}
html.nr90 #nRot{transform:rotate(90deg)}html.nr270 #nRot{transform:rotate(-90deg)}
@media print{#nRot,#nRotT{display:none}}
@media(prefers-reduced-motion:reduce){html.nr90 body,html.nr270 body{transition:none}#nRot.on:after{animation:none}}
'''

JS = r'''(function(){try{
var K="nRot",ios=/iPhone|iPad|iPod/.test(navigator.userAgent)||(navigator.platform==="MacIntel"&&navigator.maxTouchPoints>1);
if(!("ondevicemotion" in window)&&!window.DeviceMotionEvent)return;
if(!matchMedia("(pointer:coarse)").matches)return;
var H=document.documentElement,st=document.createElement("style");st.textContent=__CSS__;H.appendChild(st);
var on=false,cur=0,cand=0,since=0,perm=false,b,t,tt;
function dims(){var w=Math.min(screen.width,screen.height),h=Math.max(screen.width,screen.height);
 var vw=window.innerWidth,vh=window.innerHeight;if(vw<vh){w=vw;h=vh}
 H.style.setProperty("--nr-w",w+"px");H.style.setProperty("--nr-h",h+"px")}
function apply(a){if(a===cur)return;var K2=window.__nKeep;if(K2)K2.mark();cur=a;H.classList.toggle("nr90",a===90);H.classList.toggle("nr270",a===270);dims();
 window.dispatchEvent(new Event("resize"));if(K2)K2.restore()}
function nativeLand(){return window.innerWidth>window.innerHeight&&!cur}
function motion(e){var g=e.accelerationIncludingGravity;if(!g||g.x==null)return;perm=true;
 var x=ios?g.x:-g.x,y=ios?g.y:-g.y,ax=Math.abs(x),ay=Math.abs(y),want=cur;
 if(window.innerWidth>window.innerHeight&&!cur){want=0}
 else if(ax>6.5&&ay<4.5)want=x<0?90:270;else if(ay>6.5&&ax<4.5)want=0;
 var now=Date.now();if(want!==cand){cand=want;since=now;return}
 if(want!==cur&&now-since>350)apply(want)}
function toast(m){if(!t){t=document.createElement("div");t.id="nRotT";t.setAttribute("role","status");H.appendChild(t)}t.textContent=m;t.classList.add("show");clearTimeout(tt);tt=setTimeout(function(){t.classList.remove("show")},3200)}
function listen(){window.removeEventListener("devicemotion",motion);window.addEventListener("devicemotion",motion)}
function needAsk(){var D=window.DeviceMotionEvent;return !!(D&&typeof D.requestPermission==="function")}
function ask(cb){var D=window.DeviceMotionEvent;if(D&&typeof D.requestPermission==="function"){D.requestPermission().then(function(r){cb(r==="granted")},function(){cb(false)})}else cb(true)}
function setOn(v,quiet){on=v;try{localStorage.setItem(K,v?"1":"0")}catch(e){}if(b){b.classList.toggle("on",v);b.setAttribute("aria-pressed",v?"true":"false")}
 if(v){listen();if(!quiet)toast("📱 घुमाव चालू — फ़ोन को जिस ओर घुमाएँगे, पेज उसी ओर घूमेगा")}else{window.removeEventListener("devicemotion",motion);apply(0);if(!quiet)toast("घुमाव बन्द — पेज सीधा रहेगा")}}
function btn(){b=document.createElement("button");b.id="nRot";b.type="button";b.setAttribute("aria-label","घुमाव · Auto-rotate");b.title="घुमाव · Auto-rotate";
 b.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="7" y="2.5" width="10" height="17" rx="2"/><path d="M11 17h2"/><path d="M3 12a9 9 0 0 0 5 8"/><path d="M3.5 17.5 5 20.5l3-1"/><path d="M21 12a9 9 0 0 0-5-8"/><path d="M20.5 6.5 19 3.5l-3 1"/></svg>';
 b.addEventListener("click",function(){if(on&&!perm&&needAsk()){ask(function(ok){b.classList.remove("need");if(ok){listen();toast("📱 घुमाव चालू — फ़ोन को जिस ओर घुमाएँगे, पेज उसी ओर घूमेगा")}else setOn(false,true)});return}if(on){setOn(false)}else{ask(function(ok){if(ok)setOn(true);else toast("फ़ोन ने मोशन सेंसर की अनुमति नहीं दी — Settings › Safari › Motion & Orientation Access चालू करें")})}});
 H.appendChild(b);b.classList.toggle("on",on);b.setAttribute("aria-pressed",on?"true":"false")}
window.addEventListener("resize",function(){if(cur&&window.innerWidth>window.innerHeight&&!H.classList.contains("nr90")&&!H.classList.contains("nr270"))return;if(cur)dims()});
window.addEventListener("orientationchange",function(){setTimeout(function(){if(window.innerWidth>window.innerHeight&&cur){cur=0;H.classList.remove("nr90","nr270")}},300)});
function init(){btn();var s=null;try{s=localStorage.getItem(K)}catch(e){}
 if(s==="1"){on=true;b.classList.add("on");listen();
  // iOS: अनुमति केवल घुमाव बटन दबाने पर माँगी जाती है (पेज छूने पर कोई popup नहीं)।
  // ऐप दोबारा खुलने पर यदि सेंसर बन्द मिले तो बटन पर हल्का संकेत — दबाते ही फिर चालू।
  setTimeout(function(){if(on&&!perm&&needAsk())b.classList.add("need")},1500)}}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",init);else init();
}catch(e){}})();'''

KEEP = r'''(function(){try{
// पढ़ने की जगह बनाए रखें: फ़ोन घुमाने (घुमाव बटन या फ़ोन का अपना rotation) पर पेज वहीं रहे जहाँ पढ़ रहे थे
var H=document.documentElement,SEL="h1,h2,h3,h4,h5,h6,p,li,summary,tr,td,img,figure,blockquote,pre,dt,dd,section,article,details,.step,.card",A=null,lw=0,busy=0;
function rot(){return H.classList.contains("nr90")||H.classList.contains("nr270")}
function abs(e){var y=0;while(e){y+=e.offsetTop;e=e.offsetParent}return y}
function sy(){return rot()?document.body.scrollTop:(window.pageYOffset||H.scrollTop||0)}
function to(v){var o={top:v,left:0,behavior:"instant"};try{if(rot())document.body.scrollTo(o);else window.scrollTo(o)}catch(e){if(rot())document.body.scrollTop=v;else window.scrollTo(0,v)}}
function flow(e){while(e&&e!==document.body){var p=getComputedStyle(e).position;if(p==="fixed"||p==="sticky")return false;e=e.parentElement}return true}
function vh(){return rot()?document.body.clientHeight:window.innerHeight}
function pt(rx,ry){var W=window.innerWidth,Y=window.innerHeight;if(H.classList.contains("nr90"))return[W-ry,rx];if(H.classList.contains("nr270"))return[ry,Y-rx];return[rx,ry]}
function caret(x,y){try{if(document.caretRangeFromPoint)return document.caretRangeFromPoint(x,y);if(document.caretPositionFromPoint){var c=document.caretPositionFromPoint(x,y);if(c){var r=document.createRange();r.setStart(c.offsetNode,c.offset);return r}}}catch(e){}return null}
function mark(){if(busy)return;var k=0.3*vh(),y=sy()+k,bw=rot()?document.body.clientWidth:window.innerWidth;
 var xs=[bw*0.5,40,bw*0.25,bw*0.75];for(var j=0;j<xs.length;j++){var q=pt(xs[j],k),r=caret(q[0],q[1]);
  if(r&&r.startContainer&&r.startContainer.nodeType===3&&r.startContainer.parentElement&&flow(r.startContainer.parentElement)){A={n:r.startContainer,o:r.startOffset,k:0.3};return}}
 var C=[],L=document.body.querySelectorAll(SEL),i,e,h,t;
 for(i=0;i<L.length;i++){e=L[i];h=e.offsetHeight;if(!h||!e.offsetParent)continue;t=abs(e);if(t<=y&&t+h>y)C.push([h,t,e])}
 C.sort(function(a,b){return a[0]-b[0]});var b=null;
 for(i=0;i<C.length&&i<40;i++)if(flow(C[i][2])){b=C[i];break}
 A=b?{e:b[2],f:Math.max(0,Math.min(1,(y-b[1])/b[0])),k:0.3}:null}
function tpos(a){var n=a.n,p=n.parentNode;if(!p||!n.isConnected)return null;var s=document.createElement("span"),r=document.createRange(),o=Math.min(a.o,n.length);
 try{r.setStart(n,o);r.collapse(true);r.insertNode(s);var y=abs(s);s.remove();p.normalize();return y}catch(e){if(s.parentNode)s.remove();return null}}
function sb(v){H.style.scrollBehavior=v;document.body.style.scrollBehavior=v}
function restore(){if(!A)return;var a=A;busy=1;sb("auto");var go=function(){var y=a.n?tpos(a):(a.e.isConnected?abs(a.e)+a.f*a.e.offsetHeight:null);if(y!=null)to(Math.max(0,y-a.k*vh()))};
 requestAnimationFrame(function(){go();requestAnimationFrame(function(){go();setTimeout(function(){go();sb("");setTimeout(function(){busy=0},700)},380)})})}
var tm;function sc(){clearTimeout(tm);tm=setTimeout(mark,120)}
window.addEventListener("scroll",sc,{passive:true});document.addEventListener("scroll",sc,{passive:true,capture:true});
window.addEventListener("resize",function(){var w=window.innerWidth;if(lw&&Math.abs(w-lw)>40)restore();lw=w});
window.addEventListener("orientationchange",function(){setTimeout(restore,250)});
window.addEventListener("pageshow",function(){lw=window.innerWidth});lw=window.innerWidth;
window.__nKeep={mark:mark,restore:restore,get:function(){return A}};
}catch(e){}})();'''

# घुमाव बटन हटाया (उपयोगकर्ता का निर्णय): फ़ोन का अपना auto-rotation ही पर्याप्त — manifest में orientation "any"।
# केवल पढ़ने की जगह बनाए रखने वाला KEEP रहता है; पुराना सहेजा "nRot" मान साफ़।
snippet = ('<!--nrot--><script>/* फ़ोन घुमाने पर पढ़ने की जगह बनी रहे */try{localStorage.removeItem("nRot")}catch(e){}' + KEEP + '</script><!--/nrot-->')

pages = [S + '/portal.html', S + '/granthalaya/index.html', S + '/kundli/index.html', S + '/muhurat/index.html'] + glob.glob(S + '/granthalaya/*/index.html')
n = 0
for f in pages:
    t = open(f, encoding='utf-8').read()
    if 'location.replace(' in t[:1500]:
        continue
    t = re.sub(r'<!--nrot-->.*?<!--/nrot-->', '', t, flags=re.S)
    k = t.find('<!--/intro-->')
    i = k + len('<!--/intro-->') if k != -1 else re.search(r'<head[^>]*>', t).end()
    t = t[:i] + snippet + t[i:]
    open(f, 'w', encoding='utf-8').write(t); n += 1
print('rotate ->', n, 'pages')
