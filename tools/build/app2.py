import os,shutil,re
from PIL import Image
S='/tmp/claude-0/s/678153769850/scratchpad'
G=S+'/ghp/granthalaya'
t=open(G+'/nitya-tarpan-vidhi/index.html').read()
lock_head=t[t.index('<meta name="robots"'):t.index('<meta charset')].rstrip()+'\n'
bs=t.index('<div id="nLock">'); lock_body=t[bs:t.index('</script>',bs)+9]+'\n'
def icons(src,box,d):
    im=Image.open(src).convert('RGB').crop(box)
    for n in (192,512): im.resize((n,n),Image.LANCZOS).save(d+'/icon-%d.png'%n)
SW='''const C='%s-v1';
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(['./','index.html',%s])));self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))));self.clients.claim()});
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;
 e.respondWith(fetch(r).then(res=>{if(res.ok&&(res.type==='basic'||res.type==='cors')){const cp=res.clone();caches.open(C).then(c=>c.put(r,cp))}return res}).catch(()=>caches.match(r,{ignoreSearch:true}).then(m=>m||caches.match('index.html'))))});
'''
def lock(p):
    assert p.count('<head>')==1 and 'nLock' not in p
    p=p.replace('<head>','<head>\n'+lock_head,1)
    i=p.index('<body'); j=p.index('>',i)+1
    return p[:j]+'\n'+lock_body+p[j:]
# Vivah
d=G+'/vivah-paddhati'; os.makedirs(d,exist_ok=True)
os.system('python3 %s/vivah_app.py %s/out/vivah'%(S,S))
p=open(S+'/out/vivah/index.html').read()
open(d+'/index.html','w').write(lock(p))
shutil.copy(S+'/out/vivah/manifest.webmanifest',d); shutil.copy(S+'/vivah/cover.jpg',d)
icons(S+'/vivah/cover.jpg',(0,120,900,1020),d)
open(d+'/sw.js','w').write(SW%('vivah',"'cover.jpg','icon-192.png','manifest.webmanifest'"))
# Shrichakra
d=G+'/shrichakra-nityarchan'
p=open(S+'/srividya/index.html').read()
pwa=('<link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#5a1414">'
 '<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes">'
 '<meta name="apple-mobile-web-app-title" content="श्रीचक्र अर्चन"><link rel="apple-touch-icon" href="icon-192.png">'
 '<link rel="icon" href="icon-192.png" type="image/png">'
 '<style>#edit,#eban,#emsg{display:none!important}</style>')
p=p.replace('</title>','</title>'+pwa,1)
p=p.replace('</body>','<script>if(\'serviceWorker\' in navigator&&location.protocol===\'https:\')navigator.serviceWorker.register(\'sw.js\').catch(()=>{});</script>\n</body>',1)
open(d+'/index.html','w').write(lock(p))
shutil.copy(S+'/srividya/thumb.jpg',d)
icons(S+'/srividya/thumb.jpg',(285,0,915,630),d)
import json
open(d+'/manifest.webmanifest','w').write(json.dumps({"name":"श्रीचक्र नित्यार्चन विधि","short_name":"श्रीचक्र अर्चन","start_url":"./","scope":"./","display":"standalone","background_color":"#FFF8EC","theme_color":"#5a1414","lang":"hi","icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png","purpose":"any maskable"}]},ensure_ascii=False,indent=1))
open(d+'/sw.js','w').write(SW%('shrichakra',"'thumb.jpg','icon-192.png','manifest.webmanifest'"))
print('done')
