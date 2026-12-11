#!/usr/bin/env python3
"""Build granthalaya/shishu-sanskar/ — शिशु संस्कार विधि (दुग्धपान, निष्क्रमण, अन्नप्राशन,
कर्णवेध, वर्धापन) from श्रीनैमित्तिककर्मप्रकाश पूर्वार्ध pp.202-207, with a muhurat finder.
Usage: build.py <gh-pages worktree> <dev repo>"""
import sys, os, re, shutil, html as H
G, DEV = sys.argv[1], sys.argv[2]
sys.path.insert(0, DEV + '/tools/panchang'); import skp
src = open(f'{G}/granthalaya/nitya-tarpan-vidhi/index.html', encoding='utf-8').read()
out = f'{G}/granthalaya/shishu-sanskar'; os.makedirs(out, exist_ok=True)
head_top = src[:src.index('<style>\n:root')]
gvcss = re.search(r'<style id="gvcss">.*?</style>', src, re.S).group(0)
gvb = re.search(r'<section class="gvb".*?</section>', src, re.S).group(0)
nb_to_head = src[src.index('<!--nb-->'):src.index('</head>')]
b0 = src.index('<body>'); lk = src.index('document.getElementById("nLockF")', b0)
body_lock = src[b0:src.index('</script>', lk) + 9]
tail = src[src.index('<!--nf-->'):]
head_top = re.sub(r'<title>[^<]*</title>', '', head_top)
head_top = head_top.replace('<meta name="viewport" content="width=device-width, initial-scale=1">',
    '<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>शिशु संस्कार विधि · मुहूर्त सहित · Niyati</title>')

SUM = {
 'dolarohan': 'दोलारोहण (पालने में बिठाना) विधि का अंतिम अंश — कुलदेवता पूजन, शिशु को हल्दी-कुमकुम लगाकर स्नान, नए वस्त्र, पूर्व दिशा में सिर रखकर पालने में सुलाना और मंगल गीतों के साथ झुलाना।',
 'dugdhapan': 'जन्म से 21वें दिन, या जिस दिन जन्म-नक्षत्र फिर आए, कुलदेव व ब्राह्मणों का पूजन कर माता अपनी गोद में शिशु को (सिर दक्षिण या पूर्व की ओर) लिटाकर, धुले शंख में गाय का दूध भरकर पहली बार दुग्धपान कराए। आवश्यकता न हो तो यह विधि न करें।',
 'nishkraman-v': 'जन्म से तीसरे या चौथे मास में। शुक्ल पक्ष श्रेष्ठ; कृष्ण पक्ष में त्रयोदशी, चतुर्दशी, अमावस्या छोड़कर। चतुर्थी, नवमी, चतुर्दशी, द्वादशी छोड़कर तिथियाँ उत्तम। गुरु, शुक्र, बुध वार। नक्षत्र: अश्विनी, रोहिणी, मृगशिरा, पुष्य, उत्तरा फाल्गुनी, उत्तराषाढ़ा, उत्तरा भाद्रपद, हस्त, धनिष्ठा, श्रवण, रेवती, पुनर्वसु, अनुराधा। शिशु को पहली बार घर से बाहर ले जाकर सूर्यनारायण व तारों के दर्शन।',
 'nishkraman-p': 'पूर्वाह्न में माता-पिता व शिशु का मंगलस्नान, पूर्वाभिमुख आसन, आचमन-प्राणायाम, संकल्प; फिर गणपति पूजन, स्वस्ति-पुण्याहवाचन, मातृका, वसोर्धारा व नान्दीश्राद्ध। पुण्याहवाचन के उत्तर-संकल्प में “सविता प्रीयताम्”।',
 'anna-v': 'जन्म से छठे, आठवें या सातवें मास में। रिक्ता (चतुर्थी, नवमी, चतुर्दशी), क्षय तिथि, द्वादशी, अष्टमी छोड़कर तिथियाँ। शुक्र, गुरु, बुध, सोम वार। नक्षत्र: रेवती, पुनर्वसु, मृगशिरा, हस्त, अश्विनी, धनिष्ठा, रोहिणी, शतभिषा, उत्तरा फाल्गुनी, उत्तराषाढ़ा, उत्तरा भाद्रपद।',
 'anna-p': 'मंगलस्नान, संकल्प, गणपति पूजन आदि अंग-कर्म; स्थण्डिल पर “शुचि” नामक अग्नि की स्थापना, चरु; घी की 3 आहुतियाँ, चरु की 5, फिर घी की 9। माता की गोद में शिशु को छहों रस वाले पदार्थ व खीर मिलाकर, पिता दाहिने हाथ की अनामिका, मध्यमा व अँगूठे से “ॐ हन्त” कहकर खिलाए। फिर पुस्तक, शस्त्र आदि रखकर आजीविका-परीक्षा। पुत्री का संस्कार बिना मंत्र के। अंत में ब्राह्मण-भोजन का संकल्प।',
 'karna-v': 'सातवें, आठवें, दसवें या बारहवें मास में, अथवा तीसरे या पाँचवें वर्ष में। मास: कार्तिक, पौष, फाल्गुन, चैत्र। तिथि: द्वितीया, तृतीया, पंचमी, षष्ठी, सप्तमी, दशमी, द्वादशी, त्रयोदशी। वार: सोम, बुध, गुरु, शुक्र। नक्षत्र: उत्तरा फाल्गुनी, उत्तराषाढ़ा, उत्तरा भाद्रपद, हस्त, चित्रा, अश्विनी, धनिष्ठा, रेवती।',
 'karna-p': 'पूर्वाह्न में संकल्प व गणपति पूजन; माता श्वेत वस्त्र पहनकर पति के दाहिनी ओर, शिशु गोद में पूर्वाभिमुख। पिता दाहिने कान का “भद्रं कर्णेभिः…” और बाएँ कान का “वक्ष्यन्तीवेदा…” मंत्र से अभिमंत्रण करे। पुत्र का पहले दायाँ, पुत्री का पहले बायाँ कान बींधें। गुरु, ब्राह्मण व गौ को प्रसन्न कर उत्तर-संकल्प।',
 'vardhapan': 'जन्म से एक वर्ष तक हर मास जन्म-तिथि के दिन, फिर हर वर्ष वर्षगाँठ के दिन। बाल्यावस्था में पिता, बाद में स्वयं करे। (पूरी विधि पुस्तक के अगले पृष्ठों — २०८ से आगे — में है; वे पन्ने भेजने पर यहाँ जोड़ दी जाएगी।)',
}
SEC = [('dugdhapan','अथ दुग्धपानम्','दुग्धपान'),('nishkraman-v','अथ निष्क्रमणसंस्कारविचारः','निष्क्रमण · विचार'),
 ('nishkraman-p','अथ निष्क्रमणसंस्कारप्रयोगः','निष्क्रमण · प्रयोग'),('anna-v','अन्नप्राशनसंस्कारविचारः','अन्नप्राशन · विचार'),
 ('anna-p','अथान्नप्राशनप्रयोगः','अन्नप्राशन · प्रयोग'),('karna-v','अथ कर्णवेधसंस्कारविचारः','कर्णवेध · विचार'),
 ('karna-p','अथ कर्णवेधसंस्कारप्रयोगः','कर्णवेध · प्रयोग'),('vardhapan','अथ वर्धापनविधिः','वर्धापन')]

def inl(s):
    s = H.escape(s)
    return re.sub(r'\*\*(.+?)\*\*', r'<b class="sk">\1</b>', s)
text = ''.join(open(f'{DEV}/granth-src/shishu-sanskar/text{i}.md', encoding='utf-8').read() for i in (1, 2, 3))
body = []; open_sec = False
def close():
    global open_sec
    if open_sec: body.append('</section>'); open_sec = False
for line in text.splitlines():
    line = line.strip()
    if not line or line.startswith('<!--'): continue
    if line == '@p202-cont':
        close(); body.append(f'<section class="vs" id="dolarohan"><h2>दोलारोहण <small>(पिछली विधि का शेष अंश · पृ. २०२)</small></h2><div class="hs"><b>सार:</b> {SUM["dolarohan"]}</div>'); open_sec = True; continue
    if line.startswith('# '):
        t = line[2:].strip(); key = next(k for k, s, _ in SEC if s in t)
        close(); body.append(f'<section class="vs" id="{key}"><h2>{H.escape(t)}</h2><div class="hs"><b>सार:</b> {SUM[key]}</div>'); open_sec = True; continue
    if line.startswith('> '): body.append(f'<p class="mt">{inl(line[2:])}</p>'); continue
    if re.fullmatch(r'\*\*॥.*॥\*\*', line): body.append(f'<p class="iti">{H.escape(line.strip("*"))}</p>'); continue
    body.append(f'<p class="gu">{inl(line)}</p>')
close()
chips = ''.join(f'<a href="#{k}">{n}</a>' for k, _, n in SEC)

CSS = r'''<style>
:root{--bg:#fbf4e6;--card:#fffdf8;--ink:#2b1d12;--mute:#7a6650;--saf:#c2570c;--line:#e8d6b8;--mantra:#fff3dc;--mar:#6e0d0d;--fs:18px}
@media (prefers-color-scheme:dark){:root{--bg:#1c140d;--card:#271c12;--ink:#f3e6d2;--mute:#b9a589;--saf:#f0914a;--line:#4a3820;--mantra:#33240f;--mar:#ffb98a}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:'Noto Serif Devanagari','Noto Sans Gujarati',serif;font-size:var(--fs);line-height:1.85}
.wrap{max-width:780px;margin:0 auto;padding:0 14px 30px}
header.hd{text-align:center;padding:18px 10px 6px}
header.hd h1{margin:0;color:var(--saf);font-size:1.7em;line-height:1.3}
header.hd p{margin:4px 0;color:var(--mute);font-size:.82em}
.chips{position:sticky;top:0;z-index:5;display:flex;gap:6px;overflow-x:auto;padding:8px 14px;margin:6px -14px 0;background:var(--bg);border-bottom:1px solid var(--line);scrollbar-width:none}
.chips::-webkit-scrollbar{display:none}
.chips a{flex:none;padding:5px 12px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink);text-decoration:none;font:500 14px/1.5 Mukta,sans-serif}
.chips a.mu{background:var(--mar);border-color:var(--mar);color:#fff3dc}
@media (prefers-color-scheme:dark){.chips a.mu{color:#2c0705}}
h2{color:var(--mar);text-align:center;font-size:1.25em;margin:28px 0 8px;line-height:1.4}
h2 small{display:block;font-size:.62em;color:var(--mute);font-weight:500}
.vs{scroll-margin-top:56px}
.hs{background:var(--card);border-left:4px solid var(--saf);border-radius:10px;padding:10px 14px;font-size:.9em;margin:0 0 12px}
.hs b{color:var(--saf)}
p.gu{margin:.5em 0;text-align:left;overflow-wrap:anywhere}
.vs,.mbox{min-width:0;max-width:100%}
p.mt{overflow-wrap:anywhere;background:var(--mantra);border-radius:10px;padding:10px 14px;margin:.6em 0;font-weight:600;color:var(--mar);line-height:1.9}
p.iti{text-align:center;color:var(--saf);font-weight:600;margin:14px 0}
b.sk{color:var(--mar)}
.mbox{background:var(--card);border:1.5px solid var(--line);border-radius:16px;padding:14px 15px;margin-top:14px;scroll-margin-top:56px}
.mbox h2{margin-top:4px}
.mf{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.mf label{display:flex;flex-direction:column;font:600 13px/1.4 Mukta,sans-serif;color:var(--mute)}
.mf .full{grid-column:1/-1}
.mf input,.mf select{margin-top:3px;font:500 16px/1.3 Mukta,sans-serif;padding:9px 10px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--ink);width:100%}
.mgo{all:unset;cursor:pointer;display:block;text-align:center;margin-top:12px;padding:11px;border-radius:12px;background:var(--mar);color:#fff3dc;font:700 16px/1.3 Mukta,sans-serif}
@media (prefers-color-scheme:dark){.mgo{color:#2c0705}}
.mr{margin-top:12px}
.mr .kal{font-size:.86em;color:var(--mute);background:var(--bg);border-radius:10px;padding:8px 12px}
.mr .d{border-top:1px solid var(--line);padding:9px 2px}
.mr .d b{color:var(--mar)}.mr .d .w{display:block;font:600 14.5px/1.6 Mukta,sans-serif;color:var(--saf)}
.mr .d small{color:var(--mute);font-size:.8em}
.mr .none{color:var(--mute);font-size:.9em;padding:8px 0}
.note{font-size:.78em;color:var(--mute);margin-top:10px}
@media (max-width:420px){.mf{grid-template-columns:1fr}}
@media print{.chips,.mbox{display:none}}
</style>
'''

MU = r'''
<section class="mbox" id="muhurat">
<h2>शुभ मुहूर्त खोजें <small>श्रीनैमित्तिककर्मप्रकाश के नियमों अनुसार</small></h2>
<div class="mf">
<label class="full">संस्कार<select id="mT">
<option value="dugdhapan">दुग्धपान — 21वाँ दिन / जन्म-नक्षत्र</option>
<option value="nishkraman">निष्क्रमण — तीसरा या चौथा मास</option>
<option value="annaprashan" selected>अन्नप्राशन — छठा, सातवाँ या आठवाँ मास</option>
<option value="karnavedh">कर्णवेध — 7, 8, 10, 12वाँ मास या 3, 5वाँ वर्ष</option>
<option value="vardhapan">वर्धापन — जन्म-तिथि (मासिक / वार्षिक)</option></select></label>
<label>जन्म तारीख<input type="date" id="mD"></label>
<label>जन्म समय (वैकल्पिक)<input type="time" id="mTm"></label>
<label class="full">स्थान<select id="mL"></select></label>
</div>
<button type="button" class="mgo" id="mGo">मुहूर्त दिखाएँ</button>
<div class="mr" id="mR" aria-live="polite"></div>
<p class="note">गणना खगोलीय सूत्रों (लाहिरी अयनांश) से होती है। तिथि, वार, नक्षत्र ग्रंथ के अनुसार; साथ में अशुभ योग, भद्रा व राहुकाल भी टाले गए हैं। समय स्थानीय घड़ी के अनुसार। अंतिम निर्णय से पहले आचार्य से मिला लें।</p>
</section>
'''

APP = r'''<script src="../../namkaran/lib/astro.js?v=20261211a"></script>
<script src="../../namkaran/lib/muhurta.js?v=20261211b"></script>
<script>
(function(){
var M=window.Muhurta,A=window.Astro,$=function(i){return document.getElementById(i)};
var TN=["प्रतिपदा","द्वितीया","तृतीया","चतुर्थी","पंचमी","षष्ठी","सप्तमी","अष्टमी","नवमी","दशमी","एकादशी","द्वादशी","त्रयोदशी","चतुर्दशी","पूर्णिमा"];
var NAK=["अश्विनी","भरणी","कृत्तिका","रोहिणी","मृगशिरा","आर्द्रा","पुनर्वसु","पुष्य","आश्लेषा","मघा","पूर्वा फाल्गुनी","उत्तरा फाल्गुनी","हस्त","चित्रा","स्वाती","विशाखा","अनुराधा","ज्येष्ठा","मूल","पूर्वाषाढ़ा","उत्तराषाढ़ा","श्रवण","धनिष्ठा","शतभिषा","पूर्वा भाद्रपद","उत्तरा भाद्रपद","रेवती"];
var MASA=["चैत्र","वैशाख","ज्येष्ठ","आषाढ़","श्रावण","भाद्रपद","आश्विन","कार्तिक","मार्गशीर्ष","पौष","माघ","फाल्गुन"];
function tname(t){if(t===30)return 'अमावस्या';return (t>15?'कृष्ण ':'शुक्ल ')+TN[(t-1)%15]}
var LOC=[["लंदन",51.5072,-0.1276,"Europe/London"],["लेस्टर",52.6369,-1.1398,"Europe/London"],["बर्मिंघम",52.4862,-1.8904,"Europe/London"],["मैनचेस्टर",53.4808,-2.2426,"Europe/London"],["एडिनबरा",55.9533,-3.1883,"Europe/London"],["ग्लासगो",55.8642,-4.2518,"Europe/London"],
 ["अहमदाबाद",23.0225,72.5714,"Asia/Kolkata"],["वडोदरा",22.3072,73.1812,"Asia/Kolkata"],["सूरत",21.1702,72.8311,"Asia/Kolkata"],["राजकोट",22.3039,70.8022,"Asia/Kolkata"],["मुंबई",19.076,72.8777,"Asia/Kolkata"],["दिल्ली",28.6139,77.209,"Asia/Kolkata"]];
LOC.forEach(function(l,i){var o=document.createElement('option');o.value=i;o.textContent=l[0]+(l[3]==='Europe/London'?' (UK)':' (भारत)');$('mL').appendChild(o)});
try{var sv=JSON.parse(localStorage.getItem('shishu_mu')||'{}');if(sv.d)$('mD').value=sv.d;if(sv.tm)$('mTm').value=sv.tm;if(sv.l!=null)$('mL').value=sv.l;if(sv.t)$('mT').value=sv.t}catch(e){}
var base=function(id){return M.TYPES.filter(function(t){return t.id===id})[0]};
// ग्रंथ (श्रीनैमित्तिककर्मप्रकाश) के नियम
var R={
 nishkraman:{T:Object.assign({},base('nishkraman'),{nak:[0,3,4,6,7,11,12,16,20,21,22,25,26],ts:[1,2,3,5,6,7,8,10,11,13,15],tk:[1,2,3,5,6,7,8,10,11],vg:[3,4,5],vm:[]}),r:[[60,121]],txt:'जन्म से तीसरा या चौथा मास'},
 annaprashan:{T:base('annaprashan'),r:[[150,241]],txt:'जन्म से छठा, सातवाँ या आठवाँ मास'},
 karnavedh:{T:Object.assign({},base('karnavedh'),{nak:[0,11,12,13,20,22,25,26],ts:[2,3,5,6,7,10,12,13],tk:[2,3,5,6,7,10,12,13],vg:[1,3,4,5],vm:[],mu:[0,7,9,11],mm:[],kh:0,ch:0,adh:0,ast:0}),r:[[180,241],[270,301],[330,361],[730,1095],[1460,1825]],txt:'सातवाँ, आठवाँ, दसवाँ या बारहवाँ मास, अथवा तीसरा या पाँचवाँ वर्ष; मास: कार्तिक, पौष, फाल्गुन, चैत्र'}
};
var DAY=864e5;
function dOf(a){return Date.UTC(a[0],a[1]-1,a[2])}
function arr(ms){var d=new Date(ms);return [d.getUTCFullYear(),d.getUTCMonth()+1,d.getUTCDate()]}
function today(){var o={};new Intl.DateTimeFormat('en-GB',{timeZone:LOC[+$('mL').value][3],year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(new Date()).forEach(function(p){o[p.type]=p.value});return Date.UTC(+o.year,o.month-1,+o.day)}
function hiD(ms){return new Intl.DateTimeFormat('hi-IN',{timeZone:'UTC',weekday:'long',day:'numeric',month:'long',year:'numeric'}).format(new Date(ms))}
function tm(jd,z){return new Intl.DateTimeFormat('en-GB',{timeZone:z,hourCycle:'h23',hour:'2-digit',minute:'2-digit'}).format(new Date((jd-2440587.5)*DAY))}
function loc(){var l=LOC[+$('mL').value];return {name:l[0],lat:l[1],lon:l[2],zone:l[3]}}
function di(ms,L){var a=arr(ms);return M.dayInfo(a[0],a[1],a[2],L)}
var busy=0;
function scan(ranges,fn,max,done){var L=loc(),i=0,ms=ranges.length?ranges[0][0]:0,found=0;
 (function step(){var t0=Date.now();
  while(i<ranges.length&&Date.now()-t0<40){if(ms>ranges[i][1]){i++;if(i<ranges.length)ms=ranges[i][0];continue}
   var d=di(ms,L);if(d&&fn(d,ms,L))found++;ms+=DAY;if(found>=max){i=ranges.length;break}}
  if(i<ranges.length)setTimeout(step,0);else done(found)})()}
function birthJd(){var dv=$('mD').value,tv=$('mTm').value;if(!dv||!tv)return null;var p=dv.split('-').map(Number),q=tv.split(':').map(Number),L=loc();
 var off=A.tzOffsetMinutes(Date.UTC(p[0],p[1]-1,p[2],q[0],q[1]),L.zone);return (Date.UTC(p[0],p[1]-1,p[2],q[0],q[1])-off*60000)/DAY+2440587.5}
function birthNk(){var jd=birthJd();if(jd==null)return null;var s=A.siderealPositionsAt(jd);return Math.floor(s.Moon/(360/27))}
function birthT(){var jd=birthJd(),s;if(jd==null){var b=di(dOf($('mD').value.split('-').map(Number)),loc());return b?b.samples[0].t:null}s=A.siderealPositionsAt(jd);return Math.floor((((s.Moon-s.Sun)%360+360)%360)/12)+1}
$('mGo').onclick=function(){
 if(busy)return;var dv=$('mD').value,T=$('mT').value,out=$('mR');
 if(!dv){out.innerHTML='<p class="none">कृपया जन्म तारीख भरें।</p>';return}
 try{localStorage.setItem('shishu_mu',JSON.stringify({d:dv,tm:$('mTm').value,l:$('mL').value,t:T}))}catch(e){}
 var b=dOf(dv.split('-').map(Number)),now=today(),L=loc(),rows=[],head='';
 busy=1;out.innerHTML='<p class="none">गणना हो रही है…</p>';
 var fin=function(){busy=0;out.innerHTML=head+(rows.length?rows.join(''):'<p class="none">इस अवधि में ग्रंथ के नियमों से कोई शुभ समय नहीं मिला।</p>')};
 if(T==='dugdhapan'){
  var d21=b+20*DAY;head='<div class="kal"><b>दुग्धपान:</b> जन्म से 21वाँ दिन — <b>'+hiD(d21)+'</b>'+(d21<now?' (बीत चुका)':'')+'</div>';
  var nk=birthNk();if(nk==null){head+='<p class="none">जन्म-नक्षत्र वाले दिन देखने के लिए जन्म समय भी भरें।</p>';busy=0;out.innerHTML=head;return}
  head+='<div class="kal">जन्म-नक्षत्र: <b>'+NAK[nk]+'</b> — यह नक्षत्र जिन दिनों सूर्योदय पर है (जन्म से 60 दिन तक):</div>';
  if(now>b+60*DAY){head+='<p class="none">जन्म से 60 दिन बीत चुके हैं — दुग्धपान का काल निकल गया।</p>';busy=0;out.innerHTML=head;return}
  scan([[Math.max(b+DAY,now),b+60*DAY]],function(d,ms){if(d.samples[0].nk!==nk)return false;rows.push('<div class="d"><b>'+hiD(ms)+'</b><span class="w">सूर्योदय '+tm(d.rise,L.zone)+' · '+NAK[nk]+'</span><small>'+tname(d.samples[0].t)+'</small></div>');return true},6,fin);return}
 if(T==='vardhapan'){
  var bt=birthT();if(bt==null){busy=0;out.innerHTML='<p class="none">गणना नहीं हो सकी।</p>';return}
  var age=(now-b)/DAY;
  head='<div class="kal">जन्म-तिथि: <b>'+tname(bt)+'</b>'+($('mTm').value?'':' <small>(जन्म समय न होने से जन्म-दिन के सूर्योदय की तिथि ली गई)</small>')+'<br>'+(age<365?'प्रथम वर्ष: हर मास जन्म-तिथि के दिन वर्धापन — आगे के दिन:':'प्रतिवर्ष वर्षगाँठ पर वर्धापन — आगे के जन्म-तिथि वाले दिन (जन्म-मास वाला दिन वर्षगाँठ है):')+'</div>';
  var bm=null;try{var bd=di(b,L);bm=bd?M.lunarMonth(bd.rise).idx:null}catch(e){}
  var last=-1e15;scan([[Math.max(now,b+DAY),now+400*DAY]],function(d,ms){var hit=d.samples[0].t===bt||(d.flags.kshaya||[]).indexOf(bt)>=0;if(!hit||ms-last<=DAY*1.5){if(hit)last=ms;return false}last=ms;var lm=M.lunarMonth(d.rise).idx,yr=(age>=330&&lm===bm);
   rows.push('<div class="d"><b>'+hiD(ms)+'</b><span class="w">'+tname(bt)+' · '+MASA[lm]+' मास'+(yr?' · 🎉 वर्षगाँठ':'')+'</span><small>सूर्योदय '+tm(d.rise,L.zone)+'</small></div>');return true},age<365?12:13,fin);return}
 var X=R[T];var rs=X.r.map(function(r){return [Math.max(b+r[0]*DAY,now),Math.min(b+r[1]*DAY,now+400*DAY)]}).filter(function(r){return r[1]>=r[0]});
 head='<div class="kal"><b>शास्त्रीय काल:</b> '+X.txt+'<br>'+X.r.map(function(r){return '📅 '+hiD(b+r[0]*DAY)+' — '+hiD(b+r[1]*DAY)}).join('<br>')+'</div>';
 if(!rs.length){head+='<p class="none">शास्त्रीय काल बीत चुका है। कुल-परम्परा अनुसार आगे के शुभ दिन नीचे हैं (आज से 6 मास):</p>';rs=[[now,now+180*DAY]]}
 scan(rs,function(d,ms){var r=M.evalDay(X.T,d);if(!r)return false;
  rows.push('<div class="d"><b>'+hiD(ms)+'</b>'+r.wins.map(function(w){var s=d.samples.filter(function(x){return x.jd>=w.start})[0]||d.samples[0];return '<span class="w">⏰ '+tm(w.start,L.zone)+' – '+tm(w.end,L.zone)+'</span><small>'+tname(w.t)+' · '+NAK[w.nk]+' नक्षत्र</small>'}).join('')+'</div>');return true},15,fin);
};
})();
</script>
'''

hdr = f'''<header class="hd"><h1>शिशु संस्कार विधि</h1><p>दुग्धपान · निष्क्रमण · अन्नप्राशन · कर्णवेध · वर्धापन — मुहूर्त सहित</p><p>आधार: श्रीनैमित्तिककर्मप्रकाश — पूर्वार्ध (पृ. २०२–२०७)</p></header>'''
BODY = ('\n<main class="wrap">\n' + gvb + hdr + f'<nav class="chips"><a class="mu" href="#muhurat">मुहूर्त</a><a href="#sankalp">संकल्प पञ्चाङ्ग</a>{chips}</nav>' + MU +
        '<section class="vs" id="sankalp"><h2>आज का सङ्कल्प पञ्चाङ्ग <small>संकल्प में “अमुक” के स्थान पर यह बोलें</small></h2>' + skp.block() + '</section>' +
        '\n'.join(body) + '\n</main>\n')
page = head_top + CSS + gvcss + nb_to_head + '</head>\n' + body_lock + BODY + APP + tail
page = page.replace('<h1>ग्रंथालय · Granthalaya</h1>', '<h1>शिशु संस्कार विधि</h1>', 1)
open(f'{out}/index.html', 'w', encoding='utf-8').write(page)
shutil.copy(f'{G}/granthalaya/nitya-tarpan-vidhi/guruji-cutout.webp', out)
print('built', len(page))
