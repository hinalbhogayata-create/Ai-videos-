import re,sys
G='/tmp/claude-0/s/678153769850/scratchpad/ghp/granthalaya/'
snip='<!--sa-->\n'+open('/tmp/claude-0/s/678153769850/scratchpad/sa/sa_snip.html').read().strip()+'\n<!--/sa-->\n'
for d in ['shrimad-bhagavad-gita','shrimad-bhagavat','vivah-paddhati','nitya-tarpan-vidhi','dakshin-puja-paddhati','shrichakra-nityarchan']:
    f=G+d+'/index.html';p=open(f).read()
    p=re.sub(r'<!--sa-->.*?<!--/sa-->\n',lambda m:'',p,flags=re.S)
    i=p.rindex('</body>');p=p[:i]+snip+p[i:]
    open(f,'w').write(p);print(d,'ok')
