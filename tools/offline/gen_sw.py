# usage: python3 tools/offline/gen_sw.py <gh-pages folder>
# Generates /sw.js (one service worker for the whole Pandit portal + Granthalaya) and
# makes every portal page register it, so all granths open without internet after one online visit.
import hashlib, json, os, re, sys, glob

S = sys.argv[1]
ROOTS = ['granthalaya', 'kundli', 'namkaran', 'muhurat']
EXTRA = ['portal.html', 'index.html', 'images/favicon.png', 'images/niyati-brand.webp', 'images/mandala.svg']
SKIP_EXT = {'.md', '.txt'}
SKIP = {'granthalaya/version.json'}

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
let job=null;
async function sync(){
 const c=await caches.open(C);let old={};
 try{const r=await c.match(MK);if(r)old=await r.json()}catch(e){}
 const keys=Object.keys(FILES),need=[];
 for(const k of keys){if(old[k]!==FILES[k]||!(await c.match(k)))need.push(k)}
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
       "var show=/\\/(portal\\.html|granthalaya\\/(index\\.html)?)$/.test(location.pathname),el=null,tm=null;"
       "function pill(h,hide){if(!show)return;if(!el){el=document.createElement('div');el.id='offpill';el.style.cssText='position:fixed;left:10px;bottom:10px;z-index:99;padding:6px 12px;border-radius:999px;background:#2f6f4f;color:#fff;font:600 12.5px/1.4 Mukta,system-ui,sans-serif;box-shadow:0 2px 8px rgba(0,0,0,.25);max-width:80vw';document.body.appendChild(el)}"
       "el.innerHTML=h;el.style.display='block';clearTimeout(tm);if(hide)tm=setTimeout(function(){el.style.display='none'},hide)}"
       "navigator.serviceWorker.addEventListener('message',function(e){var d=e.data||{};if(d.t!=='off')return;"
       "if(d.end)pill(d.fail?'⚠️ ऑफलाइन: '+(d.total-d.fail)+'/'+d.total+' सहेजे — नेट पर फिर खोलें':'✅ ऑफलाइन तैयार · सभी ग्रंथ बिना नेट खुलेंगे',d.fail?9000:5000);"
       "else pill('📥 ऑफलाइन हेतु सहेजा जा रहा है… '+Math.round(100*d.done/d.total)+'%')});"
       "navigator.serviceWorker.ready.then(function(r){if(r.active)r.active.postMessage({t:'status'})});"
       "if(!navigator.onLine&&show)window.addEventListener('load',function(){pill('📴 ऑफलाइन मोड — सहेजे हुए ग्रंथ',4000)})})();</script><!--/sw-->")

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
    t = t[:i] + REG + t[i:]
    open(p, 'w', encoding='utf-8').write(t)
print('sw', ver, len(files), 'files', round(sum(os.path.getsize(os.path.join(S, k[1:])) for k in files) / 1e6, 1), 'MB')
