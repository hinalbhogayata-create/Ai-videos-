import re,glob
S='/tmp/claude-0/s/678153769850/scratchpad'; G=S+'/ghp/granthalaya/'
I=dict(
home='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 10.5 12 3l9 7.5"/><path d="M5.5 9v12h13V9"/><path d="M10 21v-6h4v6"/></svg>',
book='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/><path d="M9 7h7"/></svg>',
user='<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.4-3.8 4.4-6 8-6s6.6 2.2 8 6"/></svg>',
back='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 18l-6-6 6-6"/></svg>',
globe='<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/></svg>')
CSS='''<!--nb--><style id="nbCss">
.nbar{position:fixed!important;left:50%!important;right:auto!important;bottom:calc(12px + env(safe-area-inset-bottom))!important;transform:translateX(-50%);z-index:50;display:flex;gap:2px;padding:5px;border-radius:22px;background:rgba(255,251,243,.82);-webkit-backdrop-filter:blur(16px) saturate(1.5);backdrop-filter:blur(16px) saturate(1.5);border:1px solid rgba(190,150,70,.35);box-shadow:0 12px 32px rgba(60,12,4,.20),inset 0 1px 0 rgba(255,255,255,.8)}
.nbar a{display:flex!important;flex-direction:column;align-items:center;gap:3px;min-width:72px;padding:7px 10px 6px!important;border-radius:17px!important;border:0!important;background:none!important;box-shadow:none!important;color:#6a2117!important;text-decoration:none;font:600 12.5px/1.15 "Noto Sans Devanagari",Mukta,system-ui,sans-serif!important;letter-spacing:.01em;transition:background .2s,color .2s,transform .2s;-webkit-tap-highlight-color:transparent}
.nbar a svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.nbar a:hover{background:rgba(190,150,70,.16)!important;transform:translateY(-1px)}
.nbar a:active{transform:scale(.96)}
.nbar a.pri{background:linear-gradient(140deg,#7d1b12,#c0531c)!important;color:#fff!important;box-shadow:0 4px 12px rgba(125,27,18,.35)!important}
.nbar a:focus-visible{outline:2px solid #c0531c;outline-offset:2px}
html.nlock .nbar{display:none!important}
html:not(.nlock) body{padding-bottom:calc(84px + env(safe-area-inset-bottom))}
#nLock .nlk{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-top:16px}
#nLock .nlk a{display:inline-flex;align-items:center;gap:6px;padding:9px 15px;border-radius:999px;border:1px solid rgba(107,16,32,.18);background:#fff;color:#6b1020;text-decoration:none;font:600 13px/1 Mukta,"Noto Sans Devanagari",sans-serif;box-shadow:0 2px 8px rgba(60,10,10,.08);transition:transform .2s,box-shadow .2s}
#nLock .nlk a:hover{transform:translateY(-1px);box-shadow:0 6px 14px rgba(60,10,10,.14)}
#nLock .nlk a.pri{background:linear-gradient(140deg,#7d1b12,#c0531c);color:#fff;border-color:transparent}
#nLock .nlk svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
</style><!--/nb-->
'''
def nbar(up,items):
    return '<div class="nbar">'+''.join('<a href="%s"%s>%s<span>%s</span></a>'%(h,' class="pri"' if k==0 else '',I[ic],t) for k,(h,ic,t) in enumerate(items))+'</div>'
def lock(up):
    return '<div class="nlk"><a class="pri" href="%sindex.html">%s मुख्य वेबसाइट</a><a href="%sportal.html">%s Pandit Portal</a></div>'%(up,I['home'],up,I['user'])
files=[(G+'index.html','../',False)]+[(f,'../../',True) for f in glob.glob(G+'*/index.html')]
for f,up,sub in files:
    t=open(f).read()
    t=re.sub(r'<!--nb-->.*?<!--/nb-->\n','',t,flags=re.S)
    t=t.replace('</head>',CSS+'</head>',1)
    items=[(up+'index.html','home','वेबसाइट')]+([('../','book','ग्रंथालय')] if sub else [])+[(up+'portal.html','user','पोर्टल')]
    t,n=re.subn(r'<div class="nbar">.*?</div>',nbar(up,items),t,count=1,flags=re.S); assert n==1,f
    t,n=re.subn(r'(nLockE"></p>)(?:<a href=[^\n]*?Pandit Portal</a>|<div class="nlk">.*?</div>)',lambda m:m.group(1)+lock(up),t,count=1,flags=re.S); assert n==1,f
    if 'vivah-paddhati' in f: t=t.replace('html:not(.nlock) body{padding-bottom','html.x body{padding-bottom')
    open(f,'w').write(t)
print('ok',len(files))
