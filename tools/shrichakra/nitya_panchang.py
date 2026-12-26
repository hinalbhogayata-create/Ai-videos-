"""श्रीविद्या नित्यकर्म पद्धति → सन्ध्योपासनम् → २. प्राणायामः : विनियोग के बाद, प्राणायाम-विधि से पहले
छोटा "नित्य पञ्चाङ्ग" बॉक्स (मास, पक्ष, तिथि, वार, नक्षत्र, योग, करण) — अपने-आप आज के अनुसार (UK/भारत)।
गणना tools/panchang/pk.js (पोर्टल वाला वही इंजन)। मूल पाठ में कुछ नहीं बदलता। Idempotent.
Usage: nitya_panchang.py <gh-pages worktree>"""
import os, re, sys
G = sys.argv[1]
PK = open(os.path.join(os.path.dirname(__file__), '..', 'panchang', 'pk.js'), encoding='utf-8').read()
BOX = '''<!--npk--><style>
.npk{margin:12px 0 14px;border:1.5px solid #d9ad3c;border-radius:14px;background:linear-gradient(180deg,#fffaf0,#fff4dc);padding:10px 14px 12px;font-family:Mukta,'Noto Serif Devanagari',system-ui,sans-serif;color:#3a2410;box-shadow:0 2px 8px rgba(120,60,0,.06)}
.npk .nh{display:flex;align-items:center;justify-content:space-between;gap:8px;border-bottom:1px dashed #e3c98f;padding-bottom:6px;margin-bottom:6px}
.npk .nh b{font:400 17px "Yatra One","Tiro Devanagari Sanskrit",serif;color:#8e1d29}
.npk .nt{display:inline-flex;border:1px solid #e3c98f;border-radius:999px;padding:2px;background:#fff}
.npk .nt button{all:unset;cursor:pointer;font:600 12px/1 Mukta,sans-serif;padding:4px 10px;border-radius:999px;color:#7a6650;-webkit-tap-highlight-color:transparent}
.npk .nt button[aria-pressed=true]{background:#c2570c;color:#fff}
.npk dl{display:grid;grid-template-columns:auto 1fr;gap:3px 14px;margin:0;font-size:16px;line-height:1.45}
.npk dt{color:#7a6650;font-weight:500}.npk dd{margin:0;font-weight:600;color:#2b1d12}.npk dd small{font-weight:400;color:#7a6650;font-size:.82em}
</style><div class="npk" data-npk="1"><div class="nh"><b>॥ नित्य पञ्चाङ्ग ॥</b><span class="nt"><button type="button" data-l="uk">🇬🇧 UK</button><button type="button" data-l="in">🇮🇳 भारत</button></span></div><dl></dl></div><!--/npk-->'''
JS = '''<!--npkjs--><script>
if(!window.PK)''' + PK + '''
(function(){var P=window.PK,L={uk:{tz:'Europe/London',lat:51.5072,lon:-0.1276},in:{tz:'Asia/Kolkata',lat:23.1765,lon:75.7885}};
function cur(){try{return localStorage.getItem('skp_loc')==='in'?'in':'uk'}catch(e){return 'uk'}}
function civ(ms,tz){var o={};new Intl.DateTimeFormat('en-GB',{timeZone:tz,hourCycle:'h23',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit'}).formatToParts(new Date(ms)).forEach(function(p){o[p.type]=p.value});return o}
function hm(ms,tz){if(!ms)return '';var o=civ(ms,tz);return ' <small>'+o.hour+':'+o.minute+' तक</small>'}
function draw(){var k=cur(),l=L[k],now=Date.now(),o=civ(now,l.tz),c;try{c=P.compute(now,{y:+o.year,m:+o.month,d:+o.day},l.lat,l.lon)}catch(e){return}
 var ad=c.adhik?'अधिक ':'',h='<dt>मास</dt><dd>'+ad+c.masa+' <small>(अमान्त) · '+ad+c.pmasa+' (पूर्णिमान्त)</small></dd>'
 +'<dt>पक्ष</dt><dd>'+(c.paksha?'कृष्ण':'शुक्ल')+' पक्ष</dd>'
 +'<dt>तिथि</dt><dd>'+c.tithi+hm(c.tEnd,l.tz)+'</dd>'
 +'<dt>वार</dt><dd>'+c.vaarN+'</dd>'
 +'<dt>नक्षत्र</dt><dd>'+c.naks+hm(c.nEnd,l.tz)+'</dd>'
 +'<dt>योग</dt><dd>'+c.yoga+hm(c.yEnd,l.tz)+'</dd>'
 +'<dt>करण</dt><dd>'+(Math.floor((((c.mS-c.sS)%360+360)%360)/6)%2?c.kar2+hm(c.tEnd,l.tz):c.kar1+' <small>· फिर '+c.kar2+'</small>')+'</dd>';
 document.querySelectorAll('.npk').forEach(function(b){b.querySelector('dl').innerHTML=h;b.querySelectorAll('.nt button').forEach(function(x){x.setAttribute('aria-pressed',x.dataset.l===k?'true':'false')})})}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.npk .nt button');if(!b)return;try{localStorage.setItem('skp_loc',b.dataset.l)}catch(x){}draw()});
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',draw);else draw();setInterval(draw,60000)})();
</script><!--/npkjs-->'''
VIN = 'सर्वेषां प्राणायामे विनियोगः ॥</p>'
for f in ('shrichakra-nityarchan', 'shrichakra-anukramanika'):
    p = f'{G}/granthalaya/{f}/index.html'
    s = open(p, encoding='utf-8').read()
    s = re.sub(r'<!--npk-->.*?<!--/npk-->', '', s, flags=re.S)
    s = re.sub(r'\n?<!--npkjs-->.*?<!--/npkjs-->', '', s, flags=re.S)
    i = s.index('id="sandhya-1"'); j = s.index('id="sandhya-2"')
    k = s.index(VIN, i); assert k < j, f
    k += len(VIN)
    s = s[:k] + BOX + s[k:]
    s = s.replace('</body>', JS + '\n</body>', 1)
    open(p, 'w', encoding='utf-8').write(s)
print('nitya panchang ok')
