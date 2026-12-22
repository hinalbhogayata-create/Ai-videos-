#!/usr/bin/env python3
"""श्रीचक्र नित्यार्चन (दोनों पेज: shrichakra-nityarchan, shrichakra-anukramanika) — आचार्य जी के सुझाव:
१. अनुक्रमणिका पेज: देवी का चित्र ऊपर, गुरुजी का चित्र नीचे;
२. आचमन: "ॐ केशवाय नमः स्वाहा" आदि;
३. यागमन्दिर प्रवेश के मन्त्र बड़े व हाईलाइट, द्वार का चित्र छोटा;
४. गुरुपादुका में विमर्शानन्दनाथ, याकिन्यम्बानन्दनाथ, षोडशानन्दनाथ हाईलाइट;
५. सङ्कल्प (११) व देव्यष्टाङ्ग मानस सङ्कल्प (१२): UK समय से तिथि, वार, नक्षत्र आदि अपने-आप, अलग रंग में;
६. देहरक्षा: शरीर वाला चित्र हटाया, केवल मन्त्र;
७. वह्निप्राकार: "ठः" व "र" की गिनती;
८. नीचे का "⋯" मेनू अगले-चरण बटन को न ढके।
Idempotent; runs after claude_export/build.py. Usage: patch2.py <gh-pages worktree>"""
import os, re, sys
G = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
PK = open(os.path.join(HERE, '..', 'panchang', 'pk.js'), encoding='utf-8').read()

CSS = '''<style id="scp2">
.ygm{font-size:1.2em!important;line-height:1.75!important;background:#fff1d0;border-left:6px solid #c0430a;border-radius:12px;padding:10px 14px!important;color:#7b1e1e!important}
.ygm b{color:#a3141c!important}
.ygm~.fig svg{max-width:60%!important;height:auto!important}
mark.gpn{background:linear-gradient(transparent 8%,#ffe08a 8%,#ffd25e 92%,transparent 92%);color:#7a0c0c;font-weight:800;padding:0 3px;border-radius:4px}
.skA{color:#0b6b3a!important;background:#e3f4e8;border-radius:5px;padding:0 3px;font-weight:700}
.skN{display:block;margin:6px 0 8px;padding:6px 10px;border-radius:10px;background:#e8f5ec;border:1px solid #9fd3ad;color:#0b5a32;font:600 14.5px/1.5 Mukta,system-ui,sans-serif}
.cnt{color:#b35300;font:700 .78em Mukta,system-ui,sans-serif;white-space:nowrap}
.nbar{pointer-events:none!important}.nbar>*{pointer-events:auto}
main{padding-bottom:72px}
.snav{padding-bottom:calc(62px + env(safe-area-inset-bottom))!important}
</style>'''

def blk(s, title):
    i = s.find(title)
    if i < 0: return None
    j = s.find('<h3 class="band"', i + len(title))
    return i, (j if j > 0 else len(s))

def within(s, title, fn):
    r = blk(s, title)
    if not r: return s
    i, j = r
    return s[:i] + fn(s[i:j]) + s[j:]

def div_end(s, i):
    d = 0
    for t in re.finditer(r'<div\b|</div>', s[i:]):
        d += 1 if t.group(0).startswith('<div') else -1
        if d == 0: return i + t.end()
    return len(s)

FILL = r'''<script id="scp2js">if(!window.PK){%s}
(function(){var P=window.PK;if(!P)return;
var NIT=['कामेश्वरी','भगमालिनी','नित्यक्लिन्ना','भेरुण्डा','वह्निवासिनी','महावज्रेश्वरी','शिवदूती','त्वरिता','कुलसुन्दरी','नित्या','नीलपताका','विजया','सर्वमङ्गला','ज्वालामालिनी','चित्रा'];
function civ(ms){var o={};new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/London',hourCycle:'h23',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit'}).formatToParts(new Date(ms)).forEach(function(p){o[p.type]=p.value});return o}
function run(){var now=Date.now(),o=civ(now),c;try{c=P.compute(now,{y:+o.year,m:+o.month,d:+o.day},51.5072,-0.1276)}catch(e){return}
 var pk=c.paksha?'कृष्ण':'शुक्ल',ti=c.tithiIdx,nit=ti<15?NIT[ti]:NIT[29-ti>14?14:29-ti];
 var V={samv:c.sakaName+'नामसंवत्सरे',ayana:c.ayana,ritu:c.ritu+'ऋतौ',masa:(c.adhik?'अधिक':'')+c.masa+'मासे',paksha:pk+'पक्षे',tithi:c.tithiLoc+' तिथौ',vaar:c.vaar+'वासरे',naks:c.naks+'नक्षत्रे',
  moon:c.moonR+'राशिस्थिते',sun:c.sunR+'राशिस्थिते',jup:c.jupR+'राशिस्थिते',
  ritu2:c.ritu+'-ऋतौ',nit:nit+'-तिथिनित्यायां',naks2:c.naks+'-नक्षत्रे',yoga2:c.yoga+'-योगे',kar2:c.kar1+'-करणे'};
 document.querySelectorAll('.skA').forEach(function(e){var k=e.getAttribute('data-k');if(V[k])e.textContent=V[k]});
 var t=o.day+'-'+o.month+'-'+o.year+' · '+o.hour+':'+o.minute+' (UK समय)';
 document.querySelectorAll('.skN').forEach(function(e){e.innerHTML='🇬🇧 आज का पञ्चाङ्ग — '+t+': <b>'+pk+' '+c.tithi+'</b>, <b>'+c.vaarN+'</b>, <b>'+c.naks+'</b> नक्षत्र'+(e.getAttribute('data-n')?' · तिथि-नित्या: <b>'+nit+'</b>':'')+'<br><small>हरे रंग के शब्द UK समय से अपने-आप भरे गए हैं — समय के साथ बदलते रहते हैं।</small>'})}
run();setInterval(run,60000);document.addEventListener('visibilitychange',function(){if(!document.hidden)run()})})();</script>'''

S11 = [('अमुकनामसंवत्सरे', 'samv'), ('अमुकायने', 'ayana'), ('अमुकऋतौ', 'ritu'), ('अमुकमासे', 'masa'), ('अमुकपक्षे', 'paksha'),
       ('अमुकतिथौ', 'tithi'), ('अमुकवासरे', 'vaar'), ('अमुकनक्षत्रे', 'naks')]
S12 = [('अमुक-ऋतौ', 'ritu2'), ('अमुक-तिथिनित्यायां', 'nit'), ('अमुक-नक्षत्रे', 'naks2'), ('अमुक-योगे', 'yoga2'), ('अमुक-करणे', 'kar2')]

def patch(path, anuk):
    s = open(path, encoding='utf-8').read()
    if 'id="scp2"' in s: s = re.sub(r'<style id="scp2">.*?</style>', '', s, flags=re.S)
    s = s.replace('</head>', CSS + '</head>', 1)
    # १. देवी ऊपर, गुरुजी नीचे (अनुक्रमणिका)
    if anuk and 'data-gmv="1"' not in s:
        i = s.index('<header class="ghero">'); j = s.index('</header>', i) + 9
        gh = s[i:j]; s = s[:i] + s[j:]
        k = s.index('<div class="orn">✿ ❁ ✿ ❁ ✿</div>')
        s = s[:k] + gh.replace('class="ghero"', 'class="ghero" data-gmv="1" style="margin-top:14px"') + '\n' + s[k:]
        s = s.replace('</head>', '<style>.gph{width:min(42vw,160px)!important}.ghero{padding:12px!important;gap:10px!important}.gn{font-size:clamp(20px,4.6vw,26px)!important}</style></head>', 1)
    # २. आचमन
    s = s.replace('ॐ केशवाय स्वाहा । ॐ नारायणाय स्वाहा । ॐ माधवाय स्वाहा ।', 'ॐ केशवाय नमः स्वाहा । ॐ नारायणाय नमः स्वाहा । ॐ माधवाय नमः स्वाहा ।')
    # ३. यागमन्दिर प्रवेश
    def yg(b):
        b = b.replace('<p class="pr"><b>१. ॐ ऐं ह्रीं श्रीं भं भद्रकाल्यै', '<p class="pr ygm"><b>१. ॐ ऐं ह्रीं श्रीं भं भद्रकाल्यै', 1)
        b = b.replace('<div class="fig ygfig">', '<div class="fig">')
        return b
    s = within(s, '✿ ४. यागमन्दिर प्रवेशः', yg)
    # ४. गुरुपादुका नाम
    for n in ('विमर्शानन्दनाथ', 'याकिन्यम्बानन्दनाथ', 'षोडशानन्दनाथ'):
        s = re.sub(r'(?<!class="gpn">)(?<![="\w])' + n, '<mark class="gpn">' + n + '</mark>', s)
        s = re.sub(r'(<[^>]*?)<mark class="gpn">' + n + '</mark>', r'\1' + n, s)  # attributes में नहीं
    # ५. सङ्कल्प
    def sk(lst, note):
        def f(b):
            if 'class="skN"' not in b:
                k = b.index('</h3>') + 5
                b = b[:k] + '<div class="skN"' + (' data-n="1"' if note else '') + '></div>' + b[k:]
            for a, key in lst:
                b = b.replace(a, '<span class="skA" data-k="' + key + '">' + a + '</span>', 1) if ('data-k="' + key + '"') not in b else b
            if not note:
                b = re.sub(r'(?<!data-k="moon">)अमुकराशिस्थिते श्रीचन्द्रे', '<span class="skA" data-k="moon">अमुकराशिस्थिते</span> श्रीचन्द्रे', b, count=1)
                b = re.sub(r'(?<!data-k="sun">)अमुकराशिस्थिते श्रीसूर्ये', '<span class="skA" data-k="sun">अमुकराशिस्थिते</span> श्रीसूर्ये', b, count=1)
                b = re.sub(r'(?<!data-k="jup">)अमुकराशिस्थिते देवगुरौ', '<span class="skA" data-k="jup">अमुकराशिस्थिते</span> देवगुरौ', b, count=1)
            return b
        return f
    s = within(s, '✿ ११. सङ्कल्पः', sk(S11, False))
    s = within(s, '✿ १२. देव्यष्टाङ्ग मानस सङ्कल्पः', sk(S12, True))
    if 'id="scp2js"' in s: s = re.sub(r'<script id="scp2js">.*?</script>', '', s, flags=re.S)
    s = s.replace('</body>', FILL % PK + '</body>', 1)
    # ६. देहरक्षा का चित्र हटाएँ
    def dr(b):
        i = b.find('<div class="fig')
        return b if i < 0 else b[:i] + b[div_end(b, i):]
    s = within(s, '✿ १५. देहरक्षा', dr)
    # ७. ठः / र की गिनती
    DV = str.maketrans('0123456789', '०१२३४५६७८९')
    def cnt(b):
        if 'class="cnt"' in b: return b
        b = re.sub(r'(?<![\u0900-\u097F])((?:ठः ){2,}ठः)', lambda m: m.group(1) + ' <span class="cnt">(ठः × ' + str(len(m.group(1).split())).translate(DV) + ' बार)</span>', b, count=1)
        b = re.sub(r'(?<![\u0900-\u097F])((?:र ){2,}र)(?= )', lambda m: m.group(1) + ' <span class="cnt">(र × ' + str(len(m.group(1).split())).translate(DV) + ' बार)</span>', b, count=1)
        return b
    s = within(s, '✿ १६. वह्निप्राकार', cnt)
    open(path, 'w', encoding='utf-8').write(s)
    return s

for slug, anuk in (('shrichakra-anukramanika', True), ('shrichakra-nityarchan', False)):
    s = patch(f'{G}/granthalaya/{slug}/index.html', anuk)
    print(slug, 'gpn', s.count('class="gpn"'), 'skA', s.count('class="skA"'), 'cnt', s.count('class="cnt"'), 'ygm', s.count('ygm"'))
