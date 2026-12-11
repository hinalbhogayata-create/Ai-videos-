import re,html,sys,json,os
sys.path.insert(0,'/tmp/claude-0/s/678153769850/scratchpad/gita')
from gv import G
C={}
for m in ('data1','data2','data3'):
    C.update(__import__(m).C)
assert sorted(C)==list(range(1,19))
def verse(a,v):
    sp,t=G[(a,v)]
    t=re.sub(r'।(?!\n)','।\n',t.strip()); t=re.sub(r'[ \t]+',' ',t)
    t=re.sub(r' *\n *','\n',t).strip()
    t=re.sub(r'्ि([क-ह])',r'्\1ि',t)
    if (a,v)==(1,21):
        sp=None; t=t.replace('।\n','।\n(अर्जुन उवाच)\n',1)
    return sp,t
gnum=lambda a,v:'%d.%d'%(a,v)
s=open('orig.html').read()
CSS='''
.vis{margin-top:2.6rem;border-top:2px solid var(--accent);padding-top:.4rem}
.vis>*{max-width:36rem;margin-left:auto;margin-right:auto}
.vis .vh{text-align:center;color:var(--accent);font-size:1.25rem;margin:1.2rem auto 0;letter-spacing:.04em}
.vis h3{color:var(--accent)}
.vis .spk{display:block;font:500 .8rem var(--ui);color:var(--muted);letter-spacing:.05em}
.vis .mn{margin-top:-.8rem}
.vis .mn b{font-family:var(--ui);color:var(--accent);font-weight:600}
.vis .kt{border-left:3px solid var(--accent);background:var(--tint);padding:.8rem 1rem;border-radius:0 6px 6px 0}
.vis .kt b{font-size:.95rem;letter-spacing:.02em}
.vis .kt cite{margin-top:.5rem}
.vis .mh b{font-size:.85rem}
'''
s=s.replace('</style>',CSS+'</style>',1)
report=[]
for n in range(1,19):
    d=C[n]
    i=s.index('id="c%d"'%n); j=s.index('</section>',i)
    sec=s[i:j]
    have=set(re.findall(r'गीता (\d+\.\d+)',sec))
    h=['<div class="vis"><p class="vh">✦ विस्तृत अध्ययन ✦</p>','<h3>प्रसंग</h3>']
    h+=['<p>%s</p>'%html.escape(p) for p in d['prasang']]
    h.append('<h3>प्रमुख श्लोक एवं अर्थ</h3>')
    for a,v,mn in d['sh']:
        if gnum(a,v) in have:
            report.append('dup %d.%d'%(a,v)); h.append('<p class="ar"><b>गीता %s (ऊपर दिया श्लोक) का अर्थ:</b> %s</p>'%(gnum(a,v),html.escape(mn))); continue
        sp,t=verse(a,v)
        spk='<span class="spk">%s</span>'%sp if sp else ''
        h.append('<blockquote>%s%s<cite>गीता %s</cite></blockquote>'%(spk,html.escape(t).replace('\n','<br>'),gnum(a,v)))
        h.append('<p class="ar mn"><b>अर्थ:</b> %s</p>'%html.escape(mn))
    h.append('<h3>कथा एवं दृष्टान्त</h3>')
    for t,tx,src in d['katha']:
        h.append('<aside class="kt"><b>%s</b>%s<cite>स्रोत: %s</cite></aside>'%(html.escape(t),html.escape(tx),html.escape(src)))
    h.append('<h3>महत्व</h3>')
    for k,lab in (('dharmik','🕉 धार्मिक एवं आध्यात्मिक'),('adhunik','🌿 आधुनिक जीवन में'),('vaigyanik','🔬 वैज्ञानिक एवं मनोवैज्ञानिक दृष्टि')):
        h.append('<aside class="mh"><b>%s</b>%s</aside>'%(lab,html.escape(d[k])))
    h.append('</div>\n')
    s=s[:j]+'\n'.join(h)+s[j:]
open(sys.argv[1],'w').write(s)
print(report)
