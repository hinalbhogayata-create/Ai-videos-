# usage: python3 tools/offline/gen_sw.py <gh-pages folder>
# Generates /sw.js (one service worker for the whole Pandit portal + Granthalaya) and
# makes every portal page register it, so all granths open without internet after one online visit.
import hashlib, json, os, re, sys, glob

S = sys.argv[1]
ROOTS = ['granthalaya', 'kundli', 'namkaran', 'muhurat']
EXTRA = ['portal.html', 'images/acharya-portal.webp', 'portal.webmanifest', 'images/app/icon-192.png', 'images/app/icon-512.png', 'images/app/icon-maskable-512.png', 'images/app/apple-touch-icon.png', 'index.html', 'images/favicon.png', 'images/niyati-brand.webp', 'images/mandala.svg']
SKIP_EXT = {'.md', '.txt'}
SKIP = {'granthalaya/version.json'}

# ---------- पोर्टल को होम-स्क्रीन ऐप (PWA) बनाना ----------
import shutil
APPSRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'app')
os.makedirs(os.path.join(S, 'images/app'), exist_ok=True)
for f in os.listdir(APPSRC):
    shutil.copyfile(os.path.join(APPSRC, f), os.path.join(S, 'images/app', f))
json.dump({"name": "नियति पंडित पोर्टल · Niyati Pandit Portal", "short_name": "नियति पोर्टल", "id": "/portal.html",
           "start_url": "/portal.html", "scope": "/", "display": "standalone", "orientation": "portrait",
           "background_color": "#fbf5ea", "theme_color": "#5c0f12", "lang": "hi",
           "description": "ग्रंथालय, संस्कार, मुहूर्त व कुंडली — बिना नेट भी",
           "icons": [{"src": "/images/app/icon-192.png", "sizes": "192x192", "type": "image/png"},
                     {"src": "/images/app/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
                     {"src": "/images/app/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]},
          open(os.path.join(S, 'portal.webmanifest'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
PWAHEAD = ('<!--pwa--><link rel="manifest" href="/portal.webmanifest"><link rel="apple-touch-icon" href="/images/app/apple-touch-icon.png">'
           '<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes">'
           '<meta name="apple-mobile-web-app-title" content="नियति पोर्टल"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><!--/pwa-->')
HINT = ('<!--pwahint--><script>(function(){var sa=window.navigator.standalone||matchMedia("(display-mode: standalone)").matches;if(sa||localStorage.getItem("pwa-hint-off"))return;'
        'var ios=/iPhone|iPad|iPod/.test(navigator.userAgent);window.addEventListener("load",function(){var d=document.createElement("div");'
        'd.style.cssText="position:fixed;left:10px;right:10px;bottom:56px;z-index:98;padding:12px 40px 12px 14px;border-radius:14px;background:#fffaf0;color:#3a1a10;border:1px solid #c9a25a;box-shadow:0 4px 18px rgba(0,0,0,.3);font:500 14px/1.55 system-ui,sans-serif;max-width:520px;margin:0 auto";'
        'd.innerHTML="<b style=\\"color:#8a1c14\\">📲 पोर्टल को ऐप की तरह होम स्क्रीन पर रखें</b><br>"+(ios?"नीचे <b>Share ⬆️</b> दबाएँ → <b>Add to Home Screen</b> (होम स्क्रीन पर जोड़ें) → Add। फिर उस आइकन को एक बार नेट पर खोलें — उसके बाद बिना नेट चलेगा।":"ब्राउज़र मेनू ⋮ → <b>Install app / Add to Home screen</b>। फिर बिना नेट भी चलेगा।")+"<button aria-label=\\"बंद\\" style=\\"position:absolute;top:6px;right:8px;border:0;background:none;font-size:20px;color:#8a1c14;cursor:pointer\\">✕</button>";'
        'd.querySelector("button").onclick=function(){d.remove();localStorage.setItem("pwa-hint-off","1")};document.body.appendChild(d)})})();</script><!--/pwahint-->')
pp = os.path.join(S, 'portal.html')
t = open(pp, encoding='utf-8').read()
t = re.sub(r'<!--pwa-->.*?<!--/pwa-->', '', t, flags=re.S)
t = re.sub(r'<!--pwahint-->.*?<!--/pwahint-->', '', t, flags=re.S)
i = t.index('<meta charset="UTF-8" />') + len('<meta charset="UTF-8" />')
t = t[:i] + PWAHEAD + t[i:]
t = t.replace('</body>', HINT + '</body>', 1)
open(pp, 'w', encoding='utf-8').write(t)

# ---------- हर ग्रंथ अपने नाम से अलग होम-स्क्रीन ऐप ----------
APPS = [  # (folder, home-screen name, full name)
    ('granthalaya', 'ग्रंथालय', 'नियति ग्रंथालय'),
    ('granthalaya/shrimad-bhagavat', 'श्रीमद् भागवत', 'श्रीमद् भागवत सप्ताह अध्ययन'),
    ('granthalaya/shrimad-bhagavad-gita', 'भगवद्गीता', 'श्रीमद्भगवद्गीता प्रवचन पोथी'),
    ('granthalaya/vivah-paddhati', 'विवाह पद्धति', 'वैदिक विवाह पद्धति'),
    ('granthalaya/sanskar-paddhati', 'संस्कार पद्धति', 'संस्कार प्रयोग पद्धति · मुहूर्त सहित'),
    ('granthalaya/shrichakra-nityarchan', 'श्रीचक्र अर्चन', 'श्रीचक्र नित्यार्चन विधि'),
    ('granthalaya/dakshin-puja-paddhati', 'दक्षिण पूजा', 'दक्षिण भारतीय वैदिक पूजा पद्धति'),
    ('granthalaya/nitya-tarpan-vidhi', 'नित्य तर्पण', 'नित्य तर्पण विधि'),
    ('granthalaya/markandeya-pujan', 'मार्कण्डेय पूजन', 'मार्कण्डेय पूजन विधान · वर्षवृद्धि'),
    ('granthalaya/aaj-ka-panchang', 'सङ्कल्प पञ्चाङ्ग', 'सङ्कल्प पञ्चाङ्ग · UK / India'),
    ('kundli', 'कुंडली', 'नियति कुंडली'),
    ('muhurat', 'मुहूर्त', 'नियति मुहूर्त'),
]
OLDTAGS = re.compile(r'<link rel="(?:manifest|apple-touch-icon)"[^>]*>\s*|<meta name="(?:apple-mobile-web-app-[a-z-]+|mobile-web-app-capable)"[^>]*>\s*')
for d, short, full in APPS:
    p = os.path.join(S, d, 'index.html')
    if not os.path.isfile(p):
        continue
    u = '/' + d + '/'
    json.dump({"name": full, "short_name": short, "id": u, "start_url": u, "scope": u, "display": "standalone",
               "orientation": "portrait", "background_color": "#fbf5ea", "theme_color": "#5c0f12", "lang": "hi",
               "icons": [{"src": "/images/app/icon-192.png", "sizes": "192x192", "type": "image/png"},
                         {"src": "/images/app/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
                         {"src": "/images/app/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]},
              open(os.path.join(S, d, 'app.webmanifest'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    head = (f'<!--pwa--><link rel="manifest" href="{u}app.webmanifest"><link rel="apple-touch-icon" href="/images/app/apple-touch-icon.png">'
            '<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes">'
            f'<meta name="apple-mobile-web-app-title" content="{short}"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><!--/pwa-->')
    t = open(p, encoding='utf-8').read()
    t = re.sub(r'<!--pwa-->.*?<!--/pwa-->', '', t, flags=re.S)
    t = OLDTAGS.sub('', t)
    m = re.search(r'<meta charset="?utf-8"?\s*/?>', t, flags=re.I)
    i = m.end() if m else t.index('<head>') + 6
    t = t[:i] + head + t[i:]
    open(p, 'w', encoding='utf-8').write(t)
    EXTRA.append(d + '/app.webmanifest')

files = {}
def add(rel):
    p = os.path.join(S, rel)
    if not os.path.isfile(p) or rel in SKIP or os.path.splitext(rel)[1] in SKIP_EXT:
        return
    if rel.endswith('/sw.js') or rel == 'sw.js':
        return
    files['/' + rel] = hashlib.sha1(open(p, 'rb').read()).hexdigest()[:10]

for r in ROOTS:
    for dp, dn, fn in os.walk(os.path.join(S, r)):
        dn[:] = [d for d in dn if not d.startswith('.')]
        for f in fn:
            add(os.path.relpath(os.path.join(dp, f), S))
for e in EXTRA:
    add(e)

ver = hashlib.sha1(json.dumps(files, sort_keys=True).encode()).hexdigest()[:10]

SW = r"""/* नियति — पंडित पोर्टल व ग्रंथालय ऑफलाइन सेवा (स्वतः निर्मित: tools/offline/gen_sw.py) */
const VER='__VER__';
const FILES=__FILES__;
const C='niyati-offline',F='niyati-fonts',MK='/__offline-manifest__';
function dirKey(u){return u.endsWith('/index.html')?u.slice(0,-10):null}
async function say(m){const cs=await self.clients.matchAll({includeUncontrolled:true});cs.forEach(c=>c.postMessage(m))}
let job=null,PRE='';
async function sync(){
 const c=await caches.open(C);let old={};
 try{const r=await c.match(MK);if(r)old=await r.json()}catch(e){}
 const keys=Object.keys(FILES),need=[];
 for(const k of keys){if(old[k]!==FILES[k]||!(await c.match(k)))need.push(k)}
 if(PRE)need.sort((a,b)=>(b.startsWith(PRE)?1:0)-(a.startsWith(PRE)?1:0));
 let done=keys.length-need.length,fail=0;await say({t:'off',done,total:keys.length});
 let i=0;const N=4;
 async function worker(){while(i<need.length){const k=need[i++];
  try{const r=await fetch(k,{cache:'no-cache'});if(!r.ok)throw 0;await c.put(k,r.clone());const d=dirKey(k);if(d)await c.put(d,r.clone());old[k]=FILES[k]}catch(e){fail++}
  done++;if(done%10===0||done===keys.length)await say({t:'off',done,total:keys.length,fail})}}
 await Promise.all(Array.from({length:N},worker));
 for(const k of Object.keys(old))if(!(k in FILES)){delete old[k];await c.delete(k)}
 await c.put(MK,new Response(JSON.stringify(old),{headers:{'content-type':'application/json'}}));
 await say({t:'off',done,total:keys.length,fail,end:1,ver:VER});
}
function run(){if(!job)job=sync().finally(()=>{job=null});return job}
self.addEventListener('install',e=>{self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil((async()=>{
 const ks=await caches.keys();await Promise.all(ks.filter(k=>k!==C&&k!==F&&/^(gita|vivah|shri|panchang|aaj|niyati)/.test(k)).map(k=>caches.delete(k)));
 await self.clients.claim();})());run()});
self.addEventListener('message',e=>{const d=e.data||{};
 if(d.pre&&!job)PRE=d.pre;
 if(d.t==='status')e.waitUntil((async()=>{const c=await caches.open(C);let o={};try{const r=await c.match(MK);if(r)o=await r.json()}catch(x){}
  const keys=Object.keys(FILES),ok=keys.filter(k=>o[k]===FILES[k]).length;if(e.source)e.source.postMessage({t:'off',done:ok,total:keys.length,end:ok===keys.length?1:0,busy:!!job,ver:VER});if(ok<keys.length)run()})());
 if(d.t==='sync')e.waitUntil(run())});
function norm(u){let p=u.pathname;if(p.endsWith('/'))return p;return p}
async function fromCache(req,path){const c=await caches.open(C);
 return (await c.match(path))||(await c.match(req,{ignoreSearch:true}))||(path.endsWith('/')?await c.match(path+'index.html'):null)}
self.addEventListener('fetch',e=>{const req=e.request;if(req.method!=='GET')return;const u=new URL(req.url);
 if(u.origin!==location.origin){
  if(/fonts\.(googleapis|gstatic)\.com$/.test(u.hostname))e.respondWith((async()=>{const c=await caches.open(F);const m=await c.match(req);if(m)return m;try{const r=await fetch(req);if(r.ok||r.type==='opaque')c.put(req,r.clone());return r}catch(x){return new Response('',{status:504})}})());
  return}
 const path=norm(u);
 if(/version\.json$/.test(path)){e.respondWith(fetch(req).catch(()=>new Response('{}',{headers:{'content-type':'application/json'}})));return}
 const known=(path in FILES)||(path.endsWith('/')&&(path+'index.html') in FILES);
 const html=req.mode==='navigate'||path.endsWith('.html')||path.endsWith('/');
 if(html){e.respondWith((async()=>{
   try{const ctl=new AbortController();const t=setTimeout(()=>ctl.abort(),known?6000:15000);
    const r=await fetch(req,{signal:ctl.signal});clearTimeout(t);
    if(r.ok&&known&&!u.search){const c=await caches.open(C);c.put(path,r.clone())}
    return r}catch(x){const m=await fromCache(req,path);if(m)return m;
    const c=await caches.open(C);return (await c.match('/granthalaya/index.html'))||new Response('<h2 style="font-family:sans-serif">ऑफलाइन — यह पेज अभी सहेजा नहीं गया। नेट चालू करके एक बार खोलें।</h2>',{headers:{'content-type':'text/html; charset=utf-8'}})}})());return}
 if(!known)return;
 e.respondWith((async()=>{const m=await fromCache(req,path);if(m)return m;
  try{const r=await fetch(req);if(r.ok){const c=await caches.open(C);c.put(path,r.clone())}return r}catch(x){return new Response('',{status:504})}})());
});
"""
open(os.path.join(S, 'sw.js'), 'w').write(SW.replace('__VER__', ver).replace('__FILES__', json.dumps(files, separators=(',', ':'))))

# old per-folder workers: hand over to /sw.js (unregister themselves)
OLD = "/* पुराना — अब /sw.js पूरा ग्रंथालय ऑफलाइन सँभालता है */\nself.addEventListener('install',()=>self.skipWaiting());\nself.addEventListener('activate',e=>e.waitUntil(self.registration.unregister()));\n"
for f in glob.glob(os.path.join(S, 'granthalaya/*/sw.js')):
    open(f, 'w').write(OLD)

REG = ("<!--sw--><script>/* ऑफलाइन: पूरा ग्रंथालय व पोर्टल फ़ोन में सहेजें */(function(){if(!('serviceWorker' in navigator)||(location.protocol!=='https:'&&location.hostname!=='localhost'))return;"
       "navigator.serviceWorker.register('/sw.js',{scope:'/'}).catch(function(){});"
       "var sa=navigator.standalone||matchMedia(\"(display-mode: standalone)\").matches,show=sa||/\\/(portal\\.html|granthalaya\\/(index\\.html)?)$/.test(location.pathname),el=null,tm=null;"
       "function pill(h,hide){if(!show)return;if(!el){el=document.createElement('div');el.id='offpill';el.style.cssText='position:fixed;left:10px;bottom:64px;z-index:99;padding:6px 12px;border-radius:999px;background:#2f6f4f;color:#fff;font:600 12.5px/1.4 Mukta,system-ui,sans-serif;box-shadow:0 2px 8px rgba(0,0,0,.25);max-width:80vw';document.body.appendChild(el)}"
       "el.innerHTML=h;el.style.display='block';clearTimeout(tm);if(hide)tm=setTimeout(function(){el.style.display='none'},hide)}"
       "navigator.serviceWorker.addEventListener('message',function(e){var d=e.data||{};if(d.t!=='off')return;"
       "if(d.end)pill(d.fail?'⚠️ ऑफलाइन: '+(d.total-d.fail)+'/'+d.total+' सहेजे — नेट पर फिर खोलें':'✅ ऑफलाइन तैयार · सभी ग्रंथ बिना नेट खुलेंगे',d.fail?9000:5000);"
       "else pill('📥 ऑफलाइन हेतु सहेजा जा रहा है… '+Math.round(100*d.done/d.total)+'%')});"
       "navigator.serviceWorker.ready.then(function(r){if(r.active)r.active.postMessage({t:'status',pre:location.pathname.replace(/[^\\/]*$/,'')})});"
       "if(!navigator.onLine&&show)window.addEventListener('load',function(){pill('📴 ऑफलाइन मोड — सहेजे हुए ग्रंथ',4000)})})();</script><!--/sw-->")

# ---------- पढ़ते समय स्क्रीन बंद न हो (Screen Wake Lock + पुराने iPhone हेतु वीडियो-उपाय) ----------
WAKE = ('<!--wake--><style>#wkB{position:fixed;left:calc(12px + env(safe-area-inset-left));bottom:calc(14px + env(safe-area-inset-bottom));z-index:60;width:42px;height:42px;border-radius:50%;border:1px solid rgba(212,164,55,.7);'
 'background:rgba(63,8,18,.88);color:#f1cf73;font:20px/1 system-ui,sans-serif;display:grid;place-items:center;cursor:pointer;box-shadow:0 6px 16px rgba(0,0,0,.3);-webkit-tap-highlight-color:transparent;padding:0}'
 '#wkB.on:after{content:"";position:absolute;right:3px;top:3px;width:9px;height:9px;border-radius:50%;background:#3ccf72;box-shadow:0 0 0 2px rgba(63,8,18,.9)}#wkB.no{opacity:.55}'
 '#wkT{position:fixed;left:12px;right:12px;bottom:calc(64px + env(safe-area-inset-bottom));z-index:61;margin:0 auto;max-width:440px;padding:10px 14px;border-radius:12px;background:#fffaf0;color:#3a1a10;border:1px solid #c9a25a;'
 'box-shadow:0 6px 20px rgba(0,0,0,.3);font:500 14px/1.5 "Noto Sans Devanagari",Mukta,system-ui,sans-serif;display:none}html.nlock #wkB,html.nlock #wkT{display:none!important}@media print{#wkB,#wkT{display:none!important}}</style>'
 '<button id="wkB" type="button" aria-label="स्क्रीन जागी रखें">🔆</button><div id="wkT" role="status"></div>'
 '<script>/* पढ़ते समय फ़ोन की स्क्रीन बंद न हो */(function(){var K="niyati-wake",L={"30":"आख़िरी स्पर्श / स्क्रॉल के 30 मिनट बाद तक","60":"आख़िरी स्पर्श / स्क्रॉल के 1 घंटे बाद तक","0":"जब तक यह पेज खुला है (हमेशा)","-1":"बंद — फ़ोन की सामान्य सेटिंग से स्क्रीन बंद होगी"},O=["30","60","0","-1"];'
 'var m=localStorage.getItem(K);if(!(m in L))m="30";var lock=null,vid=null,act=false,last=Date.now(),B=document.getElementById("wkB"),T=document.getElementById("wkT"),tm=null,sup="wakeLock" in navigator;'
 'function ok(){return act&&(lock||(vid&&!vid.paused))}'
 'function ui(){B.className=ok()?"on":(m==="-1"?"no":"");B.textContent=m==="-1"?"🌙":"🔆"}'
 'function on(){act=true;if(sup){navigator.wakeLock.request("screen").then(function(l){lock=l;l.addEventListener("release",function(){lock=null;ui()});ui()},function(){vd()})}else vd();ui()}'
 'function vd(){if(!vid){vid=document.createElement("video");vid.setAttribute("playsinline","");vid.setAttribute("muted","");vid.muted=true;vid.loop=true;vid.src="/images/app/keepawake.mp4";'
 'vid.style.cssText="position:fixed;left:0;top:0;width:2px;height:2px;opacity:.01;pointer-events:none";document.body.appendChild(vid);vid.addEventListener("playing",ui);vid.addEventListener("pause",ui)}var p=vid.play();if(p&&p.catch)p.catch(function(){})}'
 'function off(){act=false;if(lock){lock.release().catch(function(){});lock=null}if(vid)vid.pause();ui()}'
 'function want(){return m!=="-1"&&document.visibilityState==="visible"&&(m==="0"||Date.now()-last<(+m)*60000)}'
 'function tick(){if(want()){if(!ok())on()}else if(act)off()}'
 'function a(){last=Date.now();if(want()&&!ok())on()}'
 '["touchstart","pointerdown","scroll","keydown","wheel"].forEach(function(e){addEventListener(e,a,{passive:true,capture:true})});'
 'document.addEventListener("visibilitychange",function(){if(document.visibilityState==="visible")last=Date.now();tick()});setInterval(tick,15000);'
 'B.addEventListener("click",function(ev){ev.stopPropagation();m=O[(O.indexOf(m)+1)%O.length];localStorage.setItem(K,m);last=Date.now();tick();'
 'T.innerHTML=(m==="-1"?"🌙 <b>स्क्रीन जागी रखना बंद</b><br>":"🔆 <b>स्क्रीन जागी रहेगी</b><br>")+L[m]+(m!=="-1"?"<br><small>दोबारा दबाकर समय बदलें: 30 मिनट → 1 घंटा → हमेशा → बंद</small>":"");T.style.display="block";clearTimeout(tm);tm=setTimeout(function(){T.style.display="none"},4500)});'
 'tick()})();</script><!--/wake-->')

pages = ['portal.html', 'granthalaya/index.html', 'kundli/index.html', 'muhurat/index.html', 'namkaran/index.html'] + \
        [os.path.relpath(f, S) for f in glob.glob(os.path.join(S, 'granthalaya/*/index.html'))]
for rel in pages:
    p = os.path.join(S, rel)
    if not os.path.isfile(p):
        continue
    t = open(p, encoding='utf-8').read()
    t = re.sub(r'<!--sw-->.*?<!--/sw-->', '', t, flags=re.S)
    t = t.replace("navigator.serviceWorker.register('sw.js')", "navigator.serviceWorker.register('/sw.js',{scope:'/'})")
    i = t.index('</body>') if '</body>' in t else len(t)
    t = re.sub(r'<!--wake-->.*?<!--/wake-->', '', t, flags=re.S)
    i = t.index('</body>') if '</body>' in t else len(t)
    t = t[:i] + REG + WAKE + t[i:]
    open(p, 'w', encoding='utf-8').write(t)
print('sw', ver, len(files), 'files', round(sum(os.path.getsize(os.path.join(S, k[1:])) for k in files) / 1e6, 1), 'MB')
