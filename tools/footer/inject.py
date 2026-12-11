import re,glob
S='/tmp/claude-0/s/678153769850/scratchpad'
css=open(S+'/nf/css.html').read();foot=open(S+'/nf/foot.html').read();kp=open(S+'/nf/kundli_part.html').read()
def clean(t): return re.sub(r'<!--nf[a-z]*-->.*?<!--/nf[a-z]*-->\n?','',t,flags=re.S)
for f in [S+'/ghp/granthalaya/index.html']+glob.glob(S+'/ghp/granthalaya/*/index.html'):
    t=clean(open(f).read())
    t=t.replace('</head>','<!--nfc-->'+css+'<!--/nfc-->\n</head>',1)
    i=t.index('<!--sa-->') if '<!--sa-->' in t else t.rindex('</body>')
    # footer must be direct child of body: place before sa snippet / end
    t=t[:i]+'<!--nf-->'+foot+'<!--/nf-->\n'+t[i:]
    open(f,'w').write(t)
k=S+'/ghp/kundli/index.html';t=open(k).read()
if '<!--nfk-->' in t: print('ok (kundli already done)'); raise SystemExit(0)
t=clean(t)
t=t.replace('</head>','<!--nfc-->'+css.replace('html:not(.nlock) body:has(> .nf){padding-bottom:0!important}','')+'<!--/nfc-->\n</head>',1)
t,n=re.subn(r'<p class="foot-social">.*?</p>','<!--nfk-->'+kp+'<!--/nfk-->',t,count=1,flags=re.S)
if n==0: t=t.replace('<!--nfkx-->','')
assert '<!--nfk-->' in t
open(k,'w').write(t);print('ok')
