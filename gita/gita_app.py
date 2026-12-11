import re,json
S='/tmp/claude-0/s/678153769850/scratchpad/gita'
B=open('/home/user/Ai-videos-/bhagavat/index.html').read()
F=json.load(open(S+'/folders.json'))
p=B.replace('<title>श्रीमद् भागवत सप्ताह अध्ययन · Niyati ग्रंथालय</title>','<title>श्रीमद्भगवद्गीता प्रवचन पोथी · Niyati ग्रंथालय</title>')
# remove poster
p=re.sub(r'<figure class="poster">.*?</figure>\n?','',p,flags=re.S)
p=re.sub(r'<header class="band hero">.*?</header>','''<header class="band hero">
  <div class="om">॥ श्रीकृष्णाय नमः ॥</div>
  <h1>श्रीमद्भगवद्गीता</h1>
  <p>प्रवचन पोथी — अठारह अध्याय, विषयवार प्रसंग, श्लोक, कथाएँ और महत्व</p>
</header>''',p,flags=re.S)
p=p.replace('<p class="title">श्रीमद् भागवत महापुराण</p>','<p class="title">गीता सुगीता कर्तव्या</p>')
p=re.sub(r'<div class="note">.*?</div>','<div class="note">आधार: गीता प्रेस (गोरखपुर) पाठ-क्रम — 18 अध्याय, 700 श्लोक। हर अध्याय में विषयवार प्रसंग, मूल श्लोक, सरल हिंदी अर्थ, कथाएँ/दृष्टान्त और धार्मिक, आधुनिक एवं वैज्ञानिक महत्व। कथाओं के साथ उनका आधार-स्रोत दिया गया है।</div>',p,count=1,flags=re.S)
p=re.sub(r'<footer class="band">.*?</footer>','<footer class="band">॥ यत्र योगेश्वरः कृष्णो यत्र पार्थो धनुर्धरः। तत्र श्रीर्विजयो भूतिर्ध्रुवा नीतिर्मतिर्मम ॥</footer>',p,count=1,flags=re.S)
# data
lines=p.split('\n'); k=[i for i,l in enumerate(lines) if l.startswith('const DAYS=')][0]
lines[k]='const DAYS='+json.dumps(F,ensure_ascii=False,separators=(',',':'))+';'
p='\n'.join(lines)
R=[('const L=DAYS.length-1, ORDER=[L,...DAYS.slice(0,L).map((_,i)=>i)];','const L=DAYS.length, ORDER=DAYS.map((_,i)=>i);'),
("const tabOf=(d,i)=>d.tab||('दिन '+(i+1)), unit=i=>DAYS[i].tab?'स्तोत्र':'प्रसंग';","const tabOf=(d,i)=>d.tab, unit=i=>'प्रसंग';"),
('match(/^day-(\\d)(?:-([a-z-]+))?$/)','match(/^day-(\\d+)(?:-([a-z0-9-]+))?$/)'),
('const L=DAYS.length, ORDER','while(C.length<DAYS.length)C.push(C[C.length%8]);\nconst L=DAYS.length, ORDER'),
('<h2 class="sec-title">${d.n}</h2><p class="sub">${d.d}</p>','<h2 class="sec-title">${d.n}</h2><p class="sub">${d.s||d.d}</p>'),
('if(i<0||i>L){home();return}','if(i<0||i>=L){home();return}'),
('${i<L-1?`<button data-go="day-${i+2}">','${i<L-1?`<button data-go="day-${i+2}">'),
('<button data-go="">सप्ताह</button>','<button data-go="">गीता</button>'),
('placeholder="प्रसंग खोजें — जैसे अजामिल, ध्रुव, सुदामा"','placeholder="खोजें — जैसे स्थितप्रज्ञ, कर्मयोग, विश्वरूप, 2.47"'),
("if(b.k==='h')return","if(b.k==='raw')return `<div class=\"raw\">${b.t}</div>`;\n if(b.k==='mh')return `<div class=\"mhb\"><span class=\"tag\">${esc(b.h)}</span>${para(b.t)}</div>`;\n if(b.k==='h')return"),
('<span class="tag">अन्य स्रोतों से — कथा-विस्तार</span>','<span class="tag">${esc(b.h||\'कथा\')}</span>'),
]
for a,b in R:
    assert a in p,a; p=p.replace(a,b)
# home heading line
h=re.search(r'app.innerHTML=`<h2 class="sec-title">सप्ताह कथा — सात दिन</h2><p class="sub">.*?</p>',p).group(0)
p=p.replace(h,'app.innerHTML=`<h2 class="sec-title">अठारह अध्याय</h2><p class="sub">पहले प्रस्तावना, फिर अध्यायवार फ़ोल्डर — हर अध्याय में उसके विषय (प्रसंग), श्लोक-अर्थ, कथाएँ और महत्व; अंत में विशेष अध्ययन</p>')
# search: also match verse refs
p=p.replace("d.ps.filter(p=>(p.t+p.b.map(x=>x.t).join(' ')).includes(q))","d.ps.filter(p=>(p.t+' '+p.ref+' '+p.b.map(x=>(x.r||'')+' '+(x.h||'')+' '+x.t.replace(/<[^>]+>/g,'')).join(' ')).includes(q))")
# kv cite line: show आधार
CSS='''
.raw blockquote{position:relative;margin:22px 0 14px;padding:22px 18px 16px;border-radius:12px;background:var(--paper);border:1px solid var(--line);border-left:5px solid var(--saffron,#8a1c14);font:clamp(21px,5.2vw,28px)/1.9 "Sahitya","Tiro Devanagari Sanskrit",serif;color:var(--maroon);text-align:center;overflow-wrap:anywhere}
.raw blockquote cite{display:block;margin-top:8px;font:600 14px "Noto Serif Devanagari",serif;color:var(--muted);font-style:normal}
.raw p{font-size:19px;line-height:1.95;text-align:justify}
.raw p.ar{border-left:3px solid var(--gold);padding:4px 0 4px 16px;margin:0 0 20px}
.raw p.note{font-size:16px;color:var(--muted)}
.raw aside{display:block;margin:10px 0 20px;padding:14px 16px;border-radius:6px;background:light-dark(#e9f6ea,#16301c);color:light-dark(#173d1c,#dff3e1);border:1px solid light-dark(#9fd0a4,#3f7a49);border-left:4px solid #2e7d32;font-size:18.5px;line-height:1.9}
.raw aside b{display:block;color:light-dark(#2e7d32,#9be3a2);font-size:14px;letter-spacing:.04em;margin-bottom:4px}
.raw h3{font:clamp(22px,3vw,28px)/1.35 "Tiro Devanagari Sanskrit",serif;color:var(--maroon);text-align:center;margin:36px 0 14px}
.raw h3::after{content:"";display:block;width:90px;height:2px;margin:10px auto 0;background:linear-gradient(90deg,transparent,var(--gold),transparent)}
.raw li{font-size:18.5px;line-height:1.9;margin-bottom:6px}
.raw .tw{overflow-x:auto;margin:14px 0 20px}
.raw table{border-collapse:collapse;width:100%;font-size:16px;line-height:1.6}
.raw th,.raw td{border:1px solid var(--line);padding:8px 10px;vertical-align:top;text-align:left}
.raw th{background:var(--accent-soft);color:var(--maroon)}
.mhb{margin:14px 0 18px;padding:14px 16px;border-radius:12px;background:var(--paper);border:1px solid var(--line);border-top:4px solid var(--gold)}
.mhb .tag{display:block;font:700 16px "Noto Serif Devanagari",serif;color:var(--maroon);margin-bottom:6px}
.mhb p{font-size:18.5px;line-height:1.9;margin:0 0 8px;text-align:justify}
.shlok.sh .tag{white-space:nowrap}
'''
p=p.replace('</style>\n</head>',CSS+'</style>\n</head>',1)
assert 'poster' not in p.split('<body>')[1].split('<script>')[0]
open(S+'/app.html','w').write(p); print(len(p))
