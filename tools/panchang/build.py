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
 '<title>सङ्कल्प पञ्चाङ्ग · UK / India · Niyati</title>\n'
 '<link rel="manifest" href="manifest.webmanifest">\n'
 '<link rel="apple-touch-icon" href="icon-180.png">\n'
 '<meta name="apple-mobile-web-app-capable" content="yes">\n'
 '<meta name="mobile-web-app-capable" content="yes">\n'
 '<meta name="apple-mobile-web-app-title" content="संकल्प">\n'
 '<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">\n'
 '<meta name="theme-color" content="#4e100c">')
import re
head_top = re.sub(r'<title>(?!सङ्कल्प पञ्चाङ्ग)[^<]*</title>\n?', '', head_top)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skp, widget
WCODE = widget.JS
CSS = r"""<style>
:root{--bg:#fbf4e6;--mute:#7a6650;--saf:#c2570c;--line:#e3cfa9;--mar:#6e0d0d}
@media (prefers-color-scheme:dark){:root{--bg:#1a120c;--mute:#b9a589;--saf:#f0914a;--line:#5a4428;--mar:#ffb98a}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:#2b1d12;font-family:'Noto Serif Devanagari',serif;line-height:1.6;-webkit-text-size-adjust:100%}
.pw{max-width:640px;margin:0 auto;padding:14px 12px 26px}
.pw .skw{margin-top:6px}
.how{margin-top:18px;padding:13px 15px;border-radius:14px;border:1px dashed var(--saf);font-size:14.5px;color:var(--mute)}
.how b{color:var(--mar)}.how ol{margin:6px 0 0;padding-left:20px}
.fn{margin-top:12px;font-size:12px;color:var(--mute);text-align:center}
html.standalone .how:not(.wg){display:none}
.wbtn{all:unset;cursor:pointer;display:inline-block;margin:4px 0;padding:6px 14px;border-radius:999px;background:var(--saf);color:#fff;font:600 14px/1.3 Mukta,sans-serif}
.how small{display:block;margin-top:6px;font-size:12.5px}
</style>
"""
BODY = '\n<main class="pw">\n' + skp.block(auto_dark=True) + r"""
<div class="how wg"><b>📅 होम-स्क्रीन विजेट (Google Calendar जैसा) — iPhone</b>
<ol><li>App Store से मुफ़्त ऐप <b>Scriptable</b> इंस्टॉल करें।</li>
<li>यहाँ यह बटन दबाएँ: <button type="button" id="wcp" class="wbtn">विजेट-कोड कॉपी करें</button><br><small>कोड अंग्रेज़ी अक्षरों और \u0938 जैसे अंकों में दिखेगा — यह सही है; विजेट पर हिन्दी-संस्कृत ही दिखेगी। (दूसरा तरीका: <a href="sankalp-widget.js" download>कोड-फ़ाइल डाउनलोड करें</a> → Files में फ़ाइल खोलें → Share → <b>Scriptable</b>।)</small></li>
<li>Scriptable खोलें → ऊपर दाएँ <b>+</b> → खाली जगह पर टच करके <b>Paste</b> → ऊपर नाम “सङ्कल्प” रखें → <b>Done</b>.</li>
<li>होम-स्क्रीन पर खाली जगह को दबाकर रखें → ऊपर <b>Edit</b> / <b>+</b> → <b>Scriptable</b> खोजें → <b>बड़ा (Large)</b> विजेट चुनें → <b>Add Widget</b>.</li>
<li>नए विजेट को दबाकर रखें → <b>Edit Widget</b> → Script: <b>सङ्कल्प</b> चुनें। India के लिए <b>Parameter</b> में <b>in</b> लिखें (खाली = UK)।</li></ol>
<small>बड़े विजेट में पूरा अमान्त संकल्प, मध्यम में तिथि-नक्षत्र-राशि वाला छोटा संकल्प, छोटे में तिथि व नक्षत्र दिखते हैं। iPhone विजेट को लगभग हर 15–30 मिनट में अपने-आप ताज़ा करता है; विजेट दबाने पर यह पेज खुलता है।</small></div>
<div class="how"><b>📱 केवल आइकन (ऐप की तरह)</b>
<ol><li>iPhone: Safari में यह पेज → <b>Share</b> (□↑) → <b>Add to Home Screen</b> → Add.</li>
<li>Android: Chrome में ⋮ मेनू → <b>Add to Home screen</b>.</li>
<li>पहली बार खोलने पर पासवर्ड डालें; फिर हर बार उसी समय का संकल्प दिखेगा।</li></ol></div>
<script type="text/plain" id="wcode">""" + WCODE + r"""</script>
<p class="fn">गणना खगोलीय सूत्रों (लाहिरी अयनांश) से फ़ोन पर ही होती है — इंटरनेट न होने पर भी चलती है।</p>
</main>
"""
APP = r"""<script>document.getElementById('wcp').onclick=function(){var b=this,s=document.getElementById('wcode').textContent;var ok=function(){b.textContent='✓ कॉपी हो गया — अब Scriptable में Paste करें'};(navigator.clipboard?navigator.clipboard.writeText(s):Promise.reject()).then(ok,function(){var a=document.createElement('textarea');a.value=s;document.body.appendChild(a);a.select();try{document.execCommand('copy');ok()}catch(e){}a.remove()})};
if(matchMedia('(display-mode: standalone)').matches||navigator.standalone)document.documentElement.classList.add('standalone');
if('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js').catch(function(){});</script>
"""
html = head_top + CSS + nb_to_head + '</head>\n' + body_lock + '\n' + BODY + APP + tail
html = html.replace('<h1>ग्रंथालय · Granthalaya</h1>', '<h1>सङ्कल्प पञ्चाङ्ग</h1>')
open(f'{out}/index.html', 'w', encoding='utf-8').write(html)

json.dump({"name": "सङ्कल्प पञ्चाङ्ग · Niyati", "short_name": "संकल्प", "start_url": "./", "scope": "./",
 "display": "standalone", "background_color": "#fbf4e6", "theme_color": "#4e100c", "lang": "hi",
 "icons": [{"src": "icon-192.png", "sizes": "192x192", "type": "image/png"},
           {"src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"}]},
 open(f'{out}/manifest.webmanifest', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

open(f'{out}/sw.js', 'w').write("""// आज का पंचांग — network-first, offline fallback
const C='panchang-v2';
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(['./','icon-192.png'])).catch(()=>{}))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('panchang-')&&n!==C).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin||!u.pathname.includes('/aaj-ka-panchang/'))return;
 e.respondWith(fetch(e.request,{cache:'no-cache'}).then(r=>{if(r.ok){const cp=r.clone();caches.open(C).then(c=>c.put(e.request,cp))}return r}).catch(()=>caches.match(e.request).then(r=>r||caches.match('./'))))});
""")
open(f'{out}/sankalp-widget.js', 'w').write(WCODE + '\n')
for s in (180, 192, 512): shutil.copy(f'{ICON}/icon-{s}.png', out)
print('built', out, len(html))
