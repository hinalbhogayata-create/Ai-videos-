"""BPHS अ.५२–६० (विंशोत्तरी अन्तर्दशाफल) → {महादशा:{अन्तर्दशा:[पंक्तियाँ]}} ; sa.wikisource पाठ यथावत् (केवल ‖ → ॥)"""
import re,json,os,glob
D=os.path.dirname(os.path.abspath(__file__))
CH={52:'Sun',53:'Moon',54:'Mars',55:'Rahu',56:'Jupiter',57:'Saturn',58:'Mercury',59:'Ketu',60:'Venus'}
NM=[('Sun',r'सूर्य|भानौ|रवौ|भास्कर|अर्के|दिनेश|सवितु'),('Moon',r'चन्द्र|शशि|इन्दौ|विधौ|सोमे'),('Mars',r'भौमे|कुजे|मङ्गले|अङ्गारके|भूसुते|भूमिजे'),('Rahu',r'राहौ|अगौ|तमसि'),('Jupiter',r'जीवे|गुरौ|गुरोः|बृहस्पतौ|सुरेज्ये|वाचस्पतौ'),('Saturn',r'मन्दे|शनौ|शनेः|सौरे|शनैश्चरे'),('Mercury',r'सौम्ये|बुधे|ज्ञे'),('Ketu',r'केतौ|शिखिनि'),('Venus',r'शुक्रे|भृगौ|सिते|भार्गवे')]
D2='०१२३४५६७८९'
out={}
for n,md in CH.items():
    f=D+f'/ad_src/bphs{n}.txt'
    if not os.path.exists(f):continue
    s=open(f,encoding='utf-8').read();s=s[s.find('<pre>')+5:s.find('</pre>')]
    L=[l.strip() for l in s.split('\n') if l.strip() and not l.strip().startswith('अथ ')]
    L=[re.sub(r'\s*\|\|\s*(\d+)\s*\|\|\s*$',lambda k:' ॥ '+''.join(D2[int(c)] for c in k.group(1))+' ॥',l).replace(' |',' ।').replace('||','॥') for l in L]
    seg={md:[]};cur=md
    for l in L:
        m=re.search(r'न्तर्गते\s*(\S+)',l)
        if m:
            w=m.group(1);who=next((p for p,rx in NM if re.match(rx,w)),None)
            if who:cur=who;seg.setdefault(cur,[])
        seg[cur].append(l)
    out[md]=seg
    print(n,md,{k:len(v) for k,v in seg.items()})
json.dump(out,open(D+'/bphs_ad.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
