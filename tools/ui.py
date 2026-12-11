import re,glob
S='/tmp/claude-0/s/678153769850/scratchpad'; G=S+'/ghp/granthalaya/'
I=dict(
home='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 10.5 12 3l9 7.5"/><path d="M5.5 9v12h13V9"/><path d="M10 21v-6h4v6"/></svg>',
book='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/><path d="M9 7h7"/></svg>',
user='<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.4-3.8 4.4-6 8-6s6.6 2.2 8 6"/></svg>',
back='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 18l-6-6 6-6"/></svg>',
globe='<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/></svg>')
CSS='''<!--nb--><style id="nbCss">
.nbar{position:fixed!important;left:auto!important;right:calc(14px + env(safe-area-inset-right))!important;bottom:calc(14px + env(safe-area-inset-bottom))!important;transform:none!important;z-index:50;display:flex;flex-direction:column-reverse;align-items:flex-end;gap:8px;padding:0!important;background:none!important;border:0!important;box-shadow:none!important}
.nbar .nb-t{all:unset;cursor:pointer;display:grid;place-items:center;width:44px;height:44px;border-radius:50%;background:linear-gradient(140deg,#7d1b12,#c0531c);color:#fff;box-shadow:0 6px 16px rgba(90,20,8,.35),inset 0 1px 0 rgba(255,255,255,.25);opacity:.92;transition:transform .2s,opacity .2s;-webkit-tap-highlight-color:transparent}
.nbar .nb-t:hover{opacity:1;transform:scale(1.06)}
.nbar .nb-t:focus-visible{outline:2px solid #f3c15a;outline-offset:3px}
.nbar .nb-t svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;transition:transform .25s}
.nbar.open .nb-t svg{transform:rotate(90deg)}
.nbar.away:not(.open) .nb-t{transform:translateY(90px);opacity:0;pointer-events:none}
#nLock input{background:#fff!important;color:#2a1a14!important;color-scheme:light;border:1px solid #e3cfa9!important}
#nLock input::placeholder{color:#9b8a7a!important}
.nbar .nb-m{display:flex;flex-direction:column;gap:2px;padding:6px;border-radius:16px;background:rgba(255,251,243,.92);-webkit-backdrop-filter:blur(14px) saturate(1.4);backdrop-filter:blur(14px) saturate(1.4);border:1px solid rgba(190,150,70,.35);box-shadow:0 12px 30px rgba(60,12,4,.22);transform-origin:bottom right;transform:scale(.6);opacity:0;visibility:hidden;transition:transform .2s,opacity .2s,visibility .2s}
.nbar.open .nb-m{transform:none;opacity:1;visibility:visible}
.nbar a{display:flex!important;align-items:center;gap:10px;padding:9px 14px 9px 10px!important;border-radius:11px!important;border:0!important;background:none!important;box-shadow:none!important;color:#5c1a12!important;text-decoration:none;font:600 14px/1 "Noto Sans Devanagari",Mukta,system-ui,sans-serif!important;white-space:nowrap}
.nbar a svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
.nbar a:hover,.nbar a:focus-visible{background:rgba(190,150,70,.18)!important;outline:none}
html.nlock .nbar{display:none!important}
#nLock .nlk{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-top:16px}
#nLock .nlk a{display:inline-flex;align-items:center;gap:6px;padding:9px 15px;border-radius:999px;border:1px solid rgba(107,16,32,.18);background:#fff;color:#6b1020;text-decoration:none;font:600 13px/1 Mukta,"Noto Sans Devanagari",sans-serif;box-shadow:0 2px 8px rgba(60,10,10,.08);transition:transform .2s,box-shadow .2s}
#nLock .nlk a:hover{transform:translateY(-1px);box-shadow:0 6px 14px rgba(60,10,10,.14)}
#nLock .nlk a.pri{background:linear-gradient(140deg,#7d1b12,#c0531c);color:#fff;border-color:transparent}
#nLock .nlk svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
</style><!--/nb-->
'''
JS='<script>(()=>{const n=document.querySelector(".nbar");if(!n||n.dataset.on)return;n.dataset.on=1;const t=n.querySelector(".nb-t");t.onclick=e=>{e.stopPropagation();const o=n.classList.toggle("open");t.setAttribute("aria-expanded",o)};document.addEventListener("click",e=>{if(!n.contains(e.target)){n.classList.remove("open");t.setAttribute("aria-expanded",false)}});document.addEventListener("keydown",e=>{if(e.key==="Escape")n.classList.remove("open")});let y=scrollY;addEventListener("scroll",()=>{const d=scrollY-y;if(Math.abs(d)<8)return;const end=innerHeight+scrollY>=document.documentElement.scrollHeight-40;n.classList.toggle("away",d>0&&scrollY>200&&!end);y=scrollY},{passive:true})})()</script>'
def nbar(up,items):
    return '<div class="nbar"><button type="button" class="nb-t" aria-label="मेनू — वेबसाइट, ग्रंथालय, पोर्टल" aria-expanded="false"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="5" cy="12" r="1.6" fill="currentColor"/><circle cx="12" cy="12" r="1.6" fill="currentColor"/><circle cx="19" cy="12" r="1.6" fill="currentColor"/></svg></button><div class="nb-m">'+''.join('<a href="%s">%s<span>%s</span></a>'%(h,I[ic],t) for (h,ic,t) in items)+'</div>'+JS+'</div>'
def lock(up):
    return '<div class="nlk"><a class="pri" href="%sindex.html">%s मुख्य वेबसाइट</a><a href="%sportal.html">%s Pandit Portal</a></div>'%(up,I['home'],up,I['user'])
files=[(G+'index.html','../',False)]+[(f,'../../',True) for f in glob.glob(G+'*/index.html')]
for f,up,sub in files:
    t=open(f).read()
    t=re.sub(r'<!--nb-->.*?<!--/nb-->\n','',t,flags=re.S)
    t=t.replace('</head>',CSS+'</head>',1)
    items=[(up+'index.html','home','वेबसाइट')]+([('../','book','ग्रंथालय')] if sub else [])+[(up+'portal.html','user','पोर्टल')]
    t,n=re.subn(r'<div class="nbar">(?:<button.*?</script></div>|.*?</div>)',nbar(up,items),t,count=1,flags=re.S); assert n==1,f
    t,n=re.subn(r'(nLockE"></p>)(?:<a href=[^\n]*?Pandit Portal</a>|<div class="nlk">.*?</div>)',lambda m:m.group(1)+lock(up),t,count=1,flags=re.S); assert n==1,f
    open(f,'w').write(t)
print('ok',len(files))
