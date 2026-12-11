#!/usr/bin/env python3
"""Build granthalaya/aaj-ka-panchang/ (mobile 'today's UK panchang' web-app)
from nitya-tarpan-vidhi/index.html: reuses its lock, menu, footer, strip and the PK
astronomy script. Usage: build.py <gh-pages worktree> <icons dir>"""
import sys, os, shutil, json
G = sys.argv[1]; ICON = sys.argv[2]
src = open(f'{G}/granthalaya/nitya-tarpan-vidhi/index.html', encoding='utf-8').read()
out = f'{G}/granthalaya/aaj-ka-panchang'; os.makedirs(out, exist_ok=True)

head_top = src[:src.index('<style>\n:root')]
nb_to_head = src[src.index('<!--nb-->'):src.index('</head>')]
b0 = src.index('<body>'); lk = src.index('document.getElementById("nLockF")', b0)
body_lock = src[b0:src.index('</script>', lk) + 9]
i = src.index('window.PK'); s = src.rfind('<script', 0, i)
pk = src[s:src.index('</script>', i) + 9]
tail = src[src.index('<!--nf-->'):]

head_top = head_top.replace('<meta name="viewport" content="width=device-width, initial-scale=1">',
 '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
 '<title>आज का पंचांग · UK · Niyati</title>\n'
 '<link rel="manifest" href="manifest.webmanifest">\n'
 '<link rel="apple-touch-icon" href="icon-180.png">\n'
 '<meta name="apple-mobile-web-app-capable" content="yes">\n'
 '<meta name="mobile-web-app-capable" content="yes">\n'
 '<meta name="apple-mobile-web-app-title" content="पंचांग">\n'
 '<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">\n'
 '<meta name="theme-color" content="#4e100c">')
import re
head_top = re.sub(r'<title>(?!आज का पंचांग)[^<]*</title>\n?', '', head_top)

CSS = r'''<style>
:root{--bg:#fbf4e6;--card:#fffdf8;--ink:#2b1d12;--mute:#7a6650;--saf:#b4500b;--line:#ead9bc;--mar:#6e0d0d}
@media (prefers-color-scheme:dark){:root{--bg:#1a120c;--card:#261b12;--ink:#f3e6d2;--mute:#b9a589;--saf:#f0914a;--line:#45341f;--mar:#ffb98a}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:'Noto Serif Devanagari',serif;line-height:1.6;-webkit-text-size-adjust:100%}
.pw{max-width:560px;margin:0 auto;padding:14px 14px 26px}
.hero{position:relative;overflow:hidden;border-radius:22px;padding:20px 18px 18px;color:#fff3dc;background:radial-gradient(120% 120% at 85% 0%,#8a2a12 0%,#4e100c 55%,#2c0705 100%);box-shadow:0 14px 30px rgba(60,10,5,.28)}
.hero:after{content:"";position:absolute;right:-40px;top:-40px;width:170px;height:170px;border-radius:50%;border:1px solid rgba(243,193,90,.25);box-shadow:0 0 0 18px rgba(243,193,90,.06)}
.hero .k{font:600 12px/1 Mukta,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#f3c15a}
.hero .d{margin:8px 0 2px;font-size:15px;color:#ffe2b4}
.hero .t{font:400 clamp(30px,8.5vw,42px)/1.15 "Yatra One",serif;color:#fff}
.hero .m{margin-top:6px;font-size:15.5px;color:#ffe9c8}
.hero .ev{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}
.hero .ev span{padding:3px 11px;border-radius:999px;background:#f3c15a;color:#4a0c07;font:600 13px/1.6 Mukta,sans-serif}
.now{margin:10px 0 0;padding:8px 12px;border-radius:12px;background:rgba(255,255,255,.1);font-size:14px;color:#ffe9c8}
.cities{display:flex;gap:6px;overflow-x:auto;margin:14px -14px 0;padding:0 14px 4px;scrollbar-width:none}
.cities::-webkit-scrollbar{display:none}
.cities button{all:unset;flex:none;cursor:pointer;padding:6px 13px;border-radius:999px;border:1px solid var(--line);background:var(--card);font:500 14px/1.4 Mukta,sans-serif;color:var(--mute)}
.cities button[aria-pressed=true]{background:var(--mar);border-color:var(--mar);color:#fff3dc}
@media (prefers-color-scheme:dark){.cities button[aria-pressed=true]{color:#2c0705}}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:14px}
.tile{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:11px 13px}
.tile.w{grid-column:1/-1}
.tile .l{font:600 11.5px/1.3 Mukta,sans-serif;letter-spacing:.06em;color:var(--saf)}
.tile .v{font-size:17px;font-weight:600;margin-top:2px}
.tile .s{font-size:12.5px;color:var(--mute)}
.sun{display:flex;gap:10px}.sun .tile{flex:1;text-align:center}
.sun svg{width:22px;height:22px;stroke:var(--saf);fill:none;stroke-width:1.8;stroke-linecap:round}
h2.h{font:600 16px/1.3 "Noto Serif Devanagari",serif;color:var(--mar);margin:22px 2px 8px}
.wk{background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden}
.wk div{display:flex;justify-content:space-between;gap:10px;padding:9px 13px;border-top:1px solid var(--line);font-size:14.5px}
.wk div:first-child{border-top:0}
.wk b{font-weight:600}.wk i{font-style:normal;color:var(--saf);font:600 12.5px/1.8 Mukta,sans-serif;text-align:right}
.act{display:flex;gap:10px;flex-wrap:wrap;margin-top:16px}
.act a,.act button{all:unset;cursor:pointer;flex:1 1 200px;text-align:center;padding:11px 14px;border-radius:14px;font:600 15px/1.3 Mukta,sans-serif;background:var(--mar);color:#fff3dc}
.act a{background:transparent;border:1.5px solid var(--mar);color:var(--mar)}
@media (prefers-color-scheme:dark){.act button{color:#2c0705}}
.how{margin-top:18px;padding:13px 15px;border-radius:16px;border:1px dashed var(--saf);background:var(--card);font-size:14.5px}
.how b{color:var(--mar)}.how ol{margin:6px 0 0;padding-left:20px}
.fn{margin-top:14px;font-size:12px;color:var(--mute)}
.skc{margin-top:16px;background:var(--card);border:1.5px solid var(--line);border-radius:18px;padding:16px 15px;text-align:left}
.skc .tt{text-align:center;color:var(--saf);font-weight:700;font-size:17px}
.skc .dt{text-align:center;color:var(--saf);font-weight:600;font-size:16px}.skc .dt b{color:var(--ink)}
.skc .sv{text-align:center;color:var(--mute);font-size:14px}
.skc .sk{font-size:16.5px;line-height:1.95;margin-top:8px}
.skc .p{color:#8a3aa0}.skc .b{color:#2a4bb5}.skc .o{color:var(--saf)}
@media (prefers-color-scheme:dark){.skc .p{color:#d79be6}.skc .b{color:#8fa8ff}}
.skc hr{border:0;border-top:1px dashed var(--line);margin:14px 0 10px}
.skc .cpb{display:flex;gap:8px;margin-top:12px}.skc .cpb button{all:unset;cursor:pointer;flex:1;text-align:center;padding:8px;border-radius:12px;border:1px solid var(--line);font:600 13.5px/1.3 Mukta,sans-serif;color:var(--mar)}
html.standalone .how{display:none}
</style>
'''

BODY = r'''
<main class="pw">
<section class="hero" aria-live="polite">
 <div class="k">आज का पंचांग · UK</div>
 <div class="d" id="pD"></div>
 <div class="t" id="pT"></div>
 <div class="m" id="pM"></div>
 <div class="ev" id="pE"></div>
 <div class="now" id="pN" hidden></div>
</section>
<div class="cities" id="pC" role="group" aria-label="स्थान"></div>
<div class="sun" style="margin-top:12px">
 <div class="tile"><svg viewBox="0 0 24 24"><path d="M12 3v3M4.9 7.9l2.1 2.1M19.1 7.9 17 10M3 17h18M7 17a5 5 0 0 1 10 0"/></svg><div class="l">सूर्योदय</div><div class="v" id="pR"></div></div>
 <div class="tile"><svg viewBox="0 0 24 24"><path d="M12 9V6M4.9 7.9l2.1 2.1M19.1 7.9 17 10M3 17h18M7 17a5 5 0 0 1 10 0M9 4l3 2 3-2"/></svg><div class="l">सूर्यास्त</div><div class="v" id="pS"></div></div>
</div>
<div class="grid" id="pG"></div>
<h2 class="h">सङ्कल्प पञ्चाङ्ग</h2>
<div class="skc" id="pK"></div>
<h2 class="h">आगामी ७ दिन</h2>
<div class="wk" id="pW"></div>
<div class="act">
 <button type="button" id="pImg">आज का चित्र बनाएँ (वॉलपेपर)</button>
 <a href="../nitya-tarpan-vidhi/#pk">नित्य तर्पण · संकल्प</a>
</div>
<div class="how"><b>मोबाइल पर ऐप की तरह लगाएँ — रोज़ अपने-आप बदलेगा</b>
<ol><li>iPhone: Safari में यह पेज खोलें → नीचे <b>Share</b> (□↑) → <b>Add to Home Screen</b> → Add.</li>
<li>Android: Chrome में ⋮ मेनू → <b>Add to Home screen / Install app</b>.</li>
<li>होम-स्क्रीन के “पंचांग” आइकन से खोलें — पहली बार पासवर्ड डालें, फिर हर दिन उसी दिन का पंचांग दिखेगा।</li></ol></div>
<p class="fn">गणना खगोलीय सूत्रों (लाहिरी अयनांश) से फ़ोन पर ही होती है — इंटरनेट न होने पर भी चलती है। पंचांग सूर्योदय के समय का है; तिथि आदि के अंत-समय UK समय में हैं, कुछ मिनट का अंतर संभव है। पर्व-निर्णय के लिए स्थानीय पञ्चाङ्ग से मिला लें।</p>
</main>
'''

APP = r'''<script>
(function(){
var P=window.PK,$=function(i){return document.getElementById(i)};
if(matchMedia('(display-mode: standalone)').matches||navigator.standalone)document.documentElement.classList.add('standalone');
var CITY=[["London","लंदन",51.5072,-0.1276],["Leicester","लेस्टर",52.6369,-1.1398],["Birmingham","बर्मिंघम",52.4862,-1.8904],["Manchester","मैनचेस्टर",53.4808,-2.2426],["Edinburgh","एडिनबरा",55.9533,-3.1883],["Glasgow","ग्लासगो",55.8642,-4.2518]];
var ci=0;try{ci=+localStorage.getItem('pk_city')||0}catch(e){}if(!CITY[ci])ci=0;
function hm(ms){return new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/London',hourCycle:'h23',hour:'2-digit',minute:'2-digit'}).format(new Date(ms))}
function ymd(ms){var o={};new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/London',year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(new Date(ms)).forEach(function(p){o[p.type]=p.value});return {y:+o.year,m:+o.month,d:+o.day,k:o.year+o.month+o.day}}
function endT(ms,base){if(!ms)return '-';var a=ymd(ms),b=ymd(base);return hm(ms)+(a.k!==b.k?' (कल)':'')}
function hiDate(ms,opt){return new Intl.DateTimeFormat('hi-IN',Object.assign({timeZone:'Europe/London'},opt)).format(new Date(ms))}
function at(civil,city){var n=P.compute(P.londonToUTC(civil.y,civil.m,civil.d,12,0),civil,city[2],city[3]);return P.compute(n.rise,civil,city[2],city[3])}
function events(c){var e=[],t=c.tn,k=c.paksha;
 if(t===10)e.push('एकादशी');if(t===12)e.push('प्रदोष');if(t===14&&!k)e.push('पूर्णिमा');if(t===14&&k)e.push('अमावस्या');
 if(t===3&&k)e.push('संकष्टी चतुर्थी');if(t===3&&!k)e.push('विनायक चतुर्थी');if(t===13&&k)e.push('मासिक शिवरात्रि');if(t===7)e.push('अष्टमी');return e}
function pk(c){return c.paksha?'कृष्ण':'शुक्ल'}
var DAY='',S={};
function render(){
 var city=CITY[ci],now=Date.now(),td=ymd(now);DAY=td.k;
 var c=at(td,city),noon=P.londonToUTC(td.y,td.m,td.d,12,0);S={c:c,city:city,ms:noon};
 var masa=(c.adhik?'अधिक ':'')+c.masa;
 $('pD').textContent=hiDate(noon,{weekday:'long',day:'numeric',month:'long',year:'numeric'});
 $('pT').textContent=pk(c)+' '+c.tithi;
 $('pM').textContent=masa+' मास · '+c.ritu+' ऋतु · '+c.vaarN;
 $('pE').innerHTML=events(c).map(function(e){return '<span>'+e+'</span>'}).join('');
 var cn=P.compute(now,td,city[2],city[3]);
 if(now>c.rise&&(cn.tn!==c.tn||cn.paksha!==c.paksha)){$('pN').hidden=false;$('pN').textContent='अभी ('+hm(now)+' UK): '+pk(cn)+' '+cn.tithi+' चल रही है · समाप्ति '+endT(cn.tEnd,now)}else $('pN').hidden=true;
 $('pR').textContent=hm(c.rise);$('pS').textContent=hm(c.set);
 var T=[['तिथि',c.tithi+' ('+pk(c)+')','समाप्ति '+endT(c.tEnd,noon)],['नक्षत्र',c.naks,'समाप्ति '+endT(c.nEnd,noon)],
  ['योग',c.yoga,'समाप्ति '+endT(c.yEnd,noon)],['करण',c.kar1+', '+c.kar2,''],
  ['चन्द्र राशि',c.moonR,'सूर्य: '+c.sunR],['मास',masa+' (अमान्त)',((c.adhik?'अधिक ':'')+c.pmasa)+' (पूर्णिमान्त)'],
  ['संवत्',' विक्रम '+c.vikG+' · शक '+c.saka,c.vikName+' / '+c.sakaName+' संवत्सर',1],['अयन · ऋतु · वार',c.ayana.replace(/े$/,'')+' · '+c.ritu+' · '+c.vaarN,'',1]];
 $('pG').innerHTML=T.map(function(r){return '<div class="tile'+(r[3]?' w':'')+'"><div class="l">'+r[0]+'</div><div class="v">'+r[1]+'</div>'+(r[2]?'<div class="s">'+r[2]+'</div>':'')+'</div>'}).join('');
 var kar=c.kar1+' परं '+c.kar2,masaP=(c.adhik?'अधिक ':'')+c.pmasa,pkx=pk(c),bb=function(s){return '<span class="b">'+s+'</span>'};
 var tail=function(m){return ' '+c.ayana+' '+c.ritu+'-'+bb('ऋतौ')+', '+m+'-'+bb('मासे')+', '+pkx+'-'+bb('पक्षे')+', '+c.tithiLoc+' - '+bb('तिथौ')+', '+c.vaar+' -'+bb('वासरे')+' '+c.naks+' - '+bb('नक्षत्रे')+', '+c.yoga+' -'+bb('योगे')+', '+kar+' – '+bb('करणे')+' – <span class="o">सुमुहूर्ते</span> '+c.moonR+' -'+bb('राशिस्थिते चन्द्रे')+', '+c.sunR+'–'+bb('राशिस्थिते सूर्ये')+', '+c.jupR+'–'+bb('राशिस्थिते देवगुरौ')};
 var sw=P.sakaWords(c.saka),hA=sw+' श्री शालिवाहन-शके अस्मिन्वर्तमाने <span class="p">'+c.sakaName+'नाम</span> संवत्सरे, <span class="p">'+P.vikWords(c.vikG)+' विक्रमाब्धे '+c.vikName+'नाम संवत्सरे,</span>'+tail(masa);
 var hP=sw+' श्री शालिवाहन-शके अस्मिन्वर्तमाने <span class="p">'+c.sakaName+'नाम संवत्सरे</span>,'+tail(masaP);
 var dv=function(s){return String(s).replace(/[0-9]/g,function(d){return '०१२३४५६७८९'[d]})};
 S.kA=hA.replace(/<[^>]+>/g,'');S.kP=hP.replace(/<[^>]+>/g,'');
 $('pK').innerHTML='<div class="tt">UK समय के अनुसार पञ्चाङ्ग (अमान्त)</div><div class="dt">'+('0'+td.d).slice(-2)+'-'+('0'+td.m).slice(-2)+'-'+td.y+' '+masa+', '+pkx+', '+c.tithi+', <b>'+c.vaarN+'</b></div><div class="sv">गुजराती संवत '+dv(c.vikG)+'</div><div class="sk">'+hA+'</div><hr><div class="tt" style="font-size:16px">पञ्चाङ्ग (पूर्णिमान्त)</div><div class="sk">'+hP+'</div><div class="cpb"><button type="button" data-k="kA">कॉपी (अमान्त)</button><button type="button" data-k="kP">कॉपी (पूर्णिमान्त)</button></div>';
 $('pK').querySelectorAll('button').forEach(function(b){b.onclick=function(){var s=S[b.dataset.k];(navigator.clipboard?navigator.clipboard.writeText(s):Promise.reject()).then(function(){b.textContent='✓ कॉपी हो गया'},function(){prompt('कॉपी करें',s)})}});
 document.querySelectorAll('#pC button').forEach(function(b,i){b.setAttribute('aria-pressed',i===ci)});
 setTimeout(week,30);
}
function week(){var city=CITY[ci],h='';for(var i=1;i<=7;i++){var ms=P.londonToUTC(+DAY.slice(0,4),+DAY.slice(4,6),+DAY.slice(6),12,0)+i*864e5,dd=ymd(ms),c=at(dd,city),e=events(c);
 h+='<div><span><b>'+hiDate(ms,{weekday:'short',day:'numeric',month:'short'})+'</b> · '+pk(c)+' '+c.tithi+'</span><i>'+e.join(', ')+'</i></div>'}$('pW').innerHTML=h}
CITY.forEach(function(c,i){var b=document.createElement('button');b.type='button';b.textContent=c[1];b.onclick=function(){ci=i;try{localStorage.setItem('pk_city',i)}catch(e){}render()};$('pC').appendChild(b)});
render();
// रोज़ अपने-आप: UK की आधी रात के बाद, या ऐप दोबारा खोलने पर नया दिन
setInterval(function(){if(ymd(Date.now()).k!==DAY)render()},60000);
document.addEventListener('visibilitychange',function(){if(!document.hidden)render()});
addEventListener('pageshow',function(e){if(e.persisted)render()});
// आज का चित्र (फ़ोन वॉलपेपर / स्टेटस के लिए)
$('pImg').onclick=function(){var btn=this;btn.disabled=true;
 (document.fonts?document.fonts.load('400 40px "Yatra One"').then(function(){return document.fonts.load('600 40px "Noto Serif Devanagari"')}):Promise.resolve()).catch(function(){}).then(function(){
 var W=1170,H=2532,cv=document.createElement('canvas');cv.width=W;cv.height=H;var x=cv.getContext('2d'),c=S.c;
 var g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,'#2c0705');g.addColorStop(.5,'#4e100c');g.addColorStop(1,'#1f0503');x.fillStyle=g;x.fillRect(0,0,W,H);
 x.strokeStyle='rgba(243,193,90,.18)';x.lineWidth=3;x.beginPath();x.arc(W/2,1560,640,0,7);x.stroke();x.beginPath();x.arc(W/2,1560,700,0,7);x.stroke();
 x.textAlign='center';var y=1060,F='"Noto Serif Devanagari",serif';
 function t(s,f,col,dy){x.font=f;x.fillStyle=col;x.fillText(s,W/2,y);y+=dy}
 t('आज का पंचांग · UK','600 40px Mukta,sans-serif','#f3c15a',80);
 t(hiDate(S.ms,{weekday:'long',day:'numeric',month:'long',year:'numeric'}),'600 48px '+F,'#ffe2b4',140);
 t(pk(c)+' '+c.tithi,'400 120px "Yatra One",serif','#ffffff',90);
 t((c.adhik?'अधिक ':'')+c.masa+' मास · '+c.ritu+' ऋतु','600 46px '+F,'#ffe9c8',110);
 var ev=events(c);if(ev.length){x.font='700 46px Mukta,sans-serif';var s=ev.join(' · '),w=x.measureText(s).width+70;x.fillStyle='#f3c15a';x.beginPath();x.roundRect?x.roundRect(W/2-w/2,y-60,w,84,42):x.rect(W/2-w/2,y-60,w,84);x.fill();x.fillStyle='#4a0c07';x.fillText(s,W/2,y);y+=120}
 var R=[['नक्षत्र',c.naks],['योग',c.yoga],['तिथि समाप्ति',endT(c.tEnd,S.ms)],['सूर्योदय / सूर्यास्त',hm(c.rise)+' / '+hm(c.set)],['चन्द्र राशि',c.moonR]];
 R.forEach(function(r){x.font='600 40px '+F;x.fillStyle='#f3c15a';x.textAlign='right';x.fillText(r[0],W/2-24,y);x.textAlign='left';x.fillStyle='#fff3dc';x.font='600 46px '+F;x.fillText(r[1],W/2+24,y);y+=78});
 x.textAlign='center';x.font='600 34px Mukta,sans-serif';x.fillStyle='rgba(255,226,180,.75)';x.fillText(S.city[1]+' · विक्रम संवत् '+c.vikG+' · नियति',W/2,H-170);
 cv.toBlob(function(b){btn.disabled=false;var f=new File([b],'panchang-'+DAY+'.png',{type:'image/png'});
  if(navigator.canShare&&navigator.canShare({files:[f]}))navigator.share({files:[f],title:'आज का पंचांग'}).catch(function(){});
  else{var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=f.name;document.body.appendChild(a);a.click();a.remove()}},'image/png')})};
if('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js').catch(function(){});
})();
</script>
'''

html = head_top + CSS + nb_to_head + '</head>\n' + body_lock + '\n' + BODY + pk + '\n' + APP + tail
html = html.replace('<h1>ग्रंथालय · Granthalaya</h1>', '<h1>आज का पंचांग · UK</h1>')
open(f'{out}/index.html', 'w', encoding='utf-8').write(html)

json.dump({"name": "आज का पंचांग · UK (Niyati)", "short_name": "पंचांग", "start_url": "./", "scope": "./",
 "display": "standalone", "background_color": "#fbf4e6", "theme_color": "#4e100c", "lang": "hi",
 "icons": [{"src": "icon-192.png", "sizes": "192x192", "type": "image/png"},
           {"src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"}]},
 open(f'{out}/manifest.webmanifest', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

open(f'{out}/sw.js', 'w').write("""// आज का पंचांग — network-first, offline fallback
const C='panchang-v1';
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(['./','icon-192.png'])).catch(()=>{}))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('panchang-')&&n!==C).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin||!u.pathname.includes('/aaj-ka-panchang/'))return;
 e.respondWith(fetch(e.request,{cache:'no-cache'}).then(r=>{if(r.ok){const cp=r.clone();caches.open(C).then(c=>c.put(e.request,cp))}return r}).catch(()=>caches.match(e.request).then(r=>r||caches.match('./'))))});
""")
for s in (180, 192, 512): shutil.copy(f'{ICON}/icon-{s}.png', out)
print('built', out, len(html))
