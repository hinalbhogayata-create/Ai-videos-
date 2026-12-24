"""पंडित पोर्टल — "डिजिटल-पारम्परिक" रूप (मैरून-सुनहरा हीरो, हाथीदाँत कार्ड, अर्थपूर्ण रेखा-चिह्न, नीचे ऐप-पट्टी)।
केवल रूप बदलता है: ताला, पासवर्ड, डेटा, ग्रंथालय, लिंक वही। Idempotent. Usage: portal3.py <gh-pages worktree>"""
import re, sys
G = sys.argv[1]
p = f'{G}/portal.html'; s = open(p, encoding='utf-8').read()
s = re.sub(r'\n?<!--p3-->.*?<!--/p3-->', '', s, flags=re.S)

SV = 'fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"'
def svg(d): return f'<svg viewBox="0 0 24 24" {SV}>{d}</svg>'
I = {
 'muhurat': svg('<circle cx="12" cy="13" r="7"/><path d="M12 9.5V13l2.4 1.6"/><path d="M12 2.5l.8 1.6 1.7.2-1.2 1.2.3 1.7-1.6-.8-1.6.8.3-1.7-1.2-1.2 1.7-.2z"/>'),
 'kundli': svg('<rect x="4.5" y="4.5" width="15" height="15"/><path d="M4.5 4.5l15 15M19.5 4.5l-15 15M12 4.5L19.5 12 12 19.5 4.5 12z"/>'),
 'panchang': svg('<rect x="4" y="5.5" width="16" height="14" rx="2.5"/><path d="M4 10h16M8.5 3.5v4M15.5 3.5v4"/><path d="M14.5 13.2a2.6 2.6 0 1 0 0 4.2 3.2 3.2 0 0 1 0-4.2z"/>'),
 'yajman': svg('<rect x="5.5" y="4.5" width="13" height="16" rx="2"/><path d="M9.5 4.5V3h5v1.5"/><circle cx="12" cy="10.5" r="2.2"/><path d="M8.5 17c.7-2 2-3 3.5-3s2.8 1 3.5 3"/>'),
 'milan': svg('<circle cx="9" cy="13.5" r="4.5"/><circle cx="15" cy="13.5" r="4.5"/><path d="M12 6.8c-1-1.6-3.6-1.3-3.6.8 0 1.4 1.8 2.6 3.6 3.6 1.8-1 3.6-2.2 3.6-3.6 0-2.1-2.6-2.4-3.6-.8z"/>'),
 'naam': svg('<path d="M5 19l2.5-.6L18 7.9a1.8 1.8 0 0 0-2.5-2.5L5 15.9z"/><path d="M14 7l3 3"/><path d="M12 19h7"/>'),
 'granth': svg('<path d="M12 6.5c-2-1.4-4.6-1.8-7.5-1.5v13c2.9-.3 5.5.1 7.5 1.5 2-1.4 4.6-1.8 7.5-1.5V5c-2.9-.3-5.5.1-7.5 1.5z"/><path d="M12 6.5v13"/>'),
 'vastu': svg('<circle cx="12" cy="12" r="8"/><path d="M12 4v2M12 18v2M4 12h2M18 12h2"/><path d="M14.8 9.2l-1.6 4-4 1.6 1.6-4z"/>'),
 'din': svg('<path d="M3.5 18h17"/><path d="M6.5 18a5.5 5.5 0 0 1 11 0"/><path d="M12 6v2.5M5.2 9.2l1.7 1.7M18.8 9.2l-1.7 1.7"/>'),
 'home': svg('<path d="M4 11l8-6.5 8 6.5"/><path d="M6 9.5V19h12V9.5M10 19v-4.5h4V19"/>'),
 'lock': svg('<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>'),
 'web': svg('<circle cx="12" cy="12" r="8"/><path d="M4 12h16M12 4c2.4 2.4 2.4 13.6 0 16M12 4c-2.4 2.4-2.4 13.6 0 16"/>'),
}
import json
CSS = '''<style id="p3css">
body.p3on{background:#f4ecdd!important;color:#2b1a12}body.p3on>.bg,body.p3on>video{display:none!important}
body.p3on #offpill{bottom:calc(90px + env(safe-area-inset-bottom))!important}
#portal{padding:0 16px 110px!important;max-width:760px;margin:0 auto}#portal>*,#portal .hero>*,#list>*{order:0!important}#list .main:before,#list .main>p:first-child{color:#7a1520!important}#portal>.greet{margin:18px 0 0!important;background:linear-gradient(150deg,#5c0f17,#2f080c)!important;border:1.5px solid #d9ad3c!important;border-radius:24px!important;box-shadow:0 10px 24px rgba(74,12,18,.2)!important}
#portal>.top{position:relative;overflow:hidden;margin:0 -16px 0!important;padding:calc(14px + env(safe-area-inset-top)) 18px 70px!important;border-radius:0 0 32px 32px;background:radial-gradient(120% 90% at 88% 0%,#8d1d27 0%,#4a0c12 48%,#2a0609 100%)!important;border:0!important;box-shadow:0 10px 30px rgba(42,6,9,.25)}
#portal>.top:before{content:"";position:absolute;right:-90px;top:-80px;width:300px;height:300px;background:url(/images/mandala.svg) center/contain no-repeat;opacity:.13;filter:invert(83%) sepia(43%) saturate(600%) hue-rotate(5deg);animation:p3s 90s linear infinite;pointer-events:none}
#portal>.top:after{content:"";position:absolute;left:0;right:0;bottom:0;height:3px;background:linear-gradient(90deg,transparent,#d9ad3c,transparent)}
@keyframes p3s{to{transform:rotate(360deg)}}
#portal>.top img{width:42px!important;height:42px!important;border-radius:12px;background:#fff8ea;padding:3px}
#portal>.top h2{font:700 22px/1.1 Mukta,sans-serif!important;color:#f3d27a!important;letter-spacing:.3px}
#portal>.top small{font:500 11px Poppins,sans-serif!important;letter-spacing:.14em;text-transform:uppercase;color:#f0d9b4!important;opacity:.85}
#portal>.top .acts .btn{width:42px;height:42px;padding:0!important;border-radius:14px!important;display:inline-grid!important;place-items:center;background:rgba(255,255,255,.07)!important;border:1px solid rgba(243,210,122,.35)!important;color:#f3d27a!important;font-size:0!important}
#portal>.top .acts .btn svg{width:20px;height:20px}
#portal>.top .acts .btn .t{display:none}
#portal>.gk{margin:-54px 0 0!important;position:relative;z-index:1;background:linear-gradient(150deg,#5c0f17,#2f080c)!important;box-shadow:0 14px 30px rgba(74,12,18,.25)!important}
#p3q{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:20px 0 4px}
#p3q a{display:flex;flex-direction:column;align-items:center;gap:6px;text-decoration:none;color:#2b1a12;font:600 13.5px/1.2 Mukta,sans-serif;text-align:center}
#p3q span{width:60px;height:60px;border-radius:20px;display:grid;place-items:center;color:#f3d27a;background:linear-gradient(145deg,#7a1520,#4a0c12);box-shadow:0 8px 16px rgba(122,21,32,.28),inset 0 1px 0 rgba(255,255,255,.15);border:1px solid rgba(217,173,60,.55)}
#p3q svg{width:28px;height:28px}
.p3h{display:flex;align-items:center;gap:10px;margin:22px 2px 10px;font:400 19px "Yatra One",serif;color:#7a1520}.p3h:after{content:"";flex:1;height:1px;background:linear-gradient(90deg,#dcc08a,transparent)}
#p3y{display:flex;align-items:center;gap:12px;text-decoration:none;background:linear-gradient(120deg,#123d22,#1f5c36);color:#fff;border-radius:22px;padding:14px 16px;box-shadow:0 10px 22px rgba(18,61,34,.22);position:relative;overflow:hidden}
#p3y:after{content:"";position:absolute;right:-30px;top:-30px;width:120px;height:120px;border-radius:50%;background:rgba(255,255,255,.06)}
#p3y .n{width:46px;height:46px;border-radius:16px;background:rgba(255,255,255,.12);display:grid;place-items:center;flex:none;color:#d8f5df}#p3y .n svg{width:26px;height:26px}
#p3y b{display:block;font:700 16.5px Mukta,sans-serif}#p3y small{color:#cfe8d6;font-size:13px}#p3y em{margin-left:auto;font-style:normal;font-size:20px;color:#d8f5df}
#portal .hero{margin-top:6px}
#portal .hero .glass,#portal .pskp{background:#fffaf1!important;border:1px solid #efdcb2!important;box-shadow:0 4px 12px rgba(90,40,10,.06)!important;color:#2b1a12!important}
#portal .pskp h3,#portal .hero summary,#portal .hero button{color:#7a1520!important}
#portal .search{background:#fff!important;border:1px solid #e6cf9c!important;color:#2b1a12!important;border-radius:16px!important}
#portal .search input{color:#2b1a12!important}#portal .search input::placeholder{color:#9c8669!important}
#list .main{display:grid!important;grid-template-columns:1fr 1fr!important;gap:10px!important}
#list .tile{display:flex!important;flex-direction:row!important;align-items:center!important;gap:11px!important;text-align:left!important;background:#fffaf1!important;border:1px solid #efdcb2!important;border-radius:20px!important;padding:13px 12px!important;box-shadow:0 4px 12px rgba(90,40,10,.06)!important;color:#2b1a12!important;min-height:0!important}
#list .tile .ic{width:46px!important;height:46px!important;border-radius:50%!important;flex:none;display:grid!important;place-items:center;background:#fff!important;border:1.5px solid #d9ad3c!important;box-shadow:0 0 0 3px #fbf0d6!important;color:#7a1520;font-size:22px;margin:0!important}
#list .tile .ic svg{width:23px;height:23px}
#list .tile b{display:block;color:#2b1a12!important;font:700 15.5px/1.2 Mukta,sans-serif!important}#list .tile span span{color:#7a6550!important;font-size:12px!important}
#portal .sec{color:#7a1520!important}
#list .folder,#list .lnk{background:#fffaf1!important;border:1px solid #efdcb2!important;color:#2b1a12!important}#list .folder b,#list .lnk b{color:#2b1a12!important}#list .folder small,#list .lnk small{color:#7a6550!important}#list .chev{color:#7a1520!important}
#portal .foot,#empty{color:#a08b6e!important}
#p3n{position:fixed;left:12px;right:12px;bottom:calc(10px + env(safe-area-inset-bottom));z-index:50;height:66px;max-width:560px;margin:0 auto;border-radius:24px;background:rgba(42,6,9,.93);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);display:flex;justify-content:space-around;align-items:center;box-shadow:0 12px 30px rgba(42,6,9,.35);border:1px solid rgba(217,173,60,.35)}
#p3n a{display:flex;flex-direction:column;align-items:center;gap:3px;color:#d9c3a0;text-decoration:none;font:500 11px Mukta,sans-serif}
#p3n svg{width:22px;height:22px}#p3n a.on{color:#f3d27a}
#p3n .mid{width:58px;height:58px;margin-top:-30px;border-radius:50%;background:linear-gradient(145deg,#f3d27a,#d9ad3c);display:grid;place-items:center;box-shadow:0 8px 18px rgba(217,173,60,.5);border:3px solid #f4ecdd;color:#4a0c12}
#p3n .mid svg{width:28px;height:28px}
#portal[style*="none"]~#p3n,#lock[style*="flex"]~#p3n{display:none}
</style>'''
HTML = ('<div id="p3b"><nav id="p3q">'
  f'<a href="muhurat/"><span>{I["muhurat"]}</span>शुभ मुहूर्त</a>'
  f'<a href="kundli/"><span>{I["kundli"]}</span>कुंडली</a>'
  f'<a href="muhurat/?tab=panchang"><span>{I["panchang"]}</span>पंचांग</a>'
  f'<a href="muhurat/#yajman"><span>{I["yajman"]}</span>यजमान</a></nav>'
  '<p class="p3h">यजमान के फ़ॉर्म</p>'
  f'<a id="p3y" href="muhurat/#yajman"><span class="n">{I["yajman"]}</span><span><b>भेजें · भरा हुआ फ़ॉर्म खोलें</b><small>मुहूर्त में — फ़ॉर्म भेजें, लौटा संदेश कॉपी करके खोलें</small></span><em>›</em></a>'
  '</div>')
NAV = ('<nav id="p3n">'
  f'<a class="on" href="portal.html">{I["home"]}होम</a>'
  f'<a href="granthalaya/">{I["granth"]}ग्रंथालय</a>'
  f'<a class="mid" href="muhurat/" aria-label="शुभ मुहूर्त">{I["muhurat"]}</a>'
  f'<a href="muhurat/?tab=panchang">{I["panchang"]}पंचांग</a>'
  f'<a href="muhurat/#yajman">{I["yajman"]}यजमान</a></nav>')
JS = '''<script id="p3js">(function(){var I=''' + json.dumps(I, ensure_ascii=False) + ''';
function q(s){return document.querySelector(s)}
function setup(){var P=q('#portal');if(!P||q('#p3b'))return;
 var w=q('#portal>.top .acts a.btn'),o=q('#out');if(w)w.insertAdjacentHTML('afterbegin',I.web);if(o)o.insertAdjacentHTML('afterbegin',I.lock);
 var gk=q('#portal>.gk'),hero=q('#portal>.hero'),t=document.createElement('div');t.innerHTML=HTML;var b=t.firstChild;
 var gr=q('#portal .greet');(gk||q('#portal>.top')).insertAdjacentElement('afterend',b);
 var hs=document.createElement('p');hs.className='p3h';hs.textContent='आज का पञ्चाङ्ग';if(hero)hero.insertAdjacentElement('beforebegin',hs);if(gr&&hero)hs.insertAdjacentElement('beforebegin',gr);
 var nv=document.createElement('div');nv.innerHTML=NAV;document.body.appendChild(nv.firstChild);
 var s=q('#portal>.search'),L=q('#list');if(s&&L){b.parentNode.insertBefore(L,b.nextSibling);b.parentNode.insertBefore(s,L);s.style.marginTop='18px'}
 var sync=function(){var on=P.style.display==='block';q('#p3n').style.display=on?'flex':'none';document.body.classList.toggle('p3on',on)};sync();new MutationObserver(sync).observe(P,{attributes:true,attributeFilter:['style']})}
function icons(){document.querySelectorAll('#list .tile').forEach(function(a){var t=(a.dataset.s||'')+' '+a.getAttribute('href'),ic=a.querySelector('.ic');if(!ic||ic.dataset.p3)return;
 var k=/मिलान|milan/.test(t)?'milan':/दिवस|din-muhurat/.test(t)?'din':/मुहूर्त|muhurat/.test(t)?'muhurat':/कुंडली|kundli/.test(t)?'kundli':/नाम|namkaran/.test(t)?'naam':/ग्रंथ|granthalaya\\/$|granthalaya\\/?$/.test(t)?'granth':/वास्तु|vastu/.test(t)?'vastu':/पंचांग|panchang/.test(t)?'panchang':/यजमान|yajman/.test(t)?'yajman':'';
 if(k){ic.innerHTML=I[k];ic.dataset.p3=1}})}
var HTML=''' + json.dumps(HTML, ensure_ascii=False) + ''',NAV=''' + json.dumps(NAV, ensure_ascii=False) + ''';
function go(){setup();icons();var L=q('#list');if(L)new MutationObserver(icons).observe(L,{childList:true,subtree:true})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go()})();</script>'''
s = s.replace('</head>', '<!--p3-->' + CSS + '<!--/p3-->\n</head>', 1)
s = s.replace('</body>', '<!--p3-->' + JS + '<!--/p3-->\n</body>', 1)
open(p, 'w', encoding='utf-8').write(s)

# मुहूर्त पेज: ?tab=panchang से सीधे दैनिक पंचांग, #yajman से यजमान-डिब्बा
p = f'{G}/muhurat/muhurat.js'; m = open(p, encoding='utf-8').read()
m = re.sub(r'\n  /\*p3tab\*/.*?/\*/p3tab\*/', '', m, flags=re.S)
A = 'function showTab(id)'
assert m.count(A) == 1
i = m.index(A); j = m.index('\n  }', i) + 4
m = m[:j] + '\n  /*p3tab*/ if (/[?&]tab=panchang/.test(location.search)) setTimeout(() => showTab("tabPanchang"), 0); if (location.hash === "#yajman") setTimeout(() => { const y = document.getElementById("yfIn"); if (y) y.scrollIntoView({ block: "start" }); }, 400); /*/p3tab*/' + m[j:]
open(p, 'w', encoding='utf-8').write(m)
print('portal3 ok')
