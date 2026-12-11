import re,json,html,sys
sys.path.insert(0,'/tmp/claude-0/s/678153769850/scratchpad/gita')
from gv import G
from topics import T,M,EXTRA
C={}
for m in ('data1','data2','data3'): C.update(__import__(m).C)
orig=open('orig.html').read()
B=open('/home/user/Ai-videos-/bhagavat/index.html').read()
head=B[:B.index('</style>')]
def verse(a,v):
    sp,t=G[(a,v)]
    t=re.sub(r'।(?!\n)','।\n',t.strip()); t=re.sub(r'[ \t]+',' ',t); t=re.sub(r' *\n *','\n',t).strip()
    t=re.sub(r'्ि([क-ह])',r'्\1ि',t)
    if (a,v)==(1,21): sp=None; t=t.replace('।\n','।\n(अर्जुन उवाच)\n',1)
    return (sp+'\n' if sp else '')+t
# meanings
MEAN=dict(M)
for n,d in C.items():
    for a,v,mn in d['sh']: MEAN.setdefault((a,v),mn)
def sec(id_):
    i=orig.index('id="%s"'%id_); i=orig.rindex('<section',0,i); j=orig.index('</section>',i)+10; return orig[i:j]
def inner(id_):
    s=sec(id_); s=s[s.index('>')+1:s.rindex('</section>')]
    s=re.sub(r'<header class="ph">.*?</header>','',s,flags=re.S); return s.strip()
def title(id_):
    s=sec(id_); return html.unescape(re.sub(r'<[^>]+>','',re.search(r'<h2>(.*?)</h2>',s,re.S).group(1))).strip()
def split_h3(raw):
    parts=re.split(r'(?=<h3>)',raw); out=[]
    for p in parts:
        p=p.strip()
        if not p: continue
        m=re.match(r'<h3>(.*?)</h3>',p,re.S)
        t=html.unescape(re.sub(r'<[^>]+>','',m.group(1))).strip() if m else None
        out.append((t,p[m.end():].strip() if m else p))
    return out
folders=[]
# 1. प्रस्तावना
folders.append({"n":"प्रस्तावना","tab":"भूमिका","d":"हर मनुष्य अर्जुन है · गीता का महत्व · गीता में कौन-सा धर्म","ps":[{"id":"p%d"%k,"t":title('p%d'%k),"ref":"भाग १ · प्रस्तावना","b":[{"k":"raw","t":inner('p%d'%k)}]} for k in (1,2,3)]})
# 2. अध्याय
for n in range(1,19):
    cs=sec('c%d'%n)
    name=html.unescape(re.search(r'<h2>(.*?)</h2>',cs).group(1))
    sar=html.unescape(re.sub(r'<[^>]+>','',re.search(r'<p><b>सार:</b>(.*?)</p>',cs,re.S).group(1))).strip()
    aside=re.search(r'<aside><b>(.*?)</b>(.*?)</aside>',cs,re.S)
    origv=[]
    for c in re.findall(r'<cite>गीता ([\d.\-]+)</cite>',cs):
        a,r=c.split('.'); r=r.split('-'); origv+=[(int(a),x) for x in range(int(r[0]),int(r[-1])+1)]
    mine=[(a,v) for a,v,_ in C[n]['sh']]
    pool=sorted(set(origv+mine+[x for x in EXTRA if x[0]==n]),key=lambda x:x[1])
    d=C[n]; ps=[]
    intro=[{"k":"h","t":"अध्याय का सार"},{"k":"k","t":sar}]+[{"k":"k","t":p} for p in d['prasang']]
    if aside: intro.append({"k":"ex","t":html.unescape(re.sub(r'<[^>]+>','',aside.group(2))).strip(),"h":html.unescape(aside.group(1))})
    ps.append({"id":"parichay","t":"अध्याय-परिचय एवं सार","ref":"अध्याय %d · %s"%(n,name),"b":intro})
    used=set()
    for k,(tt,a0,a1,desc) in enumerate(T[n],1):
        b=[{"k":"k","t":desc}]
        for (a,v) in pool:
            if a0<=v<=a1:
                assert (a,v) in MEAN,(a,v); used.add((a,v))
                b.append({"k":"sh","t":verse(a,v),"h":"श्लोक %d.%d"%(a,v),"r":"श्रीमद्भगवद्गीता %d.%d"%(a,v),"g":1}); b.append({"k":"bh","t":MEAN[(a,v)]})
        ps.append({"id":"t%d"%k,"t":tt,"ref":"श्लोक %d–%d"%(a0,a1) if a0!=a1 else "श्लोक %d"%a0,"b":b})
    miss=[x for x in pool if x not in used]; assert not miss,(n,miss)
    ps.append({"id":"katha","t":"कथाएँ एवं दृष्टान्त","ref":"अध्याय %d"%n,"b":[{"k":"kv","h":t,"t":tx,"r":src} for t,tx,src in d['katha']]})
    ps.append({"id":"mahatva","t":"अध्याय का महत्व","ref":"धार्मिक · आधुनिक · वैज्ञानिक","b":[{"k":"mh","h":"🕉 धार्मिक एवं आध्यात्मिक","t":d['dharmik']},{"k":"mh","h":"🌿 आधुनिक जीवन में","t":d['adhunik']},{"k":"mh","h":"🔬 वैज्ञानिक एवं मनोवैज्ञानिक दृष्टि","t":d['vaigyanik']}]})
    folders.append({"n":"अध्याय %d · %s"%(n,name),"tab":"अध्याय %d"%n,"d":" · ".join(t[0] for t in T[n][:3])+(" …" if len(T[n])>3 else ""),"s":sar,"ps":ps})
# 3. विशेष अध्ययन, आज के लिए
folders.append({"n":"विशेष अध्ययन","tab":"विशेष","d":"स्थितप्रज्ञ · धर्म · राजधर्म · विश्व की हस्तियाँ · टीकाएँ · श्रोताओं के प्रश्न","ps":[{"id":"s%d"%k,"t":title('s%d'%k),"ref":"विशेष अध्ययन","b":[{"k":"raw","t":inner('s%d'%k)}]} for k in range(1,7)]})
folders.append({"n":"आज के लिए","tab":"आज","d":"आज की समस्याएँ और गीता का समाधान · प्रवचन का सुझाया क्रम","ps":[{"id":"p%d"%k,"t":title('p%d'%k),"ref":"भाग ४ · आज के लिए","b":[{"k":"raw","t":inner('p%d'%k)}]} for k in (4,5)]})
json.dump(folders,open('folders.json','w'),ensure_ascii=False)
print(len(folders),sum(len(f['ps']) for f in folders),'prasang', sum(1 for f in folders for p in f['ps'] for b in p['b'] if b['k']=='sh'),'shlok')
