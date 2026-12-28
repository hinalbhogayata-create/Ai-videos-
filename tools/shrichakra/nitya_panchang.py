"""श्रीविद्या नित्यकर्म पद्धति → सन्ध्योपासनम् : १. अभिषेचन (विनियोग व विधि) के नीचे, २. प्राणायामः से ऊपर
छोटा "नित्य पञ्चाङ्ग" बॉक्स (अमान्त मास, पक्ष, तिथि, वार, नक्षत्र, योग, करण — एक पंक्ति) — अपने-आप आज के अनुसार (UK/भारत)।
गणना tools/panchang/pk.js (पोर्टल वाला वही इंजन)। मूल पाठ में कुछ नहीं बदलता। Idempotent.
Usage: nitya_panchang.py <gh-pages worktree>"""
import os, re, sys
G = sys.argv[1]
PK = open(os.path.join(os.path.dirname(__file__), '..', 'panchang', 'pk.js'), encoding='utf-8').read()
BOX = '''<!--npk--><style>
.npk{margin:12px 0 14px;border:1.5px solid #d9ad3c;border-radius:12px;background:linear-gradient(180deg,#fffaf0,#fff4dc);padding:8px 12px;font-family:Mukta,'Noto Serif Devanagari',system-ui,sans-serif;color:#2b1d12;box-shadow:0 2px 8px rgba(120,60,0,.06);cursor:pointer;-webkit-tap-highlight-color:transparent}
.npk .nl{white-space:nowrap;overflow:hidden;font-size:16px;line-height:1.5;font-weight:600;text-align:center}
.npk .nl i{font-style:normal;color:#c2a060;font-weight:400;padding:0 .18em}
.npk .nl u{text-decoration:none;font:700 .72em/1 Mukta,sans-serif;color:#fff;background:#c2570c;border-radius:5px;padding:2px 5px;margin-right:.45em;vertical-align:.12em}
</style><div class="npk" data-npk="1" title="आज की तारीख (सूर्योदय अनुसार): मास · पक्ष · तिथि · वार · नक्षत्र · योग · करण (दबाएँ: UK / भारत)"><div class="nl"></div></div><!--/npk-->'''
JS = '''<!--npkjs--><script>
if(!window.PK)''' + PK + '''
(function(){var P=window.PK,L={uk:{tz:'Europe/London',lat:51.5072,lon:-0.1276},in:{tz:'Asia/Kolkata',lat:23.1765,lon:75.7885}};
function cur(){try{return localStorage.getItem('skp_loc')==='in'?'in':'uk'}catch(e){return 'uk'}}
function civ(ms,tz){var o={};new Intl.DateTimeFormat('en-GB',{timeZone:tz,hourCycle:'h23',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit'}).formatToParts(new Date(ms)).forEach(function(p){o[p.type]=p.value});return o}
function hm(ms,tz){if(!ms)return '';var o=civ(ms,tz);return ' <small>'+o.hour+':'+o.minute+' तक</small>'}
function draw(){var k=cur(),l=L[k],now=Date.now(),o=civ(now,l.tz),c;try{var cv={y:+o.year,m:+o.month,d:+o.day};c=P.compute(now,cv,l.lat,l.lon);if(c.rise)c=P.compute(c.rise+60000,cv,l.lat,l.lon)}catch(e){return}
 /* दिन (स्थानीय तारीख) के सूर्योदय के अनुसार — मध्यरात्रि पर बदलता है, पूरे दिन स्थिर (उदया तिथि) */
 var ad=c.adhik?'अधिक ':'',kc=Math.floor((((c.mS-c.sS)%360+360)%360)/6)%2?c.kar2:c.kar1,d='<i>·</i>',
 h='<u>'+(k==='in'?'भारत':'UK')+'</u>'+ad+c.masa+d+(c.paksha?'कृष्ण':'शुक्ल')+d+c.tithi+d+c.vaarN+d+c.naks+d+c.yoga+d+kc;
 document.querySelectorAll('.npk .nl').forEach(function(n){n.innerHTML=h;fit(n)})}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.npk');if(!b)return;try{localStorage.setItem('skp_loc',cur()==='in'?'uk':'in')}catch(x){}draw()});
function fit(n){if(!n.clientWidth)return;var f=16;n.style.fontSize=f+'px';while(n.scrollWidth>n.clientWidth&&f>10){f-=.5;n.style.fontSize=f+'px'}}
if(window.ResizeObserver){var ro=new ResizeObserver(function(es){es.forEach(function(e){fit(e.target)})});var obs=function(){document.querySelectorAll('.npk .nl').forEach(function(n){ro.observe(n)})};if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',obs);else obs()}
window.addEventListener('resize',function(){document.querySelectorAll('.npk .nl').forEach(fit)});
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',draw);else draw();setInterval(draw,60000);document.addEventListener('visibilitychange',function(){if(!document.hidden)draw()});window.addEventListener('pageshow',draw);window.addEventListener('focus',draw)})();
</script><!--/npkjs-->'''
for f in ('shrichakra-nityarchan', 'shrichakra-anukramanika'):
    p = f'{G}/granthalaya/{f}/index.html'
    s = open(p, encoding='utf-8').read()
    s = re.sub(r'<!--npk-->.*?<!--/npk-->', '', s, flags=re.S)
    s = re.sub(r'\n?<!--npkjs-->.*?<!--/npkjs-->', '', s, flags=re.S)
    # पहले चरण (अभिषेचन) के विनियोग व विधि के नीचे, "२. प्राणायामः" शीर्षक से ठीक ऊपर
    i0 = s.index('id="sandhya-0"'); i = s.index('id="sandhya-1"')
    t = s.rfind('<', 0, i)
    if s.startswith('<div class="step"', t):
        k = s.rfind('</div>', i0, t); assert s[k+6:t].strip() == '', f
    else:
        k = t
    s = s[:k] + BOX + s[k:]
    s = s.replace('</body>', JS + '\n</body>', 1)
    open(p, 'w', encoding='utf-8').write(s)
print('nitya panchang ok')
