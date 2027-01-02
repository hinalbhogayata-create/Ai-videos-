#!/usr/bin/env python3
"""स्तोत्ररत्नावली (गीता प्रेस) से मिलाए गए स्तोत्र → पूजा-पद्धति के खाली विषयों में (idempotent)"""
import sys,os,json,glob
G=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__))
MAP={'७१.':'sankat','७३.':'bhagavati','७५.':'madhur','७६.':'shivmanas','७७.':'shivasht','७८.':'bhavani','८१.':'sarasvati','७४.':'bhairav','७९.':'linga','९९.':'mahimna','८२.':'shrisukta','८०.':'kanak','८४.':'aditya','९८.':'chakshushi','८५.':'adityas','८६.':'chandra','८७.':'angarak','८८.':'budha','८९.':'guru','९०.':'shukra','९१.':'shani','९२.':'rahu','९३.':'ketu'}
def parse(k):
    L=open(f'{H}/{k}.txt',encoding='utf-8').read().split('\n');meta={};V=[];cur=None;mode=None
    for l in L:
        if l.startswith('#'):
            a,_,b=l[1:].partition(' ');meta[a]=b.strip();continue
        if l=='@':cur={'s':[],'h':[]};V.append(cur);mode='s';continue
        if l=='=':mode='h';continue
        if cur is not None and l.strip():cur[mode].append(l.strip())
    return meta,V
p=G+'/granthalaya/puja-paddhati/index.html';s=open(p,encoding='utf-8').read()
i=s.find('const DAYS=')+11;D,e=json.JSONDecoder().raw_decode(s[i:]);n=0
for d in D:
    for ps in d['ps']:
        k=next((v for pre,v in MAP.items() if ps['t'].startswith(pre)),None)
        if not k:continue
        m,V=parse(k);src=m['src'];short=src.split(' · ')[0]
        b=[{'k':'lbl','t':'पाठ-आधार: '+src}]
        if m.get('note'):b.append({'k':'n','t':m['note']})
        for j,v in enumerate(V,1):
            b.append({'k':'sh','g':1,'t':'\n'.join(v['s']),'r':short+' · श्लोक '+str(j)})
            if v['h']:b.append({'k':'bh','t':m.get('hl','हिन्दी अनुवाद (गीता प्रेस)')+': '+' '.join(v['h'])})
        if m.get('end'):b.append({'k':'lbl','t':m['end']})
        ps['b']=b
        base=ps.get('ref','').split(' · पाठ:')[0].replace(' · पाठ जुड़ना बाकी','')
        bk=src.split(',')[0].split(' · ')[0]
        bk=bk+')' if bk.count('(')>bk.count(')') else bk
        ps['ref']=base+' · पाठ: '+bk;n+=1
js=json.dumps(D,ensure_ascii=False,separators=(',',':'))
assert '</script' not in js
s=s[:i]+js+s[i+e:]
open(p,'w',encoding='utf-8').write(s);print('stotra_sr',n)
