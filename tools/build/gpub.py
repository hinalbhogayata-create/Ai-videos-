import os,shutil,json
S='/tmp/claude-0/s/678153769850/scratchpad'; G=S+'/ghp/granthalaya'
t=open(G+'/nitya-tarpan-vidhi/index.html').read()
lock_head=t[t.index('<meta name="robots"'):t.index('<meta charset')].rstrip()+'\n'
bs=t.index('<div id="nLock">'); lock_body=t[bs:t.index('</script>',bs)+9]+'\n'
d=G+'/shrimad-bhagavad-gita'; os.makedirs(d,exist_ok=True)
p=open(S+'/gita/enriched.html').read()
p=p.replace('<title>गीता प्रवचन पोथी</title>','<title>श्रीमद्भगवद्गीता प्रवचन पोथी · Niyati ग्रंथालय</title><link rel="icon" href="icon-192.png" type="image/png"><link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#5c0f12"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="गीता पोथी"><link rel="apple-touch-icon" href="icon-192.png"><style>main{padding-bottom:5rem!important}</style>',1)

GB='''<div class="gb"><div class="gf"><img src="guruji-cutout.webp" alt="सद्गुरु डॉ. नरेंद्र कुमार पंड्या जी" width="760" height="683"></div><p class="gs">॥ सद्गुरु कृपा से ॥<b>परम पूज्य डॉ. नरेंद्र कुमार पंड्या जी</b></p><p class="gk">॥ गुरु कृपा ही केवलम् ॥</p></div>'''
GCSS='''<style>.gb{text-align:center;margin:.4rem auto 1.6rem}.gf{position:relative;display:inline-block;isolation:isolate}
.gf:before{content:"";position:absolute;z-index:-1;left:50%;top:44%;width:118%;aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;background:radial-gradient(circle,rgba(255,196,90,.55) 0%,rgba(232,140,30,.28) 38%,rgba(232,140,30,0) 68%);animation:gglow 4s ease-in-out infinite}
.gf img{display:block;width:min(190px,50vw);height:auto;filter:drop-shadow(0 8px 14px rgba(90,30,0,.25))}
@keyframes gglow{50%{opacity:.65;transform:translate(-50%,-50%) scale(1.05)}}
.gs{margin:.9rem auto 0!important;font:500 .9rem var(--ui);color:var(--muted);letter-spacing:.04em}.gs b{display:block;font:400 1.2rem/1.4 var(--display);color:var(--accent);letter-spacing:0}
.gk{margin:.3rem auto 0!important;font:400 1.2rem var(--display);color:var(--accent)}
</style>'''
p=p.replace('<p class="sub">प्रवचन पोथी · 18 अध्याय · 700 श्लोक</p>','<p class="sub">प्रवचन पोथी · 18 अध्याय · 700 श्लोक</p>\n'+GB,1)
assert p.index('class="gb"')>p.index('<h1>श्रीमद्भगवद्गीता</h1>')
p=p.replace('</head>',GCSS+'</head>',1)
assert 'guruji-cutout.webp' in p
assert 'manifest' in p and p.count('<head>')==1 and 'nLock' not in p
p=p.replace('</body>',"<script>if('serviceWorker' in navigator&&location.protocol==='https:')navigator.serviceWorker.register('sw.js').catch(()=>{});</script>\n</body>",1)
p=p.replace('<head>','<head>\n'+lock_head,1)
i=p.index('<body'); j=p.index('>',i)+1
p=p[:j]+'\n'+lock_body+p[j:]
open(d+'/index.html','w').write(p)
shutil.copy('/tmp/claude-0/s/678153769850/scratchpad/cut/guruji-cutout.webp',d)
for n in (192,512): shutil.copy(S+'/gita/icon-%d.png'%n,d)
open(d+'/manifest.webmanifest','w').write(json.dumps({"name":"श्रीमद्भगवद्गीता प्रवचन पोथी","short_name":"गीता पोथी","start_url":"./","scope":"./","display":"standalone","background_color":"#fbfaf7","theme_color":"#5c0f12","lang":"hi","icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png","purpose":"any maskable"}]},ensure_ascii=False,indent=1))
sw=open(G+'/vivah-paddhati/sw.js').read().replace("'vivah-v1'","'gita-v5'").replace("'cover.jpg',","'guruji-cutout.webp',")
open(d+'/sw.js','w').write(sw)
print('ok')
