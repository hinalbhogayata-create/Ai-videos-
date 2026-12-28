#!/usr/bin/env python3
"""granthalaya/subhashit-ratna-bhandagar/ — सुभाषितरत्नभाण्डागारम्: प्रकरण → विषय-फ़ोल्डर → मूल श्लोक + शब्दार्थ + भावार्थ।
ढाँचा: granthalaya/shrimad-bhagavat/index.html (ताला, मेनू, रेंडरर) से; डेटा: data/d*.txt
डेटा-प्रारूप (हर पंक्ति):  @day|नाम|विवरण[|tab]   @p|id|शीर्षक|सन्दर्भ   k|कथा   h|शीर्षक   l|वक्ता
  s|स्क.अ.श्लो|पाठ (अर्धाली ' / ' से)   w|पद=अर्थ; पद=अर्थ   b|भावार्थ   t|टीका/प्रमाण   n|नोट
Usage: build.py <gh-pages worktree>"""
import sys, os, re, json, glob
H = os.path.dirname(os.path.abspath(__file__)); G = sys.argv[1]
D = '०१२३४५६७८९'; dv = lambda x: ''.join(D[int(c)] if c.isdigit() else c for c in str(x))
DAYS = []; P = None; last = None
for f in sorted(glob.glob(f'{H}/data/d*.txt'), key=lambda x: int(re.search(r'd(\d+)', os.path.basename(x)).group(1))):
    for ln in open(f, encoding='utf-8'):
        ln = ln.rstrip('\n')
        if not ln.strip() or ln.startswith('#'): continue
        tag, _, v = ln.partition('|')
        if tag == '@day':
            x = v.split('|'); d = {'n': x[0], 'd': x[1], 'ps': []}
            if len(x) > 2 and x[2]: d['tab'] = x[2]
            DAYS.append(d)
        elif tag == '@p':
            i, t, r = v.split('|'); P = {'id': i, 't': t, 'ref': r, 'b': []}; DAYS[-1]['ps'].append(P)
        elif tag == 's':
            r, t = v.split('|', 1)
            last = {'k': 'sh', 't': t.replace(' / ', '\n').strip(), 'g': 1, 'r': 'सुभाषितरत्नभाण्डागार ' + dv(r) if r[0].isdigit() else r}
            P['b'].append(last)
        elif tag == 'w': last['w'] = [p.split('=', 1) for p in v.split('; ') if '=' in p]
        elif tag == 't': last['tk'] = v
        elif tag == 'b': P['b'].append({'k': 'bh', 't': v})
        elif tag == 'k': P['b'].append({'k': 'k', 't': v})
        elif tag == 'h': P['b'].append({'k': 'h', 't': v})
        elif tag == 'l':  # वक्ता — डेटा में श्लोक के बाद लिखा, पर दिखे श्लोक से पहले
            if P['b'] and P['b'][-1] is last: P['b'].insert(len(P['b']) - 1, {'k': 'lbl', 't': v})
            else: P['b'].append({'k': 'lbl', 't': v})
        elif tag == 'n': P['b'].append({'k': 'n', 't': v})
        else: raise SystemExit(f'bad line in {f}: {ln[:60]}')
# ---- पूरे ग्रन्थ का स्वचालित (दो-OCR मिलान) पाठ: प्रकरण → विषय-फ़ोल्डर ----
PRN = {1: ('मङ्गलाचरणप्रकरणम्', 'परब्रह्म, देवता, अवतार, कवि-प्रशंसा'), 2: ('सामान्यप्रकरणम्', 'सज्जन, दुर्जन, विद्या, धन, मित्र आदि'), 3: ('राजप्रकरणम्', 'राजा, राजनीति, सेवक, युद्ध'),
       4: ('चित्रप्रकरणम्', 'समस्या, प्रहेलिका, गुप्त-च्युतक चित्रकाव्य'), 5: ('अन्योक्तिप्रकरणम्', 'सूर्य, चन्द्र, मेघ, पशु-पक्षी, वृक्ष, पञ्चमहाभूत'),
       6: ('नवरसप्रकरणम्', 'शृङ्गार, ऋतु, नायक-नायिका, हास्य, करुण आदि रस'), 7: ('संकीर्णप्रकरणम्', 'वैराग्य, विचार, विविध')}
# स्कैन-पाठ (auto.json) अशोधित है — उपयोगकर्ता-नियम: संदेह वाले श्लोक नहीं रखने; केवल शोधित पाठ प्रकाशित
AU = json.load(open(f'{H}/auto.json', encoding='utf-8')) if os.environ.get('SRB_AUTO') else []
CUR = {'विद्याप्रशंसा': set(range(1, 17)), 'जलम्': {14, 15}}
nd = {}
for d in DAYS:  # हाथ से शोधित (शब्दार्थ-भावार्थ सहित) विषय
    k = 2 if d['n'].startswith('सामान्य') else 5
    for p in d['ps']: p['t'] = p['t'] + ' ✔'; p['ref'] = p['ref'] + ' · शोधित, शब्दार्थ-भावार्थ सहित'
    nd[k] = d['ps']
D7 = []
for k in range(1, 8):
    D7.append({'n': PRN[k][0], 'd': PRN[k][1], 'ps': list(nd.get(k, []))})
used = {}
for i, tp in enumerate(AU):
    vs = tp['v']
    if tp['t'] in CUR: vs = [v for v in vs if v['n'] not in CUR[tp['t']]]
    if not vs: continue
    ttl = tp['t'] + (f' — भाग {tp["part"]}' if tp.get('part') else '')
    bl = [{'k': 'lbl', 't': 'मूल पाठ (स्कैन के दो OCR-पाठों का स्वचालित मिलान — अशोधित; कहीं-कहीं अक्षर-त्रुटि सम्भव)'}]
    for v in vs:
        x = re.sub(r'\s*।\s*', '।\n', v['t'].strip(), count=1).strip()
        bl.append({'k': 'sh', 'g': 1, 't': x + ' ॥' + dv(v['n']) + '॥', 'r': f'{PRN[tp["pr"]][0]}, {tp["t"]} {dv(v["n"])}'})
    D7[tp['pr'] - 1]['ps'].append({'id': f'a{i}', 't': ttl, 'ref': f'{PRN[tp["pr"]][0]} · पृ. {dv(tp["pg"])} · श्लोक {dv(vs[0]["n"])}–{dv(vs[-1]["n"])}', 'b': bl})
# ---- स्कैन-प्रमाणित संस्कृत पाठ (vishvAsa/kAvyam डिजिटल पाठ, satishsanthanam संग्रह MIT के माध्यम से) — केवल वे श्लोक
# जिनका हर शब्द मूल ग्रन्थ के स्कैन-पाठों (1911 व 1952 संस्करण) में मिला (vcheck.py, export_verified.py)।
# उस संग्रह के हिन्दी अर्थ AI (मशीन) से बने हैं, ग्रन्थ के नहीं — इसलिए वे यहाँ नहीं दिखाए जाते।
SK = lambda s: re.sub(r'[^\u0915-\u0939]', '', s)[:14]
MAN = set()
for d in D7:
    for p in d['ps']:
        for b in p['b']:
            if b['k'] == 'sh': MAN.add(SK(b['t']))
VF = json.load(open(f'{H}/srb_verified.json', encoding='utf-8'))
for i, tp in enumerate(VF):
    vs = [v for v in tp['v'] if SK(v['sa']) not in MAN]
    for k in range(0, len(vs), 40):
        part = vs[k:k + 40]
        ttl = tp['t'] + (f' — भाग {dv(k // 40 + 1)}' if len(vs) > 40 else '')
        bl = []
        for v in part:
            x = re.sub(r'।\s*', '।\n', v['sa'].strip(), count=1).strip()
            bl.append({'k': 'sh', 'g': 1, 't': x + ' ॥' + dv(v['n']) + '॥', 'r': f'{PRN[tp["pr"]][0]} · {tp["t"]} · {dv(v["n"])}'})
        D7[tp['pr'] - 1]['ps'].append({'id': f'v{i}-{k // 40}', 't': ttl, 'ref': f'{PRN[tp["pr"]][0]} · श्लोक {dv(part[0]["n"])}–{dv(part[-1]["n"])} · मूल पाठ (भावार्थ शेष)', 'b': bl})
DAYS = [d for d in D7 if d['ps']]
src = open(f'{G}/granthalaya/shrimad-bhagavat/index.html', encoding='utf-8').read()
j = src.find('const DAYS='); _, end = json.JSONDecoder().raw_decode(src[j + 11:])
s = src[:j] + 'const DAYS=' + json.dumps(DAYS, ensure_ascii=False, separators=(',', ':')) + src[j + 11 + end:]
for tid in ('sdData', 'shData'): s = re.sub(r'<script id="%s">.*?</script>' % tid, '', s, flags=re.S)
for tid in ('sdCss', 'shCss'): s = re.sub(r'<style id="%s">.*?</style>' % tid, '', s, flags=re.S)
s = s.replace("function blk(b){return blk0(b)+((b.k==='sh'||b.k==='ad')&&b.r&&window.sdBox?(window.shBox?shBox(b.r):'')+sdBox(b.r):'')}",
  "function blk(b){return blk0(b)+(b.w?wBox(b.w):'')+(b.tk?tBox(b.tk):'')}")
assert 'wBox(b.w)' in s
CSS = ('<style id="svCss">.shb{margin:-6px 0 14px 14px;padding:10px 14px;border-radius:0 12px 12px 0;background:light-dark(#fff8ec,#2a2014);border-left:5px solid #c77700;text-align:left}'
       '.shb .tg,.sdt .tg{display:block;font:700 13px/1.4 "Noto Serif Devanagari",serif;color:light-dark(#8a4b00,#ffc870);margin-bottom:6px}'
       '.shb .pw{display:inline-block;margin:0 14px 6px 0;font:17px/1.7 "Noto Serif Devanagari",serif;color:var(--ink)}'
       '.shb .pw b{font-family:"Tiro Devanagari Sanskrit",serif;color:light-dark(#8e1d12,#ffb38a);font-weight:600}'
       '.shb .cr,.sdt .cr{display:block;font-size:11.5px;color:light-dark(#6b7280,#9aa3b2)}'
       '.sdt{margin:-8px 0 18px 14px;padding:12px 16px 10px;border-radius:0 12px 12px 0;background:light-dark(#f4f8ff,#16233a);border-left:5px solid #2c5aa0;text-align:left}'
       '.sdt .tg{color:light-dark(#1d4580,#9cc0ff)}.sdt .sk{font:18px/1.9 "Tiro Devanagari Sanskrit",serif;color:light-dark(#3a1d12,#ffe9c9);margin:0 0 8px}'
       '.shlok{text-align:center}</style>'
       '<script>function _e(t){return String(t).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;"}[c]})}'
       'function wBox(w){return \'<div class="shb"><span class="tg">📖 शब्दार्थ (संस्कृत पद — हिन्दी अर्थ)</span>\'+w.map(function(p){return \'<span class="pw"><b>\'+_e(p[0])+\'</b> = \'+_e(p[1])+\'</span>\'}).join("")+\'<span class="cr">— पदच्छेद मूल पाठ के अनुसार; अर्थ संस्कृत कोश (अमरकोश आदि) के अनुसार</span></div>\'}'
       'function tBox(t){return \'<div class="sdt"><span class="tg">📜 टीका / प्रमाण</span><p class="sk">\'+_e(t)+\'</p><span class="cr">—  आधार पर संक्षेप</span></div>\'}</script>')
SRCH = (r"""<style id="sqCss">.sqh{margin:6px 0 22px}.sqh h3{font:700 17px/1.4 "Noto Serif Devanagari",serif;color:light-dark(#8a4b00,#ffc870);margin:0 0 10px}
.sqc{display:block;text-decoration:none;color:var(--ink);border:1px solid light-dark(#ecd3a6,#5a4022);border-left:5px solid #c77700;border-radius:12px;padding:10px 14px;margin:0 0 10px;background:light-dark(#fffaf0,#231a10)}
.sqc .f{display:block;font-size:12.5px;color:light-dark(#8a4b00,#ffc870);margin-bottom:4px}.sqc .v{display:block;font:18px/1.75 "Tiro Devanagari Sanskrit",serif;color:light-dark(#3a1d12,#ffe9c9);text-align:center}
.sqc .m{display:block;font-size:15px;line-height:1.7;margin-top:6px}.sqc mark{background:#ffd98a;color:#3a1404;border-radius:3px;padding:0 2px}</style>
<script>var SYN=[["पृथ्वी","पृथिवी","भूमि","धरा","धरणी","वसुधा","वसुमती","मही","काश्यपि","काश्यपी","अवनि","क्षिति","धरित्री","मेदिनी","वसुन्धरा"],["जल","अम्बु","पयः","नीर","वारि","उदक","तोय","सलिल","पानी"],["अग्नि","वह्नि","अनल","पावक","दहन","हुताश","हुतवह","दाव","आग","दीप"],["आकाश","व्योम","गगन","नभ","अम्बर","अन्तरिक्ष","तारापथ"],["वायु","मारुत","पवन","अनिल","समीर","प्रभञ्जन","हवा"],["विद्या","सरस्वती","भारति","भारती","शास्त्र","ज्ञान"],["हंस","मराल","राजहंस"],["सूर्य","भानु","रवि","दिनकर","सविता","भास्कर"],["चन्द्र","चन्द्रमा","शशी","शशि","इन्दु","विधु","ज्योत्स्ना"],["समुद्र","सिन्धु","जलनिधि","सागर","रत्नाकर","अर्णव"],["मित्र","सखा","सुहृद्"],["धन","लक्ष्मी","वित्त","द्रव्य","श्री"]];
function sqTerms(q){q=q.trim();var o=[q];SYN.forEach(function(g){if(g.some(function(w){return w===q||(q.length>1&&w.indexOf(q)===0)||(w.length>2&&q.indexOf(w)===0)}))o=o.concat(g)});return o.filter(function(x,i,a){return x&&a.indexOf(x)===i})}
function sqHits(q,DAYS){if(!q||!q.trim())return "";var T=sqTerms(q),re=new RegExp("("+T.map(function(x){return x.replace(/[.*+?^${}()|[\]\\]/g,"\\$&")}).join("|")+")","g"),R=[];
DAYS.forEach(function(d,i){d.ps.forEach(function(p){p.b.forEach(function(b,k){if(b.k!=="sh")return;var bh=p.b[k+1]&&p.b[k+1].k==="bh"?p.b[k+1].t:"",w=(b.w||[]).map(function(x){return x.join(" ")}).join(" ");
var all=p.t+" "+b.t+" "+w+" "+bh;re.lastIndex=0;if(re.test(all))R.push({i:i,p:p,b:b,bh:bh})})})});
var e=function(x){return String(x).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c]})},hl=function(x){return e(x).replace(re,"<mark>$1</mark>")};
return '<div class="sqh"><h3>🔎 "'+e(q)+'" से सम्बन्धित श्लोक: '+R.length+(T.length>1?' <small style="font-weight:400">(पर्याय भी: '+e(T.slice(1,8).join(", "))+')</small>':'')+'</h3>'+R.slice(0,300).map(function(h){return '<a class="sqc" href="#day-'+(h.i+1)+'-'+h.p.id+'"><span class="f">📁 '+e(h.p.t)+' · '+e(h.b.r||"")+'</span><span class="v">'+hl(h.b.t).replace(/\n/g,"<br>")+'</span>'+(h.bh?'<span class="m"><b>भावार्थ:</b> '+hl(h.bh)+'</span>':'')+'</a>'}).join("")+'</div>'}</script>""")
s = s.replace('</head>', CSS + SRCH + '</head>', 1)
a1 = "const hits=q?DAYS.flatMap((d,i)=>d.ps.filter(p=>(p.t+p.b.map(x=>x.t).join(' ')).includes(q)).map(p=>({p,i}))):[];"
assert a1 in s
s = s.replace(a1, "const hits=q?DAYS.flatMap((d,i)=>d.ps.filter(p=>{const T=sqTerms(q),A=p.t+' '+p.b.map(x=>x.t+' '+(x.w||[]).map(y=>y.join(' ')).join(' ')).join(' ');return T.some(t=>A.includes(t))}).map(p=>({p,i}))):[];")
a2 = 'aria-label="प्रसंग खोजें"></form>'
assert a2 in s
s = s.replace(a2, 'aria-label="श्लोक खोजें"></form>${q?sqHits(q,DAYS):\'\'}')
s = s.replace('placeholder="प्रसंग खोजें — जैसे', 'placeholder="शब्द लिखें — जैसे पृथ्वी,')
# पाठ-परिवर्तन
rep = [('<title>श्रीमद् भागवत सप्ताह अध्ययन', '<title>सुभाषितरत्नभाण्डागारम्'),
       ('<h1>श्रीमद् भागवत सप्ताह अध्ययन</h1>', '<h1>सुभाषितरत्नभाण्डागारम्</h1>'),
       ('<p>सप्ताह कथा — सात दिन, प्रसंगवार श्लोक और उदाहरण</p>', '<p>संस्कृत सुभाषितों का रत्न-भण्डार — प्रकरण → विषय (फ़ोल्डर) → मूल श्लोक, शब्दार्थ एवं भावार्थ</p>'),
       ('<p class="title">श्रीमद् भागवत महापुराण</p>', '<p class="title">सुभाषितरत्नभाण्डागारम्</p>'),
       ('सप्ताह कथा — सात दिन</h2>', 'प्रकरण एवं विषय</h2>'),
       ('पुस्तक के क्रम से — पहले मंगलाचरण एवं स्तोत्र, फिर सात दिवस।', 'मूल ग्रन्थ के क्रम से — प्रकरण चुनें, फिर विषय-फ़ोल्डर खोलें।'),
       ('>सप्ताह</button>', '>प्रकरण</button>'),
       ("/^day-(\\d)(?:-([a-z-]+))?$/", "/^day-(\\d+)(?:-([a-z0-9-]+))?$/"),
       ("unit=i=>DAYS[i].tab?'स्तोत्र':'प्रसंग'", "unit=i=>'विषय'"),
       ("tabOf=(d,i)=>d.tab||('दिन '+(i+1))", "tabOf=(d,i)=>d.tab||('प्रकरण '+(i+1))"),
       ('पृथ्वी, अजामिल, ध्रुव, सुदामा', 'पृथ्वी, जल, अग्नि, आकाश, विद्या, हंस'),
       ('॥ श्री गणेशाय नमः ॥</div>\n  <h1>', '॥ श्री गणेशाय नमः ॥ श्री सरस्वत्यै नमः ॥</div>\n  <h1>')]
for a, b in rep:
    if a in s: s = s.replace(a, b)
    else: print('WARN not found:', a[:50])
s = re.sub(r'<div class="note">.*?</div>', '<div class="note">मूल पाठ: सुभाषितरत्नभाण्डागारम् (सं. काशीनाथ पाण्डुरङ्ग परब; निर्णयसागर प्रेस, बम्बई) — मुद्रित संस्करण के स्कैन से, दो पाठों (पुराना OCR व नया संस्कृत OCR) का मिलान करके शुद्ध किया गया। शब्दार्थ एवं भावार्थ: मूल श्लोक के अनुसार संक्षिप्त हिन्दी (ग्रन्थ में हिन्दी टीका नहीं है)। यहाँ केवल वे श्लोक हैं जिनका प्रत्येक शब्द मूल ग्रन्थ (निर्णयसागर, 1911 व 1952 संस्करण) के स्कैन से मिलान में मिला; संदेह वाले श्लोक नहीं रखे। ✔ वाले विषयों में शब्दार्थ-भावार्थ है; अन्य विषयों में अभी केवल मूल श्लोक है, भावार्थ क्रमशः जुड़ेगा। मूल पाठ का डिजिटल स्रोत: vishvAsa/kAvyam (satishsanthanam संग्रह, MIT लाइसेंस)।</div>', s, count=1, flags=re.S)
s = re.sub(r'<footer class="band">॥ नामसङ्कीर्तनं.*?</footer>', '<footer class="band">॥ पृथिव्यां त्रीणि रत्नानि जलमन्नं सुभाषितम् ।<br>मूढैः पाषाणखण्डेषु रत्नसंज्ञा विधीयते ॥</footer>', s, count=1, flags=re.S)
s = re.sub(r'<figure class="poster">.*?</figure>', '', s, count=1, flags=re.S)
C9 = '["#1f4f6b","#2f5240","#6e5418","#7a3b1e","#4a3466","#24425f","#6a2440","#5c4a2a","#3d3a6b"]'
s = re.sub(r'const C=\[[^\]]*\];', 'const C=' + C9 + ';', s, count=1)
out = f'{G}/granthalaya/subhashit-ratna-bhandagar'; os.makedirs(out, exist_ok=True)
for fn in ('app.webmanifest', 'guruji-cutout.webp'):
    p = f'{G}/granthalaya/shrimad-bhagavat/{fn}'
    if os.path.exists(p): open(f'{out}/{fn}', 'wb').write(open(p, 'rb').read())
open(f'{out}/index.html', 'w', encoding='utf-8').write(s)
nsh = sum(1 for d in DAYS for p in d['ps'] for b in p['b'] if b['k'] == 'sh')
nps = sum(len(d['ps']) for d in DAYS)
gi = f'{G}/granthalaya/index.html'; g = open(gi, encoding='utf-8').read()
g = re.sub(r'<a class="bk" href="subhashit-ratna-bhandagar/">.*?</a>', '', g, flags=re.S)
m = re.search(r'<a class="bk" href="bhaktamal/">(.*?)</a>', g, flags=re.S)
if m:
    card = (f'<a class="bk" href="subhashit-ratna-bhandagar/"><span class="i">सु</span><span><b>सुभाषितरत्नभाण्डागारम्</b><small>संस्कृत सुभाषित · विषयवार फ़ोल्डर · {nps} विषय · {nsh} श्लोक · ७ प्रकरण · खोज</small>'
            '<span class="tg app">ऐप</span><span class="tg">ऑफ़लाइन</span><span class="tg">सुभाषित</span></span></a>')
    g = g[:m.end()] + card + g[m.end():]
open(gi, 'w', encoding='utf-8').write(g)
print('built subhashit', len(s) // 1024, 'KB · days', len(DAYS), '· prasang', nps, '· shlok', nsh, '· card', bool(m))
