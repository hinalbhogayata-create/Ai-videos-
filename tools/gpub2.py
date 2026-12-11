G='/tmp/claude-0/s/678153769850/scratchpad/ghp/granthalaya'
t=open(G+'/nitya-tarpan-vidhi/index.html').read()
lock_head=t[t.index('<meta name="robots"'):t.index('<meta charset')].rstrip()+'\n'
bs=t.index('<div id="nLock">'); lock_body=t[bs:t.index('</script>',bs)+9]+'\n'
d=G+'/shrimad-bhagavad-gita'
p=open('/tmp/claude-0/s/678153769850/scratchpad/gita/app.html').read()
assert p.count('<head>')==1 and 'nLock' not in p
p=p.replace('</title>','</title><link rel="icon" href="icon-192.png" type="image/png"><link rel="manifest" href="manifest.webmanifest"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="गीता पोथी"><link rel="apple-touch-icon" href="icon-192.png">',1)
p=p.replace('</body>',"<script>if('serviceWorker' in navigator&&location.protocol==='https:')navigator.serviceWorker.register('sw.js').catch(()=>{});</script>\n</body>",1)
p=p.replace('<head>','<head>\n'+lock_head,1)
i=p.index('<body'); j=p.index('>',i)+1
p=p[:j]+'\n'+lock_body+p[j:]
open(d+'/index.html','w').write(p)
sw=open(d+'/sw.js').read(); import re
sw=re.sub(r"'gita-v\d+'","'gita-v6'",sw); open(d+'/sw.js','w').write(sw)
print('ok', 'gita-v6' in sw)
