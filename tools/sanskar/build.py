#!/usr/bin/env python3
"""Build granthalaya/sanskar-paddhati/ — संस्कार प्रयोग पद्धति (मुहूर्त सहित), an app-style locked granth:
every sanskar with नियम, मुहूर्त finder (namkaran/lib/muhurta.js engine), विधि and सामग्री.
Book text: granth-src/shishu-sanskar/text1-3.md (श्रीनैमित्तिककर्मप्रकाश pp.202-207).
Also writes redirect pages for the old granthalaya/shishu-sanskar/ and /namkaran/ URLs.
Usage: build.py <gh-pages worktree> <dev repo>"""
import sys, os, re, json, shutil, html as H
G, DEV = sys.argv[1], sys.argv[2]
sys.path.insert(0, DEV + '/tools/panchang'); import skp
LEKH = r'''<div class="mbox lkf"><p class="lkh">✍️ नामकरण में थाली पर लिखे जाने वाले चार नाम और जन्म-पञ्चाङ्ग — शिशु का नया नाम भरें, बाकी सब अपने-आप बनेगा; फिर PDF भेजें।</p><button type="button" class="lkrs" id="lkReset">↺ रीसेट — सब खाली करें</button><div class="mf">
<label class="full"><span>शिशु का नया नाम <small>(व्यावहारिक नाम)</small></span><input id="lkN" type="text" placeholder="जैसे: भाविका, भार्गव"></label>
<label><span>शिशु</span><select id="lkG"><option value="b">बालक (पुत्र)</option><option value="f">बालिका (पुत्री)</option></select></label>
<label><span>कुलदेवता / इष्टदेव</span><input id="lkK" type="text" list="kdl" placeholder="जैसे: कृष्ण, अम्बा"></label>
<label><span>गोत्र</span><input id="lkO" type="text" placeholder="जैसे: कश्यप, भारद्वाज"></label>
<label><span>जन्म तारीख</span><input id="lkD" type="date"></label>
<label><span>जन्म समय</span><input id="lkT" type="time"></label>
<label class="full"><span>जन्म स्थान <small>(सूची से चुनें)</small></span><input id="lkP" type="text" placeholder="जैसे: Leicester, अहमदाबाद, Kathmandu"></label>
<label class="full"><span>पञ्चाङ्ग किस देश के अनुसार?</span><select id="lkS"><option value="b">जन्म स्थान के अनुसार</option><option value="in">भारत (IST · उज्जैन) — अमान्त व पूर्णिमान्त दोनों</option><option value="np">नेपाल (NPT · काठमाडौं) — पूर्णिमान्त + विक्रम संवत् सौर-मास</option><option value="uk">UK (लन्दन समय)</option></select></label>
</div></div><div id="lkOut"></div>
<div class="lkb" id="lkBtn" hidden><button type="button" class="pgo" id="lkPdf">📄 लेखन पत्र PDF</button><div class="pmsg" id="lkMsg"></div></div>'''
sys.path.insert(0, DEV + '/tools/sanskar'); import content as C

src = open(f'{G}/granthalaya/nitya-tarpan-vidhi/index.html', encoding='utf-8').read()
out = f'{G}/granthalaya/sanskar-paddhati'; os.makedirs(out, exist_ok=True)
TITLE = 'संस्कार प्रयोग पद्धति · मुहूर्त सहित · Niyati'
head_top = src[:src.index('<style>\n:root')]
gvcss = re.search(r'<style id="gvcss">.*?</style>', src, re.S).group(0)
gvb = re.search(r'<section class="gvb".*?</section>', src, re.S).group(0)
nb_to_head = src[src.index('<!--nb-->'):src.index('</head>')]
b0 = src.index('<body>'); lk = src.index('document.getElementById("nLockF")', b0)
body_lock = src[b0:src.index('</script>', lk) + 9]
tail = src[src.index('<!--nf-->'):]
head_top = re.sub(r'<title>[^<]*</title>', '', head_top)
head_top = head_top.replace('<meta name="viewport" content="width=device-width, initial-scale=1">',
    f'<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>{TITLE}</title>')
DEVA = str.maketrans('0123456789', '०१२३४५६७८९')
e = H.escape

# ---------- book sections (श्रीनैमित्तिककर्मप्रकाश) ----------
SUM = {
 'dolarohan': 'दोलारोहण (पालने में बिठाना) विधि का अंतिम अंश — कुलदेवता पूजन, शिशु को हल्दी-कुमकुम लगाकर स्नान, नए वस्त्र, पूर्वाभिमुख पालने में बिठाकर मंगल गान; ब्राह्मणों को दक्षिणा।',
 'dugdhapan': 'जन्म से 21वें दिन, या जिस दिन जन्म-नक्षत्र फिर आए, कुलदेव व ब्राह्मणों का पूजन कर माता अपनी गोद में शिशु को (सिर दक्षिण दिशा में रखकर) शंख से गाय का दूध पिलाती है।',
 'nishkraman-v': 'जन्म से तीसरे या चौथे मास में। शुक्ल पक्ष श्रेष्ठ; कृष्ण पक्ष में त्रयोदशी, चतुर्दशी, अमावस्या छोड़कर। चतुर्थी, नवमी, चतुर्दशी (रिक्ता) छोड़कर। वार: बुध, गुरु, शुक्र। नक्षत्र: अश्विनी, रोहिणी, मृगशिरा, पुनर्वसु, पुष्य, उ.फाल्गुनी, हस्त, अनुराधा, उ.षाढ़ा, श्रवण, धनिष्ठा, उ.भाद्रपदा, रेवती।',
 'nishkraman-p': 'पूर्वाह्न में माता-पिता व शिशु का मंगलस्नान, पूर्वाभिमुख आसन, आचमन-प्राणायाम, संकल्प; फिर गणपति पूजन, स्वस्तिवाचन, मातृका पूजन, नान्दीश्राद्ध; शिशु को घर से बाहर ले जाकर सूर्य-दर्शन कराना, देवालय में दर्शन, ब्राह्मणों को दक्षिणा।',
 'anna-v': 'जन्म से छठे, आठवें या सातवें मास में। रिक्ता (चतुर्थी, नवमी, चतुर्दशी), क्षय तिथि, द्वादशी, अष्टमी छोड़कर तिथियाँ; वार: सोम, बुध, गुरु, शुक्र; नक्षत्र: अश्विनी, रोहिणी, मृगशिरा, पुनर्वसु, उ.फाल्गुनी, हस्त, चित्रा, स्वाती, अनुराधा, उ.षाढ़ा, श्रवण, धनिष्ठा, शतभिषा, उ.भाद्रपदा, रेवती।',
 'anna-p': 'मंगलस्नान, संकल्प, गणपति पूजन आदि अंग-कर्म; स्थण्डिल पर “शुचि” नामक अग्नि की स्थापना, चरु; घी की 3 आहुतियाँ, चरु की 5 आहुतियाँ, घी की 9 आहुतियाँ; फिर दही-मधु-घृत मिश्रित अन्न “ॐ हन्त” कहकर शिशु को चटाना; जीविका-परीक्षा (पुस्तक, शस्त्र, वस्त्र आदि रखकर); कन्या का बिना मन्त्र; ब्राह्मण भोजन का संकल्प।',
 'karna-v': 'सातवें, आठवें, दसवें या बारहवें मास में, अथवा तीसरे या पाँचवें वर्ष में। मास: कार्तिक, पौष, फाल्गुन, चैत्र। तिथि: द्वितीया, तृतीया, पंचमी, षष्ठी, सप्तमी, दशमी, द्वादशी, त्रयोदशी। वार: सोम, बुध, गुरु, शुक्र। नक्षत्र: अश्विनी, उ.फाल्गुनी, हस्त, चित्रा, उ.षाढ़ा, धनिष्ठा, उ.भाद्रपदा, रेवती।',
 'karna-p': 'पूर्वाह्न में संकल्प व गणपति पूजन; माता श्वेत वस्त्र पहनकर पति के दाहिनी ओर, शिशु गोद में पूर्वाभिमुख। पिता दाहिने कान का “ॐ भद्रं कर्णेभिः…” से और बाएँ कान का “ॐ वक्ष्यन्तीवेदा…” से अभिमन्त्रण करें; बालक का पहले दायाँ, बालिका का पहले बायाँ कान छेदा जाता है; ब्राह्मण भोजन व दक्षिणा।',
 'vardhapan': 'जन्म से एक वर्ष तक हर मास जन्म-तिथि के दिन, फिर हर वर्ष वर्षगाँठ के दिन। बाल्यावस्था में पिता, बाद में स्वयं करें। (आगे के पृष्ठ आने पर पूरी विधि जोड़ी जाएगी।)',
}
HEAD = [('dugdhapan', 'अथ दुग्धपानम्'), ('nishkraman-v', 'अथ निष्क्रमणसंस्कारविचारः'), ('nishkraman-p', 'अथ निष्क्रमणसंस्कारप्रयोगः'),
        ('anna-v', 'अन्नप्राशनसंस्कारविचारः'), ('anna-p', 'अथान्नप्राशनप्रयोगः'), ('karna-v', 'अथ कर्णवेधसंस्कारविचारः'),
        ('karna-p', 'अथ कर्णवेधसंस्कारप्रयोगः'), ('vardhapan', 'अथ वर्धापनविधिः')]
def inl(s): return re.sub(r'\*\*(.+?)\*\*', r'<b class="sk">\1</b>', e(s))
text = ''.join(open(f'{DEV}/granth-src/shishu-sanskar/text{i}.md', encoding='utf-8').read() for i in (1, 2, 3))
BOOK, cur = {}, None
for line in text.splitlines():
    line = line.strip()
    if not line or line.startswith('<!--'): continue
    if line == '@p202-cont':
        cur = 'dolarohan'; BOOK[cur] = [f'<h3 class="bh">दोलारोहण <small>(पिछली विधि का शेष अंश)</small></h3>']; continue
    if line.startswith('# '):
        t = line[2:].strip(); cur = next(k for k, s in HEAD if s in t); BOOK[cur] = [f'<h3 class="bh">{e(t)}</h3>']; continue
    if line.startswith('> '): BOOK[cur].append(f'<p class="mt">{inl(line[2:])}</p>'); continue
    if re.fullmatch(r'\*\*॥.*॥\*\*', line): BOOK[cur].append(f'<p class="iti">{e(line.strip("*"))}</p>'); continue
    BOOK[cur].append(f'<p class="gu">{inl(line)}</p>')
def book(k, what='मूल ग्रन्थ-पाठ'): return f'<details class="card mool"><summary>📜 {what} (गुजराती) <span>— श्रीनैमित्तिककर्मप्रकाश, अन्य संस्करण</span></summary>' + '\n'.join(BOOK[k]) + '</details>'

# ---------- rendering ----------
def mantras(ms): return ''.join(f'<p class="mt">{e(m)}</p>' for m in ms)
def steps(lst):
    h = []
    for st in lst:
        t, d, ms = st[:3]; tg = st[3] if len(st) > 3 else ''
        if t == C.P:
            inner = ''.join(f'<li><b>{e(a)}</b> — {e(b)}{mantras(c)}</li>' for a, b, c in C.PURVANG)
            h.append(f'<li class="pv"><details><summary><b>पूर्वाङ्ग</b> — आचमन, स्वस्तिवाचन, सङ्कल्प, गणपति, पुण्याहवाचन, मातृका, नान्दीश्राद्ध <span>(खोलें)</span></summary><ol class="sub">{inner}</ol></details></li>')
        elif t == 'उत्तराङ्ग':
            inner = ''.join(f'<li><b>{e(a)}</b> — {e(b)}{mantras(c)}</li>' for a, b, c in C.UTTARANG)
            h.append(f'<li class="pv"><details><summary><b>उत्तराङ्ग</b> — होम-पूर्णाहुति, आरती, आशीर्वाद, दक्षिणा, विसर्जन <span>(खोलें)</span></summary><ol class="sub">{inner}</ol></details></li>')
        else:
            badge = f'<span class="st {tg}">{C.TAGS[tg]}</span>' if tg else ''
            if tg == 'g' and d.startswith('ग्रन्थ: '): d = d[8:]
            h.append(f'<li><b>{e(t)}</b>{badge}{" — " + e(d) if d else ""}{mantras(ms)}</li>')
    return '<ol class="steps">' + ''.join(h) + '</ol>'

SKD = '<details class="skd" open><summary>आज का सङ्कल्प पञ्चाङ्ग · UK / India</summary><p class="note">सङ्कल्प में “अमुक” के स्थान पर यह देश-काल बोलें।</p><div class="skslot"></div></details>'
views, tiles, CFGJS = [], {}, {}
PORTAL = {'pumsavan', 'simant', 'namkaran', 'nishkraman', 'annaprashan', 'mundan', 'karnavedh', 'vidyarambh', 'upanayan', 'vivah'}
for s in C.SANS:
    sid, bk = s['id'], s.get('book')
    tabs, pans = [], []
    # नियम
    niy = ''
    if s.get('niyam'): niy += '<ul class="nl">' + ''.join(f'<li>{e(x)}</li>' for x in s['niyam']) + '</ul>'
    for mt, mb in s.get('more', []):
        body = mb if isinstance(mb, str) else '<ul class="nl">' + ''.join(f'<li>{e(x)}</li>' for x in mb) + '</ul>'
        niy += f'<details class="card more"><summary>{e(mt)}</summary>{body}</details>'
    if bk and bk[0]: niy += book(bk[0], 'मूल ग्रन्थ-पाठ · विचार')
    if s['mu'] and s['mu'] not in ('dugdhapan', 'vardhapan', 'shashthi'):
        niy += '<div class="er" data-t="' + s['mu'] + '"></div>'
    tabs.append(('niyam', 'नियम')); pans.append(niy)
    if s['mu']:
        tabs.append(('mu', 'मुहूर्त'))
        if sid == 'vivah':
            pans.append('<div class="own" style="margin-top:6px"><p style="margin:0 0 8px;font:500 15.5px/1.55 Mukta,sans-serif">💍 <b>विवाह मुहूर्त</b> वर और कन्या — दोनों के जन्म-विवरण से चन्द्र-बल, तारा-बल व गुरु-बल सहित <b>मुहूर्त पोर्टल</b> में निकलता है। एक ही स्थान पर गणना रहे, इसलिए विवाह का मुहूर्त वहीं देखें।</p><a class="mgo" style="display:block;text-align:center;text-decoration:none" href="../../muhurat/?t=vivah">💍 विवाह मुहूर्त निकालें →</a></div>')
        else:
            pans.append('<div class="mslot"></div><p class="note">📜 मुहूर्त-नियम: श्रीनैमित्तिककर्मप्रकाश (पूर्वार्ध) — षोडश संस्कारों का मुहूर्त केवल यहीं निकलता है।</p>')
    vd = SKD if sid not in ('vivah', 'antyeshti') else ''
    tg = {x[3] for x in s['vidhi'] if len(x) > 3 and x[3]}
    if tg: vd += '<p class="lg">' + ' '.join(f'<span class="st {k}">{C.TAGS[k]}</span>' for k in 'gpl' if k in tg) + ' <span>— ग्रन्थ = श्रीनैमित्तिककर्मप्रकाश · पारस्कर = पारस्कर गृह्यसूत्र · लोकाचार = कुल/गुजराती परम्परा</span></p>'
    vd += steps(s['vidhi'])
    if bk and bk[1]: vd += book(bk[1], 'मूल ग्रन्थ-पाठ · प्रयोग')
    if s.get('link'): vd += f'<a class="go" href="{s["link"][0]}">{s["link"][1]}</a>'
    tabs.append(('vidhi', 'पूजा विधि')); pans.append(vd)
    if s.get('samagri'):
        tabs.append(('sam', 'सामग्री')); pans.append('<ul class="sam">' + ''.join(f'<li>{e(x)}</li>' for x in s['samagri']) + '</ul>')
    if sid == 'namkaran':
        tabs.append(('lekh', 'लेखन कार्य')); pans.append(LEKH)
    num = f'<span class="nb">{str(s["n"]).translate(DEVA)}</span>' if s['n'] else '<span class="nb up">उप</span>'
    views.append(f'''<section class="sv" id="v-{sid}" hidden>
<a class="back" href="#">← सभी संस्कार</a>
<header class="vh">{num}<div><h2>{e(s["name"])}</h2><p>{e(s["sub"])}</p><p class="src">आधार: {e(s["src"])}</p></div></header>
<div class="tabs" role="tablist">{''.join(f'<button type="button" data-p="{k}">{v}</button>' for k, v in tabs)}</div>
{''.join(f'<div class="pn" data-p="{k}" hidden>{p}</div>' for (k, _), p in zip(tabs, pans))}
</section>''')
    tag = '<span class="tg">मुहूर्त</span>' if s['mu'] else ''
    tiles.setdefault(s['grp'], []).append(f'<a class="tile" href="#{sid}">{num}<span class="tx"><b>{e(s["name"])}</b><small>{e(s["sub"])}</small><span>{tag}</span></span></a>')
    if s['mu']: CFGJS[sid] = s['mu']

home = [f'''<section class="sv" id="v-home">
{gvb}<header class="hd"><h1>संस्कार प्रयोग पद्धति</h1><p class="sub">षोडश संस्कार एवं उपसंस्कार · ग्रन्थोक्त नियम, शुभ मुहूर्त और पूजा-विधि</p>
<p class="srcs">आधार: श्रीनैमित्तिककर्मप्रकाश (पूर्वार्ध) एवं पारस्कर गृह्यसूत्र — दोनों मिलाकर · मुहूर्त: मुहूर्त चिन्तामणि</p></header>''']
for g, gn, gs in C.GROUPS:
    home.append(f'<h3 class="gh">{gn}{f" <small>{gs}</small>" if gs else ""}</h3><div class="tiles">{"".join(tiles.get(g, []))}</div>')
home.append(f'''<h3 class="gh">सामान्य प्रयोग-क्रम <small>हर संस्कार में</small></h3>
<details class="card"><summary>पूर्वाङ्ग · प्रधान कर्म · उत्तराङ्ग — क्रम और मन्त्र</summary>{steps([(C.P, '', []), ('प्रधान कर्म', 'उस संस्कार का मुख्य कर्म (संस्कार खोलकर “पूजा विधि” देखें)।', []), ('उत्तराङ्ग', '', [])])}</details>
<details class="card"><summary>अनादिष्ट प्रायश्चित्त — छूटे हुए संस्कारों के लिए</summary><ul class="nl">{''.join(f'<li>{e(x)}</li>' for x in C.ANADISHTA)}</ul></details>
<h3 class="gh">आज का सङ्कल्प पञ्चाङ्ग</h3><div class="skslot" id="skHome">{skp.block()}</div>
</section>''')

MU = '''<details class="card ppj" id="mPP" hidden></details>
<div class="mbox" id="mform">
<div class="mf">
<label id="lD"><span id="lDt">जन्म तारीख</span><input type="date" id="mD"></label>
<label id="lTm"><span>जन्म समय <small>(नामाक्षर, चन्द्र-बल हेतु)</small></span><input type="time" id="mTm"></label>
<label id="lG"><span>शिशु</span><select id="mG"><option value="b">बालक</option><option value="f">बालिका</option></select></label>
<label id="lKD"><span>कुलदेवता / इष्टदेव <small>(देवता-नाम हेतु)</small></span><input id="mKD" type="text" list="kdl" placeholder="जैसे: कृष्ण, शिव, राम, अम्बा"><datalist id="kdl"><option value="कृष्ण"><option value="राम"><option value="शिव"><option value="गणेश"><option value="हनुमान"><option value="विष्णु"><option value="नारायण"><option value="अम्बा"><option value="दुर्गा"><option value="लक्ष्मी"><option value="सरस्वती"><option value="गायत्री"><option value="बहुचर"><option value="खोडियार"><option value="चामुण्डा"><option value="मोमाई"><option value="आशापुरा"><option value="रांदल"></datalist></label>
<label id="lV"><span>वर्ण</span><select id="mV"><option value="b">ब्राह्मण</option><option value="k">क्षत्रिय</option><option value="v">वैश्य</option></select></label>
<label class="full" id="lBP"><span>जन्म स्थान <small>(विश्व का कोई भी शहर / गाँव)</small></span><input id="mBP" type="text" placeholder="जैसे: Leicester, अहमदाबाद, મોરબી, New Jersey"><small class="pin" id="iBP"></small></label>
<label class="full" id="lEP"><span id="lEPt">संस्कार का स्थान <small>(खाली = जन्म स्थान)</small></span><input id="mEP" type="text" placeholder="जहाँ संस्कार होगा — शहर / गाँव"><small class="pin" id="iEP"></small></label>
<div class="full wbox" id="lW"><div class="wh">🤰 <b>पत्नी (माता) का जन्म-विवरण</b> <small>— तारीख, समय व स्थान से नक्षत्र-राशि स्वतः; चन्द्र-बल व तारा-बल सहित मुहूर्त</small></div>
<div class="mf"><label><span>पत्नी की जन्म तारीख</span><input type="date" id="mWD"></label>
<label><span>जन्म समय</span><input type="time" id="mWT"></label>
<label class="full"><span>पत्नी का जन्म स्थान <small>(विश्व का कोई भी शहर / गाँव)</small></span><input id="mWP" type="text" placeholder="जैसे: Nairobi, राजकोट, Leicester"><small class="pin" id="iWP"></small></label></div>
<small class="wres" id="iW"></small></div>
<label id="lNk"><span id="lNkt">जन्म नक्षत्र (पत्नी) <small>या सीधे चुनें</small></span><select id="mNk"><option value="">— ज्ञात नहीं —</option></select></label>
<label id="lRa"><span>जन्म राशि (पत्नी)</span><select id="mRa"><option value="">— ज्ञात नहीं —</option></select></label>
</div>
<div class="own"><label class="ownck"><input type="checkbox" id="mOwn"> <span>📅 <b>तारीख़ से तारीख़ तक</b> मुहूर्त देखें <small>Choose dates · From – To</small></span></label>
<div id="mOwnB" hidden><div class="mf"><label><span>कब से <small>From</small></span><input type="date" id="mF"></label><label><span>कब तक <small>To</small></span><input type="date" id="mT"></label></div>
<div class="qk"><span>झट से चुनें:</span><button type="button" data-mo="1">1 मास</button><button type="button" data-mo="2">2 मास</button><button type="button" data-mo="3">3 मास</button><button type="button" data-mo="6">6 मास</button></div></div></div>
<button type="button" class="mgo" id="mGo">शुभ मुहूर्त दिखाएँ</button>
<div class="mr" id="mR" aria-live="polite"></div>
<details class="note pr-how"><summary>गणना कैसे प्रमाणित है?</summary><p>सूर्य: VSOP87, चन्द्र: ELP-2000/82 (Meeus) — निरयण लाहिरी अयनांश। Swiss Ephemeris से 2020–2035 के 600 क्षणों का मिलान: सूर्य ±0.0002°, चन्द्र ±0.003° (नक्षत्र/तिथि-अन्त का समय ±20 सेकण्ड), सूर्योदय ±1 मिनट। हर मुहूर्त-खण्ड की सीमा द्विभाजन से ±10 सेकण्ड तक निकाली जाती है।</p><p>नियम: श्रीनैमित्तिककर्मप्रकाश व मुहूर्त चिन्तामणि — तिथि, वार, नक्षत्र, मास/अयन, लग्न; वर्ज्य: अशुभ योग, भद्रा, राहुकाल, गण्डान्त, क्षय तिथि, गुरु-शुक्र अस्त, खरमास, अधिक मास, चातुर्मास (जहाँ लागू)। जन्म-विवरण होने पर जातक का चन्द्र-बल व तारा-बल भी। हर परिणाम के नीचे “प्रमाण” खोलकर हर नियम की जाँच देखें। अन्तिम निर्णय आचार्य कुल-परम्परा देखकर करें।</p></details>
</div>'''

CSS = r'''<style>
:root{--bg:#fbf4e6;--card:#fffdf8;--ink:#2b1d12;--mute:#7a6650;--saf:#c2570c;--line:#e8d6b8;--mantra:#fff3dc;--mar:#6e0d0d;--fs:18px}
@media (prefers-color-scheme:dark){:root{--bg:#1c140d;--card:#271c12;--ink:#f3e6d2;--mute:#b9a589;--saf:#f0914a;--line:#4a3820;--mantra:#33240f;--mar:#ffb98a}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:'Noto Serif Devanagari','Noto Sans Gujarati',serif;font-size:var(--fs);line-height:1.8}
.wrap{max-width:780px;margin:0 auto;padding:0 14px 30px}
.sv{min-width:0;max-width:100%}
header.hd{text-align:center;padding:14px 6px 2px}
header.hd h1{margin:0;color:var(--saf);font-size:1.75em;line-height:1.3}
header.hd .sub{margin:6px 0 2px;font:500 15px/1.5 Mukta,sans-serif;color:var(--ink)}
header.hd .srcs{margin:2px 0;color:var(--mute);font-size:.78em}
h3.gh{font:700 16px/1.4 Mukta,sans-serif;color:var(--mar);margin:26px 2px 10px;padding-bottom:6px;border-bottom:1px solid var(--line);letter-spacing:.2px}
h3.gh small{font-weight:500;color:var(--mute);font-size:.85em;margin-left:6px}
.tiles{display:grid;grid-template-columns:1fr 1fr;gap:10px}
@media (max-width:520px){.tiles{grid-template-columns:1fr}}
a.tile{display:flex;gap:12px;align-items:flex-start;padding:12px 13px;border:1px solid var(--line);border-radius:14px;background:var(--card);color:var(--ink);text-decoration:none;box-shadow:0 1px 4px rgba(80,40,0,.05);-webkit-tap-highlight-color:transparent}
a.tile:active{transform:scale(.99)}
.tile .tx{display:flex;flex-direction:column;min-width:0}
.tile b{font:700 17px/1.35 'Noto Serif Devanagari',serif;color:var(--mar)}
.tile small{font:500 13px/1.45 Mukta,sans-serif;color:var(--mute);margin-top:2px}
.tg{display:inline-block;margin:6px 6px 0 0;padding:1px 9px;border-radius:999px;font:600 11.5px/1.6 Mukta,sans-serif;background:var(--mar);color:#fff3dc}
.tg.bk{background:transparent;color:var(--saf);border:1px solid var(--saf)}
@media (prefers-color-scheme:dark){.tg{color:#2c0705}.tg.bk{color:var(--saf)}}
.nb{flex:none;display:grid;place-items:center;width:38px;height:38px;border-radius:50%;border:1.5px solid var(--saf);color:var(--saf);font:700 16px/1 Mukta,sans-serif;background:var(--bg)}
.nb.up{font-size:12px}
details.card,.skd{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:10px 14px;margin:6px 0}
details summary{cursor:pointer;font:600 15.5px/1.5 Mukta,sans-serif;color:var(--saf)}
a.back{display:inline-block;margin:14px 0 4px;font:600 15px/1.5 Mukta,sans-serif;color:var(--saf);text-decoration:none}
header.vh{display:flex;gap:14px;align-items:center;padding:8px 0 4px}
header.vh .nb{width:52px;height:52px;font-size:21px}
header.vh h2{margin:0;color:var(--mar);font-size:1.45em;line-height:1.3}
header.vh p{margin:2px 0;font:500 14.5px/1.45 Mukta,sans-serif;color:var(--ink)}
header.vh p.src{color:var(--mute);font-size:12.5px}
.tabs{position:sticky;top:0;z-index:5;display:flex;gap:4px;margin:10px -14px 12px;padding:8px 14px;background:var(--bg);border-bottom:1px solid var(--line);overflow-x:auto;scrollbar-width:none}
.tabs::-webkit-scrollbar{display:none}
.tabs button{all:unset;cursor:pointer;flex:1 0 auto;text-align:center;padding:7px 14px;border-radius:10px;font:600 15px/1.4 Mukta,sans-serif;color:var(--mute);border:1px solid var(--line);background:var(--card);-webkit-tap-highlight-color:transparent}
.tabs button[aria-selected=true]{background:var(--mar);border-color:var(--mar);color:#fff3dc}
@media (prefers-color-scheme:dark){.tabs button[aria-selected=true]{color:#2c0705}}
ul.nl,ul.sam{padding-left:1.2em;margin:8px 0}
ul.nl li,ul.sam li{margin:6px 0}
ul.sam{columns:2;column-gap:28px}
@media (max-width:520px){ul.sam{columns:1}}
.er{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:10px 14px;margin-top:14px;font-size:.92em}
.er h4{margin:0 0 6px;font:700 15px/1.5 Mukta,sans-serif;color:var(--saf)}
.er dl{margin:0;display:grid;grid-template-columns:auto 1fr;gap:4px 12px}
.er dt{font:600 14px/1.7 Mukta,sans-serif;color:var(--mute)}
.er dd{margin:0}
ol.steps{padding-left:1.4em;margin:10px 0}
ol.steps>li{margin:0 0 14px;padding-left:4px}
ol.steps>li>b{color:var(--mar)}
ol.steps li.pv{list-style:none;margin-left:-1.4em}
ol.sub{padding-left:1.3em;margin:8px 0 0}
ol.sub li{margin:0 0 10px}
li.pv details{background:var(--card);border:1px dashed var(--line);border-radius:12px;padding:8px 12px}
li.pv summary span{color:var(--mute);font-weight:500;font-size:.85em}
.hs{background:var(--card);border-left:4px solid var(--saf);border-radius:10px;padding:10px 14px;font-size:.9em;margin:4px 0 12px}
.hs b{color:var(--saf)}
h3.bh{color:var(--mar);text-align:center;font-size:1.15em;margin:18px 0 8px;line-height:1.4}
h3.bh small{display:block;font-size:.65em;color:var(--mute);font-weight:500}
p.gu{margin:.5em 0;text-align:left;overflow-wrap:anywhere}
p.mt{overflow-wrap:anywhere;background:var(--mantra);border-radius:10px;padding:9px 13px;margin:.5em 0;font-weight:600;color:var(--mar);line-height:1.9}
p.iti{text-align:center;color:var(--saf);font-weight:600;margin:14px 0}
b.sk{color:var(--mar)}
a.go{display:block;text-align:center;margin:14px 0;padding:11px;border-radius:12px;background:var(--mar);color:#fff3dc;text-decoration:none;font:700 16px/1.3 Mukta,sans-serif}
@media (prefers-color-scheme:dark){a.go{color:#2c0705}}
.mbox{background:var(--card);border:1.5px solid var(--line);border-radius:16px;padding:14px 15px;min-width:0}
.mf{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.mf label{display:flex;flex-direction:column;font:600 13px/1.4 Mukta,sans-serif;color:var(--mute)}
.mf .full{grid-column:1/-1}
.mf label[hidden]{display:none}
.mf input,.mf select{margin-top:3px;font:500 16px/1.3 Mukta,sans-serif;padding:9px 10px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--ink);width:100%;min-width:0}
.mgo{all:unset;box-sizing:border-box;width:100%;cursor:pointer;display:block;text-align:center;margin-top:12px;padding:11px;border-radius:12px;background:var(--mar);color:#fff3dc;font:700 16px/1.3 Mukta,sans-serif}
@media (prefers-color-scheme:dark){.mgo{color:#2c0705}}
.mr{margin-top:12px}
.ppj{margin:0 0 14px;border:1.5px solid #d9ad3c;background:linear-gradient(110deg,#fff8e7,#fdeec8)}.ppj summary{cursor:pointer;padding:4px 0}.ppj .ppn{font-size:.88em;color:#6a4a32}.ppj .ppm{margin:14px 0 4px;color:#7a1520;font-size:1.02em}.ppt{width:100%;border-collapse:collapse;font-size:.9em}.ppt th{background:#7a1520;color:#fff;padding:6px 5px;text-align:left;font-weight:600}.ppt td{border-bottom:1px solid #e6d3a8;padding:6px 5px;vertical-align:top}.ppt small{color:#8a6a4a}
.mr .kal{font-size:.86em;color:var(--ink);background:var(--bg);border-radius:10px;padding:8px 12px;margin-bottom:6px}
.mr .d{border-top:1px solid var(--line);padding:9px 2px}
.mr .d b{color:var(--mar)}.mr .d .w{display:block;font:600 14.5px/1.6 Mukta,sans-serif;color:var(--saf)}
.mr .d small{color:var(--mute);font-size:.8em}
.mr .d .ut{display:inline-block;margin-left:6px;padding:0 7px;border-radius:999px;font:600 11px/1.6 Mukta,sans-serif;background:var(--saf);color:#fff}
.mr .none{color:var(--mute);font-size:.9em;padding:8px 0}
.ak{display:grid;grid-template-columns:auto 1fr;gap:6px 14px;align-items:center;background:var(--mantra);border-radius:12px;padding:10px 14px;margin-bottom:8px}
.ak .big{font:700 30px/1.2 'Noto Serif Devanagari',serif;color:var(--mar);text-align:center}
.ak .big small{display:block;font:600 11px/1.4 Mukta,sans-serif;color:var(--mute)}
.ak p{margin:0;font:500 14.5px/1.6 Mukta,sans-serif}
.npt{border:2px solid var(--gold,#d9ad3c);border-radius:12px;padding:10px 12px;margin:0 0 10px;background:var(--card,#fffdf8)}.npt h4{margin:0 0 6px;font:400 19px/1.3 'Yatra One',serif;color:var(--mar)}.npt h4 small{font:500 12.5px Mukta,sans-serif;color:var(--mute)}.npt table{width:100%;border-collapse:collapse}.npt th{text-align:left;vertical-align:top;font:600 14px Mukta,sans-serif;color:var(--mute);padding:6px 8px 6px 0;white-space:nowrap;width:1%}.npt td{padding:6px 0;border-top:1px dashed var(--line,#e3cfa9);font:15px/1.45 Mukta,sans-serif}.npt th{border-top:1px dashed var(--line,#e3cfa9)}.npt tr:first-child th,.npt tr:first-child td{border-top:0}.npt td b{font:700 18px 'Noto Serif Devanagari',serif;color:var(--mar)}.npt td small{display:block;font-size:13px;color:var(--mute)}.lkrs{all:unset;cursor:pointer;display:inline-block;margin:0 0 10px;padding:7px 16px;border-radius:999px;border:1.5px solid #8a1c14;color:#8a1c14;font:600 14px/1.3 Mukta,sans-serif}.lnr,.lkr{border:2px solid var(--gold,#d9ad3c);border-radius:12px;padding:10px 12px;margin:0 0 10px;background:var(--card,#fffdf8)}.lnr h4,.lkr h4{margin:0 0 6px;font:400 19px/1.3 'Yatra One',serif;color:var(--mar,#7a1010)}.lnr h4 small,.lkr h4 small{font:500 12.5px Mukta,sans-serif;color:var(--mute,#8a6a4a)}.lck{list-style:none;margin:0 0 6px;padding:0;font:15px/1.6 Mukta,sans-serif}.lck .ok{color:#1b6b2a}.lck .no{color:#a0520a}.lrt{margin:4px 0 0;padding-left:20px;font:14px/1.6 Mukta,sans-serif;color:var(--mute,#6a4a32)}.lks{margin:10px 0 4px;padding-left:22px;font:15px/1.55 Mukta,sans-serif}.lkr .mz{margin:4px 0 6px;padding:6px 10px;border-radius:8px;background:var(--mantra,#fbf0d9);font:500 16.5px/1.75 'Tiro Devanagari Sanskrit','Noto Serif Devanagari',serif;color:#a3141c}.lab{display:grid;grid-template-columns:24px 1fr;gap:0 6px;align-items:start;margin:4px 0}.lab>span{font:700 14px Mukta,sans-serif;color:var(--mar,#7a1010);padding-top:8px}.lab .lpv{grid-column:2;margin:0 0 6px;font:14.5px/1.5 Mukta,sans-serif}.lab .lpv b{font:600 15.5px 'Noto Serif Devanagari',serif;color:#173f93}
.lkh{margin:0 0 8px;font:500 15px/1.55 Mukta,sans-serif}.lkb{margin:10px 0}.lkp>div{margin-bottom:10px}.lkom{text-align:center;font:400 22px/1.4 'Yatra One',serif;color:#b0271f;margin:4px 0 8px}.lkwho{font:15px/1.6 Mukta,sans-serif;text-align:center}.lkwho b{color:var(--mar,#7a1010)}.lkbig{font:700 22px 'Noto Serif Devanagari',serif!important}
.jpk,.lek{border:2px solid var(--gold,#d9ad3c);border-radius:12px;padding:10px 12px;margin:0 0 10px;background:var(--card,#fffdf8)}.jpk h4,.lek h4{margin:0 0 6px;font:400 19px/1.3 'Yatra One',serif;color:var(--mar)}.jpk h4 small{font:500 12.5px Mukta,sans-serif;color:var(--mute)}.jg{display:grid;grid-template-columns:1fr 1fr;gap:6px}.jg>div{background:var(--mantra,#fbf0d9);border-radius:10px;padding:6px 9px}.jg i{display:block;font:normal 600 12.5px Mukta,sans-serif;color:var(--mute)}.jg b{font:600 15.5px/1.4 'Noto Serif Devanagari',serif;color:var(--mar)}.jg b small{font:500 11.5px Mukta,sans-serif;color:var(--mute)}.lek{margin-top:10px;background:var(--mantra,#fbf0d9)}.lek p{margin:0 0 6px;font:500 16px/1.8 'Tiro Devanagari Sanskrit','Noto Serif Devanagari',serif;color:#6e0d0d}.lek ol{margin:0;padding-left:22px;font:15.5px/1.7 'Noto Serif Devanagari',serif}.lek ol b{color:var(--mar)}
.nptn{margin:6px 0 0;font:13.5px/1.5 Mukta,sans-serif;color:var(--mute)}
.note{font-size:.78em;color:var(--mute);margin-top:10px}
.ps-wrap{position:relative}.ps-wrap input{width:100%}
.ps-list{position:absolute;z-index:30;left:0;right:0;top:calc(100% + 4px);margin:0;padding:4px;list-style:none;background:var(--card);border:1px solid var(--line);border-radius:10px;box-shadow:0 10px 28px rgba(90,30,10,.18);max-height:300px;overflow-y:auto}
.ps-list li{display:flex;gap:8px;align-items:flex-start;padding:8px 10px;border-radius:8px;cursor:pointer;color:var(--ink);font:500 15px/1.4 Mukta,sans-serif}
.ps-list li.on,.ps-list li:hover{background:var(--mantra)}
.ps-list li i{font-style:normal;color:var(--mute);font-size:13px}.ps-list li small{display:block;color:var(--mute);font-size:12.5px}
.ps-list li.ps-note{cursor:default;font-size:13px;color:var(--mute);background:none}.ps-pin{flex:none}
small.pin{display:block;font-weight:500;color:#2f6f4f;margin-top:3px;min-height:0}
@media (prefers-color-scheme:dark){small.pin{color:#7fd0a5}}
.mr .loc{font:500 13px/1.6 Mukta,sans-serif;color:var(--mute);margin-bottom:6px}
.nxs{margin:14px 0 4px;padding:12px 14px;border-radius:14px;background:#eef3fb;border:1px solid #b9cbe8}.nxs>summary{cursor:pointer;font-weight:700;color:#1f4f93;font-size:17px}.nxs ul{list-style:none;margin:8px 0 0;padding:0;display:grid;gap:8px}.nxs li{padding:8px 10px;border-radius:10px;background:#fff;border-left:5px solid #1f5fa8}.nxs li b{display:block;color:#1f4f93}.nxs li span{display:block;font-weight:600}.nxs li small{display:block;color:#5d4838;font-size:13px}.nxs .nxn{margin:8px 0 0;font-size:13px;color:#5d4838}
.mr .bl{display:inline-block;margin:2px 6px 0 0;padding:0 8px;border-radius:999px;font:600 11.5px/1.7 Mukta,sans-serif;background:var(--mantra);color:var(--mar)}
details.pr{margin-top:5px}details.pr summary{font:600 13px/1.5 Mukta,sans-serif;color:var(--saf)}
details.pr ul{margin:4px 0 0;padding-left:1.1em;font:500 13.5px/1.65 Mukta,sans-serif}
details.pr li b{color:var(--ink);font-weight:600}
details.pr-how summary{cursor:pointer;color:var(--saf);font:600 13px/1.5 Mukta,sans-serif}
.st{display:inline-block;vertical-align:2px;margin-left:7px;padding:0 7px;border-radius:999px;font:600 11px/1.6 Mukta,sans-serif;border:1px solid currentColor}
.st.g{color:var(--saf)}.st.p{color:#2f6f4f}.st.l{color:#6d4aa8}
@media (prefers-color-scheme:dark){.st.p{color:#7fd0a5}.st.l{color:#c3a6f5}}
p.lg{font:500 12.5px/1.7 Mukta,sans-serif;color:var(--mute);margin:12px 0 0}p.lg .st{margin:0 3px 0 0}
details.more,details.mool{margin:12px 0}
details.mool summary span,details.more summary span{color:var(--mute);font-weight:500;font-size:.85em}
table.tb{border-collapse:collapse;width:100%;margin:8px 0;font-size:.92em}
table.tb th,table.tb td{border-bottom:1px solid var(--line);padding:5px 8px;text-align:left}
table.tb th{font:600 13.5px/1.5 Mukta,sans-serif;color:var(--mute)}
.note a{color:var(--saf)}
.wbox{border:1px dashed var(--line);border-radius:12px;padding:9px 11px;background:var(--bg)}
.wbox[hidden]{display:none}.wbox .wh{font:500 13.5px/1.5 Mukta,sans-serif;color:var(--ink);margin-bottom:4px}.wbox .wh b{color:var(--mar)}.wbox .wh small{color:var(--mute)}
.wbox .mf{margin:0}.wres{display:block;margin-top:6px;font:600 13.5px/1.55 Mukta,sans-serif;color:#2f6f4f}.wres.bad{color:var(--mute);font-weight:500}
@media (prefers-color-scheme:dark){.wres{color:#7fd0a5}}
.mr .wn{display:flex;align-items:center;gap:8px;flex-wrap:wrap}.mr .wn .w{display:inline-block}
.ck{display:inline-flex;align-items:center;gap:4px;padding:1px 8px 1px 5px;border:1px solid var(--line);border-radius:999px;font:600 11.5px/1.7 Mukta,sans-serif;color:var(--mute);cursor:pointer;background:var(--bg);float:right;margin-left:6px}
.ck input{width:15px;height:15px;margin:0;accent-color:#8a1c14}
.pbar{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:8px 0;padding:9px 10px;border:1px solid var(--line);border-radius:12px;background:var(--mantra)}
.pbar .pc{font:600 12.5px/1.5 Mukta,sans-serif;color:var(--mar);flex:1 1 100%}
.pbar button{all:unset;cursor:pointer;padding:6px 11px;border-radius:10px;border:1px solid var(--line);background:var(--card);color:var(--ink);font:600 13px/1.4 Mukta,sans-serif}
.pbar button.pgo{background:#8a1c14;border-color:#8a1c14;color:#fff;flex:1 1 auto;text-align:center}
.pbar button:disabled{opacity:.45;cursor:not-allowed}
.pbar .pmsg{flex:1 1 100%;font:500 13px/1.6 Mukta,sans-serif;color:var(--ink)}.pbar .pmsg a{color:var(--saf);font-weight:600}
.pdfhost{position:fixed;left:-10000px;top:0;width:794px;z-index:-1;pointer-events:none}
.ppg{width:794px;height:1123px;box-sizing:border-box;background:#fff;color:#2a1a12;position:relative;padding:34px 46px 0;display:flex;flex-direction:column;font-family:Mukta,'Noto Sans Devanagari',sans-serif;overflow:hidden}
.ppg::before{content:"";position:absolute;inset:14px;border:1.5px solid #c9a25a;border-radius:4px;pointer-events:none}
.ppg::after{content:"";position:absolute;inset:19px;border:.6px solid #e5d3ad;border-radius:3px;pointer-events:none}
.ph{display:flex;justify-content:space-between;align-items:flex-start;gap:18px;padding:6px 8px 10px;border-bottom:2px solid #8a1c14;position:relative}
.ph::after{content:"";position:absolute;left:0;right:0;bottom:-6px;border-bottom:1px solid #c9a25a}
.pk{font:600 12px/1.4 Mukta,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#a0701e}
.ph h1{margin:2px 0 0;font:700 29px/1.25 'Noto Serif Devanagari',serif;color:#8a1c14}
.ph h2{margin:2px 0 0;font:600 19px/1.3 Georgia,'Times New Roman',serif;color:#4a2a1a;font-style:italic}
.pcont{font:500 12px/1.4 Mukta,sans-serif;color:#8a6a4a;margin-top:3px}
.plogo{width:66px;height:64px;object-fit:contain;flex:none}
.pb{flex:1;min-height:0;overflow:hidden;padding:16px 8px 6px}
.pdet{border:1px solid #e2cfa6;border-radius:10px;background:#fffaf0;padding:8px 16px 7px;margin-bottom:12px}
.pdet h3,.psec{margin:0 0 6px;font:700 16px/1.4 'Noto Serif Devanagari',serif;color:#8a1c14}
.psec{margin:4px 0 10px;padding-bottom:4px;border-bottom:1px solid #e2cfa6}.psec small{color:#8a6a4a;font:500 13px Mukta,sans-serif}
.pdet table{width:100%;border-collapse:collapse}
.pdg{display:grid;grid-template-columns:1fr 1fr;gap:0 18px}
.dc{padding:5px 0;border-top:1px solid #f0e4c8;min-width:0}.dc:nth-child(-n+2){border-top:0}
.dc span{display:block;font:600 11px/1.4 Mukta,sans-serif;color:#a0701e;letter-spacing:.02em}
.dc b{display:block;font:600 14px/1.4 Mukta,sans-serif;color:#2a1a12}
.dc small{display:block;font:italic 400 12px/1.35 Georgia,serif;color:#8a6a4a;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.pkal{margin-top:4px;padding-top:5px;border-top:1px solid #f0e4c8;font:500 12.5px/1.5 Mukta,sans-serif;color:#5a3a22}.pkal b{color:#8a1c14}
.pprep{margin-top:5px;font:500 12px/1.4 Mukta,sans-serif;color:#6a4a32}
.pend .pnote{margin:6px 0 0;padding:5px 10px;font-size:10.5px;line-height:1.45}
.pdet th,.pdet td{text-align:left;vertical-align:top;padding:5px 4px;border-top:1px solid #f0e4c8;font:500 14px/1.45 Mukta,sans-serif}
.pdet tr:first-child th,.pdet tr:first-child td{border-top:0}
.pdet th{width:35%;color:#5a3a22;font-weight:700}
.pdet small{display:block;font:italic 400 12px/1.4 Georgia,serif;color:#8a6a4a}
.pcard{display:flex;gap:12px;border:1px solid #e2cfa6;border-left:5px solid #8a1c14;border-radius:10px;padding:9px 14px;margin-bottom:9px;background:#fff}
.pnum{flex:none;width:30px;height:30px;border-radius:50%;background:#8a1c14;color:#fff;font:700 15px/30px Georgia,serif;text-align:center}
.pc1{flex:1;min-width:0}
.pdate{font:700 22px/1.3 'Noto Serif Devanagari',serif;color:#2a1a12}
.pdate2{font:600 15px/1.4 Georgia,serif;color:#5a3a22;margin-top:1px}
.put{display:inline-block;margin-left:8px;vertical-align:1px;padding:1px 10px;border-radius:999px;background:#c9a25a;color:#fff;font:700 11.5px/1.7 Mukta,sans-serif}
.prow{display:flex;justify-content:space-between;align-items:flex-start;gap:12px}.ptime{flex:none;text-align:right;margin:0;font:800 30px/1.15 Georgia,serif;color:#8a1c14;letter-spacing:.01em;padding:6px 12px;border-radius:10px;background:#fbf3e2;border:1px solid #efdfbd}
.ptime small{display:block;font:500 12px/1.5 Mukta,sans-serif;color:#8a6a4a;letter-spacing:0}
.ptime.sm{flex:initial;text-align:left;margin:8px 0 4px;background:none;border:0;padding:0;font:700 17px/1.45 Mukta,sans-serif}.ptime.sm small{font-size:13px;font-style:italic}
.pline{margin:7px 0 5px;font:500 14.5px/1.55 Mukta,sans-serif;color:#2a1a12}.pline i{font:italic 400 13.5px/1.5 Georgia,serif;color:#4a2a1a}
.ppan{display:flex;flex-wrap:wrap;gap:4px 6px}
.ppan span{padding:1px 9px;border-radius:999px;background:#fbf3e2;border:1px solid #efdfbd;font:500 12px/1.7 Mukta,sans-serif;color:#5a3a22}
.ppan span.ok{background:#eef6ef;border-color:#cfe5d2;color:#2f6f4f}
.pnote{margin:4px 0 10px;padding:8px 12px;border-radius:8px;background:#faf6ee;font:500 11.5px/1.55 Mukta,sans-serif;color:#6a4a32}.pnote i{font-family:Georgia,serif}
.pach{display:flex;align-items:center;gap:16px;padding:9px 16px;border-radius:12px;border:1px solid #c9a25a;background:linear-gradient(135deg,#fffaf0,#fbefd8)}
.pach img{width:84px;height:84px;border-radius:50%;object-fit:cover;flex:none;border:3px solid #c9a25a}
.pan1{font:700 21px/1.3 'Noto Serif Devanagari',serif;color:#8a1c14}
.pan2{font:600 16px/1.35 Georgia,serif;color:#4a2a1a}
.pdeg{font:700 13.5px/1.6 Mukta,sans-serif;color:#a0701e;letter-spacing:.04em}
.porg{font:500 12.5px/1.5 Mukta,sans-serif;color:#6a4a32}
.pf{flex:none;height:54px;margin:0 -12px 20px;padding:8px 18px 0;border-top:1px solid #c9a25a;display:flex;align-items:center;gap:12px;font:500 11.5px/1.5 Mukta,sans-serif;color:#6a4a32;background:#fff}
.pf img{height:30px;width:auto}.pf div{flex:1}.pf b{color:#8a1c14}
.pno{font:600 11.5px Georgia,serif;color:#8a6a4a}
.pcmp .pb{padding-top:12px}.pcmp .pdet{padding:6px 14px 4px;margin-bottom:10px}.pcmp2 .pcard{padding:6px 12px;margin-bottom:6px}.pcmp2 .ptime{font-size:22px;padding:4px 10px}.pcmp2 .pdate{font-size:18px}.pcmp2 .pdate2{font-size:13px}.pcmp2 .pline{margin:3px 0;font-size:12.5px}.pcmp2 .pline i{font-size:11.5px}.pcmp2 .pdet{margin-bottom:8px}.pcmp2 .pach img{width:70px;height:70px}.pcmp2 .pan1{font-size:18px}.pcmp2 .pan2{font-size:14px}
.pcmp .dc{padding:3px 0}.pcmp .pline{font-size:13.5px;line-height:1.45}.pcmp .pline i{font-size:12.5px}.pcmp .ppan span{font-size:11px;line-height:1.55}.pcmp .pdate{font-size:20px}.pcmp .psec{margin:2px 0 7px}.pcmp .pkal{font-size:11.5px}.pcmp .ptime{font-size:26px}.pcmp .ph h1{font-size:27px}
.ppg.npg{padding:34px 44px 62px}.ppg.npg::before,.ppg.npg::after{content:none;display:none}.ppg.npg .pb{padding:12px 0 6px}
.pcmp .pcard{padding:8px 12px;margin-bottom:8px}.pcmp .pline{margin:5px 0 4px}.pcmp .pnote{margin:2px 0 10px;padding:6px 10px}.pcmp .pach{padding:10px 14px}.pcmp .pach img{width:88px;height:88px}

.own{margin:12px 0 4px;padding:12px 14px;border-radius:14px;border:1.5px solid #d9ad3c;background:linear-gradient(110deg,#fff8e7,#fdeec8);color:#3a2414}
.ownck{display:flex;align-items:center;gap:8px;font:500 15.5px/1.4 Mukta,sans-serif;cursor:pointer}.ownck input{width:20px;height:20px;accent-color:#8a1c14}.ownck small{display:block;color:#8a6a4a}.ownck input{flex:none}
#mOwnB{margin-top:10px}.qk{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin-top:8px;font:500 13px Mukta,sans-serif;color:#6a4a32}
.qk button{all:unset;cursor:pointer;padding:5px 12px;border-radius:999px;background:#8a1c14;color:#fff;font:600 13px/1.3 Mukta,sans-serif;touch-action:manipulation}
@media (max-width:420px){.mf{grid-template-columns:1fr}}
@media print{.tabs,.back,.mbox,.skd{display:none}.pn[hidden]{display:block!important}details>*{display:block}}
</style>
'''

nkdata = open(f'{DEV}/tools/sanskar/nkdata.js', encoding='utf-8').read()
janoi = open(f'{DEV}/tools/sanskar/janoi_panchang.js', encoding='utf-8').read()

APP = r'''<script src="../../namkaran/lib/astro.js?v=20261212a"></script>
<script src="../../namkaran/lib/muhurta.js?v=20261212a"></script>
<script src="../../kundli/js/npdf.js?v=npdf1"></script>
<script src="../../kundli/js/cities.js?v=81b6153"></script>
<script src="world-cities.js?v=20261212a"></script>
<script src="../../kundli/js/places-in.js?v=81b6153"></script>
<script src="../../kundli/js/tz-anchors.js?v=81b6153"></script>
<script src="../../kundli/js/place-search.js?v=81b6153"></script>
<script>
(function(){
"use strict";
var M=window.Muhurta,A=window.Astro,$=function(i){return document.getElementById(i)},DAY=864e5;
var CFG=__CFG__;
__NK__
__JANOI__
var TN=["प्रतिपदा","द्वितीया","तृतीया","चतुर्थी","पंचमी","षष्ठी","सप्तमी","अष्टमी","नवमी","दशमी","एकादशी","द्वादशी","त्रयोदशी","चतुर्दशी","पूर्णिमा"];
var MASA=["चैत्र","वैशाख","ज्येष्ठ","आषाढ़","श्रावण","भाद्रपद","आश्विन","कार्तिक","मार्गशीर्ष","पौष","माघ","फाल्गुन"];
var VAAR=["रवि","सोम","मंगल","बुध","गुरु","शुक्र","शनि"];
var FL={ast:"गुरु-शुक्र अस्त",kh:"खरमास",ch:"चातुर्मास",adh:"अधिक मास",ho:"होलाष्टक",pp:"पितृपक्ष",ky:"क्षय तिथि"};
function msa(jd,t){try{var lm=M.lunarMonth(jd),am=MASA[lm.idx]+(lm.adhika?' (अधिक)':''),pu=MASA[t>15?(lm.idx+1)%12:lm.idx];return am+' मास (अमान्त) / '+pu+' मास (पूर्णिमान्त)'}catch(e){return ''}}
function tname(t){if(t===30)return 'अमावस्या';return (t>15?'कृष्ण ':'शुक्ल ')+TN[(t-1)%15]}
var OLDLOC=[["London",51.5072,-0.1276,"Europe/London"],["Leicester",52.6369,-1.1398,"Europe/London"],["Birmingham",52.4862,-1.8904,"Europe/London"],["Manchester",53.4808,-2.2426,"Europe/London"],["Edinburgh",55.9533,-3.1883,"Europe/London"],["Glasgow",55.8642,-4.2518,"Europe/London"],["Ahmedabad",23.0225,72.5714,"Asia/Kolkata"],["Vadodara",22.3072,73.1812,"Asia/Kolkata"],["Surat",21.1702,72.8311,"Asia/Kolkata"],["Rajkot",22.3039,70.8022,"Asia/Kolkata"],["Mumbai",19.076,72.8777,"Asia/Kolkata"],["Delhi",28.6139,77.209,"Asia/Kolkata"]];
NAK.forEach(function(n,i){var o=document.createElement('option');o.value=i;o.textContent=n;$('mNk').appendChild(o)});
RASHI.forEach(function(n,i){var o=document.createElement('option');o.value=i;o.textContent=n;$('mRa').appendChild(o)});
var YOGA=["विष्कुम्भ","प्रीति","आयुष्मान्","सौभाग्य","शोभन","अतिगण्ड","सुकर्मा","धृति","शूल","गण्ड","वृद्धि","ध्रुव","व्याघात","हर्षण","वज्र","सिद्धि","व्यतीपात","वरीयान्","परिघ","शिव","सिद्ध","साध्य","शुभ","शुक्ल","ब्रह्म","इन्द्र","वैधृति"];
var TARA=["जन्म","सम्पत्","विपत्","क्षेम","प्रत्यरि","साधक","वध","मित्र","अतिमित्र"];
var BALA=['namkaran','dolarohan','nishkraman','annaprashan','mundan','karnavedh','vidyarambh','upanayan','keshant','garbhadhan','pumsavan','simant','sutika'];var MOTHER=['garbhadhan','pumsavan','simant','sutika'];
var GARBHA=['garbhadhan','pumsavan','simant'];
var base=function(id){return M.byId[id]};
var X=function(id,o){return Object.assign({},base(id),o||{})};
// ग्रंथ-नियम: श्रीनैमित्तिककर्मप्रकाश (पूर्वार्ध) · मुहूर्त चिन्तामणि
var UTT=[9,10,11,0,1,2];
var CHAUL={id:'mundan',nak:[0,4,6,7,12,13,14,17,21,22,26],ts:[2,3,5,6,7,8,10,11,12,13,15],tk:[],vg:[1,3,4,5],vm:[],sun:UTT,ast:1,kh:1,ch:1,adh:1,lg:[1,2,3,5,6,8,11],lm:[]};
var R={
 garbhadhan:{T:{id:'garbhadhan',nak:[3,4,11,12,14,16,20,21,22,23,25],ts:[1,3,5,10,11,13],tk:[1,3,5,10,11,13],vg:[1,3,4,5],vm:[],night:1},base:'raj',r:[[3,9],[11,11],[13,15]],txt:'रजोदर्शन से 4थी से 16वीं रात्रि (11वीं, 13वीं छोड़कर)'},
 pumsavan:{T:base('pumsavan'),base:'garbh',r:[[30,91]],txt:'गर्भ का दूसरा या तीसरा मास (नैमित्तिककर्मप्रकाश में पृथक् मुहूर्त-नियम नहीं — शेष नियम मुहूर्तचिन्तामणि से)'},
 simant:{T:X('simant',{nak:[12,4,7,18,21,6,11,20,25,3,26],ts:[1,2,3,5,7,10,11,13,15],tk:[1,2,3,5,7,10,11,13],vg:[0,2,4],vm:[]}),base:'garbh',r:[[150,241]],txt:'गर्भ का छठा, आठवाँ या सातवाँ मास (नैमित्तिककर्मप्रकाश)'},
 sutika:{T:{id:'sutika',nak:[0,3,4,10,11,12,14,16,17,20,22,25,26],ts:[1,2,3,5,6,7,8,10,11,12,13,15],tk:[1,2,3,5,6,7,8,10,11,12,13],vg:[0,2,4],vm:[]},base:'birth',r:[[10,40]],txt:'जन्म से दस दिन पूरे होने के बाद',fb:60},
 namkaran:{T:X('namkaran',{nak:[0,3,4,6,7,11,12,14,16,20,21,22,23,25,26],ts:[1,2,3,5,7,10,11,13],tk:[1,2,3,5,7,10,11,13],vg:[1,3,4,5],vm:[],lg:[1,4,7,10],lm:[]}),base:'birth',r:[[10,12],[15,15],[17,17],[21,21],[29,40]],txt:'जन्म से 11वाँ दिन; न हो सके तो 12, 13, 16, 18, 22वाँ दिन या एक मास पर',fb:120},
 dolarohan:{T:{id:'dolarohan',nak:[0,3,4,6,7,11,12,13,14,16,20,21,25,26],ts:[1,2,3,5,6,7,8,10,11,12,13,15],tk:[1,2,3,5,6,7,8,10,11,12,13],vg:[1,3,4,5],vm:[]},base:'birth',r:[[9,9],[11,11],[15,15],[21,21]],txt:'जन्म से 10, 12 (पुत्री 13), 16 या 22वाँ दिन (नैमित्तिककर्मप्रकाश)',fb:40},
 nishkraman:{T:X('nishkraman',{nak:[0,3,4,6,7,11,12,16,20,21,22,25,26],ts:[1,2,3,5,6,7,8,10,11,13,15],tk:[1,2,3,5,6,7,8,10,11],vg:[3,4,5],vm:[]}),base:'birth',r:[[60,121]],txt:'जन्म से तीसरा या चौथा मास'},
 annaprashan:{T:X('annaprashan',{nak:[26,6,4,12,0,22,3,23,11,20,25],ts:[1,2,3,5,6,7,10,11,13,15],tk:[1,2,3,5,6,7,10,11,13],vg:[1,3,4,5],vm:[]}),base:'birth',r:[[150,241]],txt:'जन्म से छठा, आठवाँ या सातवाँ मास — नैमित्तिककर्मप्रकाश (बालिका: पाँचवाँ या सातवाँ — मुहूर्तचिन्तामणि)'},
 mundan:{T:CHAUL,base:'birth',r:[[0,365],[730,1095],[1460,1825],[2190,2555]],txt:'पहला या तीसरा वर्ष (नारद: तीसरा श्रेष्ठ; पाँचवाँ व सातवाँ मध्यम); उत्तरायण, शुक्ल पक्ष'},
 karnavedh:{T:X('karnavedh',{nak:[0,11,12,13,20,22,25,26],ts:[2,3,5,6,7,10,12,13],tk:[2,3,5,6,7,10,12,13],vg:[1,3,4,5],vm:[],mu:[0,7,9,11],mm:[],kh:0,ch:0,adh:0,ast:0}),base:'birth',r:[[180,241],[270,301],[330,361],[730,1095],[1460,1825]],txt:'सातवाँ, आठवाँ, दसवाँ या बारहवाँ मास, अथवा तीसरा या पाँचवाँ वर्ष; मास: कार्तिक, पौष, फाल्गुन, चैत्र'},
 vidyarambh:{T:X('vidyarambh',{nak:[0,4,5,6,7,8,10,12,13,14,16,19,21,22,23,24,26],ts:[2,3,5,7,10,11,12,13],tk:[2,3,5,7,10,11,12,13],vg:[0,1,3,4,5],vm:[],sun:UTT}),base:'birth',r:[[1460,1825]],txt:'पाँचवाँ वर्ष, उत्तरायण'},
 upanayan:{T:X('upanayan',{nak:[0,4,7,12,13,14,17,21,22,23,26],ts:[2,3,5,6,7,10,11,12,13],tk:[2,3,5],vg:[3,4,5],vm:[0,1],sun:null,mu:[10,11,0,1],mm:[2],kh:0}),base:'birth',txt:'गर्भ से 8वाँ (ब्राह्मण), 11वाँ (क्षत्रिय), 12वाँ (वैश्य) वर्ष; माघ से ज्येष्ठ'},
 keshant:{T:Object.assign({},CHAUL,{id:'keshant'}),base:'birth',txt:'ब्राह्मण 16वाँ, क्षत्रिय 22वाँ, वैश्य 24वाँ वर्ष; उत्तरायण (चौल के नियम)'},
 vivah:{T:base('vivah'),base:'none',txt:'आज से आगे 12 मास'}
};
// ---------- engine rules shown in the नियम tab ----------
function list(a,f){return a&&a.length?a.map(f).join(', '):''}
document.querySelectorAll('.er').forEach(function(el){var Q=R[el.getAttribute('data-t')];if(!Q||!Q.T)return;var T=Q.T,h='<h4>गणना में प्रयुक्त मुहूर्त-नियम</h4><dl>';
 h+='<dt>काल</dt><dd>'+Q.txt+'</dd>';
 h+='<dt>नक्षत्र</dt><dd>'+list(T.nak,function(i){return NAK[i]})+'</dd>';
 h+='<dt>शुक्ल पक्ष</dt><dd>'+(list(T.ts,function(t){return TN[t-1]})||'—')+'</dd>';
 h+='<dt>कृष्ण पक्ष</dt><dd>'+(list(T.tk,function(t){return t===15?'अमावस्या':TN[t-1]})||'—')+'</dd>';
 h+='<dt>वार</dt><dd>'+list(T.vg,function(w){return VAAR[w]})+(T.vm&&T.vm.length?' <small>(मध्यम: '+list(T.vm,function(w){return VAAR[w]})+')</small>':'')+'</dd>';
 if(T.sun&&T.sun.join()===UTT.join())h+='<dt>अयन</dt><dd>उत्तरायण (सूर्य मकर से मिथुन)</dd>';
 if(T.mu&&T.mu.length)h+='<dt>मास</dt><dd>'+list(T.mu,function(m){return MASA[m]})+(T.mm&&T.mm.length?' <small>(मध्यम: '+list(T.mm,function(m){return MASA[m]})+')</small>':'')+'</dd>';
 var f=Object.keys(FL).filter(function(k){return T[k]}).map(function(k){return FL[k]});
 h+='<dt>वर्ज्य</dt><dd>'+(f.length?f.join(', ')+'; ':'')+'अशुभ योग, भद्रा (विष्टि), राहुकाल, गण्डान्त</dd></dl>';
 el.innerHTML=h});

// ---------- router / tabs ----------
var cur=null,curTab={};
function show(id,tab){
 document.querySelectorAll('.sv').forEach(function(s){s.hidden=true});
 var v=$('v-'+id)||$('v-home');v.hidden=false;
 var sk=document.querySelector('.skw');
 if(v.id==='v-home'){cur=null;if(sk)$('skHome').appendChild(sk);return}
 cur=id;var slot=v.querySelector('.skslot');if(sk&&slot)slot.appendChild(sk);
 var ms=v.querySelector('.mslot');if(ms){ms.appendChild($('mform'));setup(id)}
 if(id==='namkaran'&&window.lkInit)setTimeout(lkInit,0);
 var bs=v.querySelectorAll('.tabs button'),t=tab||curTab[id]||bs[0].getAttribute('data-p');
 if(!v.querySelector('.pn[data-p="'+t+'"]'))t=bs[0].getAttribute('data-p');
 bs.forEach(function(b){b.setAttribute('aria-selected',b.getAttribute('data-p')===t)});
 v.querySelectorAll('.pn').forEach(function(p){p.hidden=p.getAttribute('data-p')!==t});curTab[id]=t;
}
document.querySelectorAll('.tabs button').forEach(function(b){b.addEventListener('click',function(){var t=b.getAttribute('data-p');history.replaceState(null,'','#'+cur+(t==='niyam'?'':'/'+t));show(cur,t);var tb=b.parentNode;if(tb.getBoundingClientRect().top<0||window.scrollY>tb.offsetTop)window.scrollTo(0,tb.offsetTop-4)})});
/*yf*/window.__SKF=function(d){var P=function(p){return p&&p.lat!=null?{n:p.n,lat:+p.lat,lon:+p.lon,tz:p.tz||'UTC'}:null},a=d.p1||{},w=d.p2||{},k=CFG[cur],x;
 if(d.rd)$('mD').value=d.rd;else if(a.d)$('mD').value=a.d;if(a.t)$('mTm').value=a.t;if(a.g)$('mG').value=a.g==='F'?'f':'b';if(d.vr)$('mV').value=d.vr;
 if(a.pl){x=P(a.pl);$('mBP').value=a.pl.n;PL.bp=x}if(d.cp){x=P(d.cp);$('mEP').value=d.cp.n;PL.ep=x}
 if(w.d)$('mWD').value=w.d;if(w.t)$('mWT').value=w.t;if(w.pl){x=P(w.pl);$('mWP').value=w.pl.n;PL.wp=x}
 if(d.fr&&d.to){$('mOwn').checked=true;$('mOwn').dispatchEvent(new Event('change'));$('mOwnB').hidden=false;$('mF').value=d.fr;$('mT').value=d.to}
 pinfo();if(MOTHER.indexOf(k)>=0)wcalc();save();$('mR').innerHTML=''};
function route(){var h=decodeURIComponent(location.hash.slice(1)).split('/');var id=h[0]==='shishu'?'annaprashan':h[0];if(window.NK_ONLY){id='namkaran';h[1]=h[1]||'lekh'}show(id,h[1]);window.scrollTo(0,0)}
window.addEventListener('hashchange',route);

// ---------- muhurat form ----------
var ST={};try{ST=JSON.parse(localStorage.getItem('sanskar_mu')||'{}')}catch(e){}
try{var old=JSON.parse(localStorage.getItem('shishu_mu')||'null');if(old&&!ST.birth){ST.birth=old.d;ST.tm=old.tm;ST.l=old.l}}catch(e){}
if(ST.l!=null&&!ST.ep){var ol=OLDLOC[+ST.l];if(ol)ST.ep={n:ol[0],lat:ol[1],lon:ol[2],tz:ol[3]}}
if(ST.wnk!=null)$('mNk').value=ST.wnk;if(ST.wra!=null)$('mRa').value=ST.wra;
if(ST.tm)$('mTm').value=ST.tm;if(ST.wd)$('mWD').value=ST.wd;if(ST.wt)$('mWT').value=ST.wt;if(ST.g)$('mG').value=ST.g;if(ST.v)$('mV').value=ST.v;
var BL={birth:'जन्म तारीख',garbh:'गर्भधारण की (अनुमानित) तारीख',raj:'रजोदर्शन (मासिक धर्म आरम्भ) की तारीख'};
function bkind(){var k=CFG[cur];return k==='dugdhapan'||k==='vardhapan'||k==='shashthi'?'birth':(R[k]||{}).base}
function save(){var k=bkind();if(k&&k!=='none')ST[k]=$('mD').value;ST.tm=$('mTm').value;ST.bp=PL.bp;ST.ep=PL.ep;ST.wnk=$('mNk').value;ST.wd=$('mWD').value;ST.wt=$('mWT').value;ST.wp=PL.wp;ST.wra=$('mRa').value;ST.g=$('mG').value;ST.v=$('mV').value;try{localStorage.setItem('sanskar_mu',JSON.stringify(ST))}catch(e){}}
var JWD=['रविवार','सोमवार','मंगलवार','बुधवार','गुरुवार','शुक्रवार','शनिवार'],JMN=['जनवरी','फ़रवरी','मार्च','अप्रैल','मई','जून','जुलाई','अगस्त','सितम्बर','अक्टूबर','नवम्बर','दिसम्बर'];
function jTithi(p,t){var N=['','प्रतिपदा','द्वितीया','तृतीया','चतुर्थी','पंचमी','षष्ठी','सप्तमी','अष्टमी','नवमी','दशमी','एकादशी','द्वादशी','त्रयोदशी','चतुर्दशी','पूर्णिमा'];return (p==='s'?'शुक्ल ':'कृष्ण ')+N[t]}
function jRows(pdf){if(typeof JANOI_P==='undefined')return '';var td=new Date();td.setHours(0,0,0,0);var h='';JANOI_P.groups.forEach(function(g){var rs=g[1].filter(function(r){return pdf||new Date(r[0]+'T12:00:00')>=td});if(!rs.length)return;
  h+='<h3 class="ppm"'+(pdf?' style="margin:12px 0 4px;color:#7a1520;font-size:17px"':'')+'>'+g[0]+'</h3><table class="ppt"'+(pdf?' style="width:100%;border-collapse:collapse;font-size:13.5px"':'')+'><tr><th>तारीख · वार</th><th>तिथि</th><th>नक्षत्र</th><th>चन्द्र / सूर्य राशि</th></tr>'+rs.map(function(r){var d=new Date(r[0]+'T12:00:00'),c=pdf?' style="border:1px solid #d9c08a;padding:5px 6px"':'';return '<tr><td'+c+'><b>'+d.getDate()+' '+JMN[d.getMonth()]+' '+d.getFullYear()+'</b><br><small>'+JWD[d.getDay()]+'</small></td><td'+c+'>'+jTithi(r[1],r[2])+'</td><td'+c+'>'+r[3]+'</td><td'+c+'>'+r[4]+' / '+r[5]+'</td></tr>'}).join('')+'</table>'});return h}
function ppJ(k){var b=$('mPP');if(!b)return;if(k!=='upanayan'||typeof JANOI_P==='undefined'){b.hidden=true;b.innerHTML='';return}
 var cnt=0;JANOI_P.groups.forEach(function(g){cnt+=g[1].length});b.hidden=false;b.open=false;b.innerHTML='<summary>📖 <b>पंचांग अनुसार जनोई (यज्ञोपवीत) मुहूर्त</b> — '+cnt+' तिथियाँ <small>('+JANOI_P.src+', वि.सं. 2083–2084) · खोलने हेतु दबाएँ</small></summary><p class="ppn">पंचांग में दी गई तिथियाँ ज्यों-की-त्यों। हर तारीख का वार, तिथि व मास नियति की गणना से मिलाया गया है। जातक का चन्द्र-बल / गुरु-बल अलग से देखें।</p>'+jRows(false)+'<p><button type="button" class="mgo" id="ppPdf">📄 यह सूची PDF में (WhatsApp पर भेजें)</button></p><p class="ppmsg" id="ppMsg"></p>';
 $('ppPdf').onclick=function(){if(!window.NPDF)return;var bl=[];var w=document.createElement('div');w.innerHTML=jRows(true);var ch=[].slice.call(w.children);for(var i=0;i<ch.length;i+=2)bl.push('<div>'+ch[i].outerHTML+(ch[i+1]?ch[i+1].outerHTML:'')+'</div>');bl.unshift('<p style="margin:0 0 6px">'+JANOI_P.src+' — पंचांग में दी गई तिथियाँ। जातक का चन्द्र-बल / गुरु-बल अलग से देखें।</p>');
  NPDF.make({title:'जनोई (यज्ञोपवीत) मुहूर्त',sub:'पंचांग अनुसार · वि.सं. 2083–2084',blocks:bl,filename:'Janoi-Muhurat-Panchang-2027-2028.pdf',msg:$('ppMsg')}).catch(function(){})};if(window.NPDF&&NPDF.dual)NPDF.dual($('ppPdf'))}
function setup(id){var k=CFG[id],b=bkind();ppJ(k);
 $('lD').hidden=b==='none';$('lDt').textContent=BL[b]||'';$('mD').value=ST[b]||'';
 $('lTm').hidden=b!=='birth'||k==='shashthi';$('lBP').hidden=b!=='birth';$('lEPt').innerHTML=b==='birth'?'संस्कार का स्थान <small>(खाली = जन्म स्थान)</small>':'संस्कार का स्थान <small>(विश्व का कोई भी शहर / गाँव)</small>';
 $('lNk').hidden=$('lRa').hidden=$('lW').hidden=MOTHER.indexOf(k)<0;$('lG').hidden=['namkaran','dolarohan','annaprashan'].indexOf(k)<0;$('lKD').hidden=k!=='namkaran';$('lV').hidden=k!=='upanayan'&&k!=='keshant';
 if(MOTHER.indexOf(k)>=0)wcalc();$('mR').innerHTML=''}
// ---------- स्थान: विश्व का कोई भी शहर / गाँव (कुंडली वाली स्थान-खोज) ----------
var PL={bp:ST.bp||null,ep:ST.ep||null,wp:ST.wp||null};
function pshow(e){return e?e.n+' · '+Math.abs(e.lat).toFixed(2)+'°'+(e.lat>=0?'N':'S')+', '+Math.abs(e.lon).toFixed(2)+'°'+(e.lon>=0?'E':'W')+' · '+e.tz:''}
function pinfo(){$('iWP').textContent=PL.wp?'✅ '+pshow(PL.wp):'';$('iBP').textContent=PL.bp?'✅ '+pshow(PL.bp):'';$('iEP').textContent=PL.ep?'✅ '+pshow(PL.ep):''}
if(PL.bp)$('mBP').value=PL.bp.n;if(PL.wp)$('mWP').value=PL.wp.n;if(PL.ep)$('mEP').value=PL.ep.n;
function mk(e){var rg=(e.region||'').split(', ').filter(Boolean);return {n:(e.label===e.en?e.en:e.label+' ('+e.en+')')+(rg.length?', '+rg[rg.length-1]:''),lat:+e.lat,lon:+e.lon,tz:e.tz||'UTC'}}
var cB=null,cE=null;
if(window.PlaceSearch){cB=PlaceSearch.attach($('mBP'),function(e){PL.bp=mk(e);pinfo();save();$('mR').innerHTML=''});cE=PlaceSearch.attach($('mEP'),function(e){PL.ep=mk(e);pinfo();save();$('mR').innerHTML=''});PlaceSearch.attach($('mWP'),function(e){PL.wp=mk(e);pinfo();wcalc();save();$('mR').innerHTML=''})}
$('mWP').addEventListener('input',function(){PL.wp=null;pinfo();wcalc()});
$('mBP').addEventListener('input',function(){PL.bp=null;pinfo()});$('mEP').addEventListener('input',function(){PL.ep=null;pinfo();if(!$('mEP').value.trim())save()});
pinfo();
['mWD','mWT'].forEach(function(i){$(i).addEventListener('change',function(){wcalc();save();$('mR').innerHTML=''})});
['mD','mTm','mNk','mRa','mG','mV'].forEach(function(i){$(i).addEventListener('change',function(){save();$('mR').innerHTML=''})});
function dOf(a){return Date.UTC(a[0],a[1]-1,a[2])}
function arr(ms){var d=new Date(ms);return [d.getUTCFullYear(),d.getUTCMonth()+1,d.getUTCDate()]}
function today(){var o={};new Intl.DateTimeFormat('en-GB',{timeZone:(loc()||{zone:'Europe/London'}).zone,year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(new Date()).forEach(function(p){o[p.type]=p.value});return Date.UTC(+o.year,o.month-1,+o.day)}
function hiD(ms){return new Intl.DateTimeFormat('hi-IN',{timeZone:'UTC',weekday:'long',day:'numeric',month:'long',year:'numeric'}).format(new Date(ms))}
function tm(jd,z){return new Intl.DateTimeFormat('en-GB',{timeZone:z,hourCycle:'h23',hour:'2-digit',minute:'2-digit'}).format(new Date((jd-2440587.5)*DAY))}
function P2L(e){return e?{name:e.n,lat:e.lat,lon:e.lon,zone:e.tz}:null}
function loc(){return P2L(PL.ep||PL.bp)}
function bloc(){return P2L(PL.bp||PL.ep)}
function di(ms,L){var a=arr(ms);return M.dayInfo(a[0],a[1],a[2],L)}
var busy=0,run=0;
function scan(ranges,fn,max,done){var L=loc(),i=0,ms=ranges.length?ranges[0][0]:0,found=0,my=++run;
 (function step(){if(my!==run)return;var t0=Date.now();
  while(i<ranges.length&&Date.now()-t0<40){if(ms>ranges[i][1]){i++;if(i<ranges.length)ms=ranges[i][0];continue}
   var d=di(ms,L);if(d&&fn(d,ms,L))found++;ms+=DAY;if(found>=max){i=ranges.length;break}}
  if(i<ranges.length)setTimeout(step,0);else done(found)})()}
function birthJd(){var dv=$('mD').value,tv=$('mTm').value;if(!dv||!tv)return null;var p=dv.split('-').map(Number),q=tv.split(':').map(Number),L=bloc();
 var off=A.tzOffsetMinutes(Date.UTC(p[0],p[1]-1,p[2],q[0],q[1]),L.zone);return (Date.UTC(p[0],p[1]-1,p[2],q[0],q[1])-off*60000)/DAY+2440587.5}
function moonAt(jd){var s=A.siderealPositionsAt(jd),NKD=360/27;return {nk:Math.floor(s.Moon/NKD),pada:Math.floor((s.Moon%NKD)/(NKD/4)),rashi:Math.floor(s.Moon/30),t:Math.floor((((s.Moon-s.Sun)%360+360)%360)/12)+1}}
function birthT(){var jd=birthJd();if(jd==null){var b=di(dOf($('mD').value.split('-').map(Number)),bloc());return b?b.samples[0].t:null}return moonAt(jd).t}
function ord(n){return n+'वाँ'}
function wins(d,L,list){return list.slice(0,1).map(function(w){return '<span class="w">⭐ शुभ मुहूर्त</span><small>'+tname(w.t)+' · '+NAK[w.nk]+' नक्षत्र · '+msa(w.start,w.t)+'</small>'}).join('')}
var LK_MANO=__MANO__,MASA_NAMA=__MASANAMA__,MASA_NAMA_F=__MASANAMAF__,NAK_NAMA=__NAKNAMA__,LKCSS=__LKCSS__;
function rom(t){var C={'क':'k','ख':'kh','ग':'g','घ':'gh','ङ':'n','च':'ch','छ':'chh','ज':'j','झ':'jh','ञ':'n','ट':'t','ठ':'th','ड':'d','ढ':'dh','ण':'n','त':'t','थ':'th','द':'d','ध':'dh','न':'n','प':'p','फ':'ph','ब':'b','भ':'bh','म':'m','य':'y','र':'r','ल':'l','व':'v','श':'sh','ष':'sh','स':'s','ह':'h','ळ':'l'},
 V={'अ':'a','आ':'a','इ':'i','ई':'i','उ':'u','ऊ':'u','ऋ':'ri','ए':'e','ऐ':'ai','ओ':'o','औ':'au'},Mt={'ा':'a','ि':'i','ी':'i','ु':'u','ू':'u','ृ':'ri','े':'e','ै':'ai','ो':'o','ौ':'au'};
 return String(t).split(/(\s+|[\/(),·—-])/).map(function(w){var o='',ch=[...w];for(var i=0;i<ch.length;i++){var c=ch[i],n=ch[i+1];
  if(C[c]){o+=C[c];if(n==='्'){i++}else if(Mt[n]){o+=Mt[n];i++}else{var e=!ch[i+1]||!/[\u0900-\u097F]/.test(ch[i+1]);if(!(e&&o.length>1&&ch[i-1]!=='्'))o+='a'}}
  else if(V[c])o+=V[c];else if(c==='ं'||c==='ँ')o+='n';else if(c==='ः')o+='h';else if(Mt[c])o+=Mt[c];else if(c!=='़')o+=c}
  return o?o.charAt(0).toUpperCase()+o.slice(1):o}).join('')}
function naamData(){var jd=birthJd();if(jd==null)return null;var b=moonAt(jd),boy=$('mG').value!=='f',kd=($('mKD').value||'').trim().replace(/\s+/g,'');
 var lm=null;try{lm=M.lunarMonth(jd)}catch(e){}var ai=lm?lm.idx:null,pi=ai==null?null:(b.t>15?(ai+1)%12:ai);
 var nn=NAK_NAMA[b.nk<=20?b.nk:b.nk+1];
 return {b:b,boy:boy,ak:PADA[b.nk][b.pada],nak:NAK[b.nk],dev:NAK_DEVA[b.nk],
  dn:kd?(boy?kd+'भक्त':kd+'भक्ता'):'',kd:kd,
  mn:ai==null?null:(boy?MASA_NAMA[ai]:[MASA_NAMA[ai][0],MASA_NAMA_F[ai]]),mnp:(pi!=null&&pi!==ai)?(boy?MASA_NAMA[pi]:[MASA_NAMA[pi][0],MASA_NAMA_F[pi]]):null,adh:lm&&lm.adhika,
  nn:boy?nn:null}}
function janmaPK(){var jd=birthJd(),L=bloc();if(jd==null||!L||!window.PK)return null;var dv=$('mD').value.split('-').map(Number);
 try{var c=PK.compute((jd-2440587.5)*864e5,{y:dv[0],m:dv[1],d:dv[2]},L.lat,L.lon);c.pk=c.paksha?'कृष्ण':'शुक्ल';c.mA=(c.adhik?'अधिक ':'')+c.masa;c.mP=(c.adhik?'अधिक ':'')+c.pmasa;
  c.lek='श्रीगणेशाय नमः। '+PK.sakaWords(c.saka)+' श्रीशालिवाहन-शके '+c.sakaName+'नाम संवत्सरे, '+PK.vikWords(c.vikG)+' विक्रमाब्दे '+c.vikName+'नाम संवत्सरे, '+c.ayana+' '+c.ritu+'-ऋतौ, '+c.mA+'-मासे, '+c.pk+'-पक्षे, '+c.tithiLoc+'-तिथौ, '+c.vaar+'-वासरे, '+c.naks+'-नक्षत्रे, '+c.yoga+'-योगे, '+c.kar1+'-करणे, '+c.moonR+'-राशिस्थिते चन्द्रे शुभ-मुहूर्ते जातस्य शिशोः';return c}catch(e){return null}}
function naamPatra(){var d=naamData();if(!d)return '';var c=janmaPK();
 var g=function(h,v){return '<div><i>'+h+'</i><b>'+v+'</b></div>'};
 var pkH=c?'<div class="jpk"><h4>🗓️ जन्म पञ्चाङ्ग <small>(जन्म स्थान व समय के अनुसार)</small></h4><div class="jg">'+
  g('संवत्','विक्रम '+c.vikG+' · शक '+c.saka)+g('संवत्सर',c.vikName)+g('अयन · ऋतु',c.ayana.replace(/े$/,'')+' · '+c.ritu)+
  g('मास','<span>'+c.mA+'</span> <small>(अमान्त)</small>'+(c.mP!==c.mA?' / '+c.mP+' <small>(पूर्णिमान्त)</small>':''))+g('पक्ष · तिथि',c.pk+' '+c.tithi)+g('वार',c.vaarN)+
  g('नक्षत्र · चरण',c.naks+' · '+(d.b.pada+1)+'वाँ चरण')+g('योग · करण',c.yoga+' · '+c.kar1)+g('चन्द्र राशि',c.moonR)+g('सूर्य राशि',c.sunR)+'</div></div>':'';
 var r=function(h,v,n){return '<tr><th>'+h+'</th><td><b>'+v+'</b>'+(n?'<small>'+n+'</small>':'')+'</td></tr>'};
 return '<div class="npt"><h4>📜 नामकरण — चार नाम <small>(श्रीनैमित्तिककर्मप्रकाश)</small></h4><table>'+
  r('1. देवता-नाम',d.dn||'—',d.kd?'कुलदेवता “'+esc(d.kd)+'” के साथ “'+(d.boy?'भक्त':'भक्ता')+'” (ग्रन्थ)':'ऊपर कुलदेवता / इष्टदेव का नाम भरें, फिर “मुहूर्त देखें” दबाएँ')+
  r('2. मास-नाम',d.mn?d.mn[1]:'—',d.mn?'जन्म-मास: '+d.mn[0]+(d.adh?' (अधिक)':'')+' (अमान्त)'+(d.mnp?' · पूर्णिमान्त गणना में '+d.mnp[0]+' मास → '+d.mnp[1]:''):'')+
  r('3. नक्षत्र-नाम',d.nn?d.nn[1]:'—',d.nn?'जन्म-नक्षत्र: '+d.nak:'आश्वलायन मुनि ने कन्या के नक्षत्र-नाम का निषेध किया है — इसलिए कन्या का नक्षत्र-नाम नहीं रखा जाता (ग्रन्थ पृ. ३०२)')+
  r('4. व्यावहारिक नाम','“'+d.ak+'” से',d.boy?'बोलचाल का नाम — नामाक्षर से आरम्भ; बालक के नाम में सम अक्षर (2, 4)':'बोलचाल का नाम — नामाक्षर से आरम्भ; बालिका के नाम में विषम अक्षर (3, 5), “आ” से अन्त')+
  '</table><p class="nptn">नक्षत्र-देवता: <b>'+d.dev+'</b> · चारों नाम काँसे की थाली में चावल पर सोने की सलाई से लिखकर पूजन किया जाता है।</p>'+(c?'<div class="lek"><h4>✍️ थाली में लेखन</h4><p>'+c.lek+' —</p><ol><li>देवता-नाम: <b>'+(d.dn||'……')+'</b></li><li>मास-नाम: <b>'+(d.mn?d.mn[1]:'……')+'</b></li>'+(d.nn?'<li>नक्षत्र-नाम: <b>'+d.nn[1]+'</b></li>':'')+'<li>व्यावहारिक नाम: <b>'+d.ak+'……</b></li></ol></div>':'')+'</div>'+pkH}
function akshar(){var jd=birthJd();if(jd==null)return '<div class="kal">नामाक्षर के लिए <b>जन्म समय</b> भी भरें।</div>';
 var b=moonAt(jd),pl=PADA[b.nk],boy=$('mG').value!=='f';
 return '<div class="ak"><div class="big">'+pl[b.pada]+'<small>नामाक्षर</small></div><p><b>'+NAK[b.nk]+'</b> नक्षत्र, '+(b.pada+1)+'वाँ चरण · राशि <b>'+RASHI[b.rashi]+'</b><br>चारों चरण-अक्षर: '+pl.join(' · ')+'<br>राशि-अक्षर (गुजराती परम्परा): <b>'+RASHI_HI[b.rashi]+'</b> · '+RASHI_GU[b.rashi]+'<br><small>नक्षत्र देवता: '+NAK_DEVA[b.nk]+' · '+(boy?'बालक: सम अक्षरों (2, 4) का नाम शुभ':'बालिका: विषम अक्षरों (3, 5) का नाम शुभ')+'</small></p></div>'+(GANDA.indexOf(b.nk)>=0?'<div class="kal">⚠️ '+NAK[b.nk]+' गण्डमूल नक्षत्र है — 27वें दिन इसी नक्षत्र में मूल-शान्ति का विचार करें।</div>':'')+naamPatra()}

// ---------- लेखन कार्य (नामकरण) ----------
var LK={p:null,att:0},SYS={in:{tz:'Asia/Kolkata',lat:23.1765,lon:75.7885,n:'भारत (IST)'},np:{tz:'Asia/Kathmandu',lat:27.7172,lon:85.324,n:'नेपाल (NPT)'},uk:{tz:'Europe/London',lat:51.5072,lon:-0.1276,n:'UK (लन्दन)'}};
var BSM=['वैशाख','जेठ','असार','साउन','भदौ','असोज','कात्तिक','मंसिर','पुस','माघ','फागुन','चैत'];
function lkCiv(ms,tz){var o=ms+A.tzOffsetMinutes(ms,tz)*60000,d=new Date(o);return {y:d.getUTCFullYear(),m:d.getUTCMonth()+1,d:d.getUTCDate(),h:d.getUTCHours(),mi:d.getUTCMinutes(),ms0:Date.UTC(d.getUTCFullYear(),d.getUTCMonth(),d.getUTCDate())}}
function lkInit(){if(LK.init)return lkRun();LK.init=1;
 if(window.PlaceSearch)PlaceSearch.attach($('lkP'),function(e){LK.p=mk(e);lkRun()});
 $('lkP').addEventListener('input',function(){LK.p=null;lkRun()});
 ['lkN','lkG','lkK','lkO','lkD','lkT','lkS'].forEach(function(i){$(i).addEventListener('input',lkRun);$(i).addEventListener('change',lkRun)});
 $('lkReset').onclick=lkReset;$('lkPdf').onclick=lkPdf;if(window.NPDF&&NPDF.dual)NPDF.dual($('lkPdf'));lkRun()}
function lkReset(){['lkN','lkK','lkO','lkD','lkT','lkP'].forEach(function(i){$(i).value=''});$('lkG').value='b';$('lkS').value='b';LK.p=null;LK.noFill=1;LK.gs=1;$('lkMsg').innerHTML='';lkRun();$('lkN').focus()}
function lkFill(){if(LK.noFill)return;if(!$('lkD').value&&$('mD').value)$('lkD').value=$('mD').value;if(!$('lkT').value&&$('mTm').value)$('lkT').value=$('mTm').value;
 if(!LK.p&&PL.bp){LK.p=PL.bp;$('lkP').value=PL.bp.n}if(!$('lkK').value&&$('mKD').value)$('lkK').value=$('mKD').value;if(!LK.gs){$('lkG').value=$('mG').value;LK.gs=1}}
function lkData(){var dv=$('lkD').value,tv=$('lkT').value,P=LK.p;if(!dv||!tv||!P)return null;
 var a=dv.split('-').map(Number),q=tv.split(':').map(Number),u=Date.UTC(a[0],a[1]-1,a[2],q[0],q[1]),ms=u-A.tzOffsetMinutes(u,P.tz)*60000,jd=ms/DAY+2440587.5;
 var sy=$('lkS').value,S=SYS[sy]||{tz:P.tz,lat:P.lat,lon:P.lon,n:'जन्म स्थान'},cv=lkCiv(ms,S.tz),c;
 try{c=PK.compute(ms,{y:cv.y,m:cv.m,d:cv.d},S.lat,S.lon)}catch(e){return null}
 var b=moonAt(jd),boy=$('lkG').value!=='f',kd=($('lkK').value||'').trim().replace(/\s+/g,'');
 var lm=null;try{lm=M.lunarMonth(jd)}catch(e){}var ai=lm?lm.idx:0,pi=c.paksha?(ai+1)%12:ai;
 c.pk=c.paksha?'कृष्ण':'शुक्ल';c.mA=(c.adhik?'अधिक ':'')+c.masa;c.mP=(c.adhik?'अधिक ':'')+c.pmasa;
 var mi=sy==='np'?pi:ai,mainM=sy==='np'?c.mP:c.mA;
 var sun=A.siderealPositionsAt(jd).Sun,r=Math.floor(sun/30),t0=jd;while(Math.floor(A.siderealPositionsAt(t0-1).Sun/30)===r)t0-=1;var lo=t0-1,hi=t0;for(var k=0;k<20;k++){var md=(lo+hi)/2;if(Math.floor(A.siderealPositionsAt(md).Sun/30)===r)hi=md;else lo=md}
 var sk=lkCiv((hi-2440587.5)*DAY,'Asia/Kathmandu'),gate=Math.round((cv.ms0-sk.ms0)/DAY);if(gate<1)gate=1;
 var bs={y:cv.y+(r<=8&&cv.m>=4?57:56),m:BSM[r],d:gate};
 var nn=NAK_NAMA[b.nk<=20?b.nk:b.nk+1],nm=($('lkN').value||'').trim(),ak=PADA[b.nk][b.pada];
 var first=nm?[...nm].slice(0,2).join(''):'',okA=nm&&PADA[b.nk].some(function(x){return nm.indexOf(x)===0||nm.indexOf(x.charAt(0))===0&&x.length===1});
 var okP=nm&&(nm.indexOf(ak)===0||(ak.length===1&&nm.charAt(0)===ak));
 return {c:c,b:b,boy:boy,kd:kd,sy:sy,S:S,cv:cv,bs:bs,mainM:mainM,nm:nm,ak:ak,okP:okP,okA:okA,
  dn:kd?(boy?kd+'भक्त':kd+'भक्ता'):'',dn2:'',mn:boy?MASA_NAMA[mi]:[MASA_NAMA[mi][0],MASA_NAMA_F[mi]],mnName:MASA_NAMA[mi][0],nn:boy?nn:null,dev:NAK_DEVA[b.nk],
  g:($('lkO').value||'').trim().replace(/\s*गोत्र$/,''),place:LK.p.n,
  lek:'श्रीगणेशाय नमः। '+PK.sakaWords(c.saka)+' श्रीशालिवाहन-शके '+c.sakaName+'नाम संवत्सरे, '+PK.vikWords(c.vikG)+' विक्रमाब्दे '+c.vikName+'नाम संवत्सरे, '+c.ayana+' '+c.ritu+'-ऋतौ, '+mainM+'-मासे, '+c.pk+'-पक्षे, '+c.tithiLoc+'-तिथौ, '+c.vaar+'-वासरे, '+c.naks+'-नक्षत्रे, '+c.yoga+'-योगे, '+c.kar1+'-करणे, '+c.moonR+'-राशिस्थिते चन्द्रे '+(($('lkO').value||'').trim()?($('lkO').value.trim().replace(/\s*गोत्र$/,'').replace(/\s+/g,''))+(boy?'-गोत्रोत्पन्नस्य ':'-गोत्रोत्पन्नायाः '):'')+(boy?'जातस्य शिशोः':'जातायाः कन्यायाः')+' नामकरणम्।'}}
function lkHTML(d,pdf){var c=d.c,p2=function(n){return String(n).padStart(2,'0')},E=esc;
 var g=function(h,v){return '<div><i>'+h+'</i><b>'+v+'</b></div>'};
 var mon=d.sy==='np'?g('मास (पूर्णिमान्त)',c.mP)+g('विक्रम संवत् (सौर)',d.bs.y+' '+d.bs.m+' '+d.bs.d+' गते'):d.sy==='in'?g('मास — अमान्त (गुजरात, महाराष्ट्र)',c.mA)+g('मास — पूर्णिमान्त (उत्तर भारत)',c.mP):g('मास (अमान्त / पूर्णिमान्त)',c.mA+(c.mP!==c.mA?' / '+c.mP:''));
 var nmRow=d.nm?'<b class="lkbig">'+E(d.nm)+'</b>'+(d.okP?'<small>✓ नामाक्षर “'+d.ak+'” से आरम्भ</small>':d.okA?'<small>✓ जन्म-नक्षत्र के अक्षर से आरम्भ (चरण-अक्षर “'+d.ak+'”)</small>':'<small>ℹ️ जन्म-नामाक्षर “'+d.ak+'” है ('+PADA[d.b.nk].join(' · ')+')</small>'):'<b>“'+d.ak+'” से</b><small>ऊपर शिशु का नया नाम भरें</small>';
 var r=function(h,v,n){return '<tr><th>'+h+'</th><td><b>'+v+'</b>'+(n?'<small>'+n+'</small>':'')+'</td></tr>'};
 return '<div class="lkp">'+(pdf?'':'<div class="lkom">॥ श्रीगणेशाय नमः ॥</div>')+
  '<div class="lkwho">'+(d.boy?'पुत्र':'पुत्री')+(d.nm?' <b>'+E(d.nm)+'</b>':'')+(d.g?' · गोत्र: <b>'+E(d.g)+'</b>':'')+'<br>जन्म: '+hiD(d.cv.ms0)+', '+p2(d.cv.h)+':'+p2(d.cv.mi)+' ('+d.S.n+' समय) · '+E(d.place)+'</div>'+
  '<div class="lek"><h4>✍️ थाली में लेखन</h4><p>'+d.lek+'</p><ol><li>देवता-नाम: <b>'+(d.dn||'……')+'</b></li><li>मास-नाम: <b>'+d.mn[1]+'</b></li>'+(d.nn?'<li>नक्षत्र-नाम: <b>'+d.nn[1]+'</b></li>':'')+'<li>व्यावहारिक नाम: <b>'+(d.nm?E(d.nm):d.ak+'……')+'</b></li></ol></div>'+
  '<div class="npt"><h4>📜 चार नाम</h4><table>'+
  r('1. देवता-नाम',d.dn||'—',d.kd?'कुलदेवता “'+E(d.kd)+'” से':'कुलदेवता / इष्टदेव का नाम भरें')+
  r('2. मास-नाम',d.mn[1],'जन्म-मास: '+d.mnName+(d.sy==='np'?' (पूर्णिमान्त)':' (अमान्त)'))+
  r('3. नक्षत्र-नाम',d.nn?d.nn[1]:'—',d.nn?'जन्म-नक्षत्र: '+c.naks:'आश्वलायन मुनि ने कन्या के नक्षत्र-नाम का निषेध किया है — इसलिए कन्या का नक्षत्र-नाम नहीं रखा जाता (ग्रन्थ पृ. ३०२)')+
  '<tr><th>4. व्यावहारिक नाम</th><td>'+nmRow+'</td></tr></table></div>'+lkRules(d)+lkKarn(d)+
  '<div class="jpk"><h4>🗓️ जन्म पञ्चाङ्ग <small>('+d.S.n+' के अनुसार)</small></h4><div class="jg">'+
  g('संवत्','विक्रम '+c.vikG+' · शक '+c.saka)+g('संवत्सर',c.vikName)+g('अयन · ऋतु',c.ayana.replace(/े$/,'')+' · '+c.ritu)+mon+
  g('पक्ष · तिथि',c.pk+' '+c.tithi)+g('वार',c.vaarN)+g('नक्षत्र · चरण',c.naks+' · '+(d.b.pada+1)+'वाँ चरण')+g('नक्षत्र-देवता',d.dev)+
  g('योग · करण',c.yoga+' · '+c.kar1)+g('चन्द्र राशि',c.moonR+' <small>(राशि-अक्षर: '+RASHI_HI[d.b.rashi]+')</small>')+g('सूर्य राशि',c.sunR)+g('नामाक्षर',d.ak)+'</div>'+
  (d.sy==='np'?'<p class="nptn">नेपाल: विक्रम संवत् का सौर-मास/गते गणित से निकाला है — एक बार नेपाली पात्रो से मिला लें।</p>':'')+'</div></div>'}

function asi(n){if(!n)return '«अमुक»असि';var l=n.slice(-1);
 if(l==='्'){var q=n.slice(-2,-1),m={'क':'ग','च':'ज','ट':'ड','त':'द','प':'ब'};return n.slice(0,-2)+(m[q]||q)+'सि'}
 if(l==='ा')return n+'सि';if(l==='ि'||l==='ु')return n+'रसि';if(l==='ी')return n.slice(0,-1)+'्यसि';
 if(/[\u0915-\u0939]/.test(l))return n+'ोऽसि';return n+' असि'}
function akCount(n){return (String(n).match(/[\u0905-\u0914]|[\u0915-\u0939\u0958-\u095F](?!\u094D)/g)||[]).length}
function lkRules(d){if(!d.nm)return '<div class="lnr"><h4>📏 नाम के नियम <small>(ग्रन्थ पृ. २९९–३०२)</small></h4><p class="nptn">ऊपर शिशु का नया नाम भरें — ग्रन्थ के नियमों से जाँच यहाँ दिखेगी।</p>'+lkRuleTxt(d)+'</div>';
 var n=d.nm,k=akCount(n),ch=[...n],f=ch[0],mid=n.slice(1,-1),ck=function(ok,t){return '<li class="'+(ok?'ok':'no')+'">'+(ok?'✓ ':'• ')+t+'</li>'},L=[];
 if(d.boy){L.push(ck(k===2||k===4,'अक्षर: <b>'+k+'</b> — बालक का नाम दो या चार अक्षर का (सम) हो'));
  L.push(ck('गघङजझञडढणदधनबभमह'.indexOf(f)>=0,'पहला अक्षर “'+f+'” — घोष अक्षर (ग घ ङ ज झ ञ ड ढ ण द ध न ब भ म ह) से आरम्भ हो'));
  L.push(ck(/[यरलव]/.test(mid),'बीच में अन्तःस्थ अक्षर (य र ल व) हो'))}
 else{L.push(ck(k===3||k===5,'अक्षर: <b>'+k+'</b> — कन्या का नाम तीन या पाँच अक्षर का (विषम) हो'));
  L.push(ck(/ा$/.test(n),'अन्त में “आ” — कन्या का नाम आकारान्त हो'))}
 L.push(ck(d.okP||d.okA,'जन्म-नक्षत्र का नामाक्षर “'+d.ak+'” ('+NAK[d.b.nk]+' के चरण-अक्षर: '+PADA[d.b.nk].join(' · ')+')'));
 return '<div class="lnr"><h4>📏 “'+esc(n)+'” — नाम के नियम <small>(ग्रन्थ पृ. २९९–३०२)</small></h4><ul class="lck">'+L.join('')+'</ul>'+lkRuleTxt(d)+'</div>'}
function lkRuleTxt(d){return d.boy?'<ul class="lrt"><li>नाम मंगल, सुख व शुभ अर्थ वाला हो; अन्त में तद्धित-प्रत्यय नहीं, कृत्-प्रत्यय हो।</li><li>ब्राह्मण के नाम के अन्त में “शर्मा” (या “देव”), क्षत्रिय के “वर्मा” (या “सिंह”, “वीर”), वैश्य के “गुप्त” (या “भूति”) जोड़ें।</li><li>निरर्थक, अमंगल या उपहास वाले नाम न रखें; नाम व्याकरण व धर्मशास्त्र जानने वाले ब्राह्मण की सम्मति से रखें।</li></ul>'
 :'<ul class="lrt"><li>कन्या का नाम विद्या, तप, ज्ञान, लक्ष्मी, विजय, रूप, समृद्धि जैसे शुभ अर्थ वाला हो।</li><li>पवित्र सती, पुण्य नदियाँ (गंगा, यमुना, नर्मदा, त्रिवेणी, गोदावरी) तथा लक्ष्मी, पार्वती, सरस्वती के पर्याय वाले नाम उत्तम — जैसे शिवा, शान्ता, सुभद्रा, रमा, कान्ता, पद्मा, नित्या, कमला, जया, विजया, सुशीला, भारती, गौरी।</li><li>निरर्थक, अमंगल या उपहास वाले नाम न रखें।</li></ul>'}
function lkKarn(d){var b=d.boy,K=b?'हे कुमार':'हे कुमारि',AY=b?'आयुष्मान् भव सौम्य ':'आयुष्मती भव सौम्ये ',SB=' सर्वान्ब्राह्मणानभिवादय।',nm=d.nm||'«व्यावहारिक नाम»',dn=d.dn||'«कुलदेवता»'+(b?'भक्त':'भक्ता'),mn=d.mn[1],nn=d.nn?d.nn[1]:null;
 var sk=function(t){return '<p class="mz mzv">'+t+'</p>'},st=function(h,t){return '<li><b>'+h+'</b>'+(t?' — '+t:'')+'</li>'};
 var ear=[K+' त्वं '+asi(dn)+'।',K+' त्वं मासनाम्ना '+asi(mn)+'।'].concat(nn?[K+' त्वं '+asi(nn)+'।']:[]).concat([K+' त्वं व्यावहारिकनाम्ना '+asi(nm)+'।']);
 var V=function(x){return b?x:x.replace(/ा$/,'े')};var ab=[[K+' त्वं '+asi(dn)+SB,AY+V(dn)+'।'],[K+' त्वं मासनाम्ना '+asi(mn)+SB,AY+V(mn)+'।']].concat(nn?[[K+' त्वं नाक्षत्रनाम्ना '+asi(nn)+SB,AY+nn+'।']]:[]).concat([[K+' त्वं व्यवहारनाम्ना '+asi(nm)+SB,AY+V(nm)+'।']]);
 return '<div class="lkr"><h4>👂 नाम-देवता पूजन, कर्ण में नाम-श्रवण व अभिवादन <small>(ग्रन्थ पृ. ३०३–३०६)</small></h4>'+
  (b?'':'<p class="nptn">ग्रन्थ में ये वाक्य बालक के लिए दिए हैं; बालिका हेतु यहाँ “हे कुमारि” व “आयुष्मती भव सौम्ये” — स्त्रीलिंग रूप दिए हैं।</p>')+
  '<ol class="lks">'+st('नाम-देवता पूजन का सङ्कल्प','थाली में लिखे नामों के अधिष्ठाता देवता का पूजन:')+'</ol>'+sk('अस्य शिशोर्दीर्घायुष्यप्राप्त्यर्थं नामदेवतापूजनं करिष्ये।')+
  '<p class="nptn">इस मन्त्र से नाम-देवता की प्रतिष्ठा:</p>'+sk(LK_MANO)+'<p class="nptn">फिर “<b>नामदेवताभ्यो नमः</b>” से आवाहन, आसन, पाद्य, अर्घ्य, आचमन, स्नान, वस्त्र, उपवीत, गन्ध, पुष्प, धूप, दीप, नैवेद्य, नमस्कार, प्रदक्षिणा, विसर्जन — षोडशोपचार पूजन।</p>'+
  '<ol class="lks" start="2">'+st('दाहिने कान में नाम','माता की गोद में बैठे शिशु के दाहिने कान के पास मुख रखकर पिता धीमे स्वर में (केवल पास बैठे लोग सुनें) '+(b?'चारों':'तीनों')+' नाम बोले:')+'</ol>'+ear.map(sk).join('')+
  '<ol class="lks" start="3">'+st('नाम-प्रतिष्ठा','पिता व ब्राह्मण शिशु पर कुमकुम-अक्षत डालकर बोलें:')+'</ol>'+sk('नाम सुप्रतिष्ठितमस्तु।')+
  '<ol class="lks" start="4">'+st('अभिवादन','पिता हर नाम से सम्बोधन कर शिशु से ब्राह्मणों को प्रणाम कराए; हर बार ब्राह्मण (न हों तो पिता) प्रतिवचन बोलें:')+'</ol>'+
  ab.map(function(x,i){return '<div class="lab"><span>'+(i+1)+'</span>'+sk(x[0])+'<p class="lpv">प्रतिवचन: <b>'+x[1]+'</b></p></div>'}).join('')+
  '<ol class="lks" start="5">'+st('आशीर्वाद','ब्राह्मण (न हों तो पिता) आशीर्वाद का मन्त्र बोलें:')+'</ol>'+sk('ॐ वेदोऽसि येन त्वं देव वेद देवेभ्यो वेदो भवस्तेन मह्यं वेदो भूयाः॥')+
  '<p class="nptn">इसके बाद पिता शिशु की नाभि के पास बैठकर दाहिने कान के पास आयुष्य-मन्त्र (“ॐ अग्निरायुष्मान्…” सात मन्त्र) व “त्र्यायुषम्” बोलकर कुमकुम-अक्षत डाले — पूरे मन्त्र “पूजा विधि” टैब में।</p></div>'}
function lkRun(){lkFill();var d=lkData(),o=$('lkOut');
 if(!d){var m=[];if(!$('lkD').value)m.push('जन्म तारीख');if(!$('lkT').value)m.push('जन्म समय');if(!LK.p)m.push('जन्म स्थान (सूची से चुनें)');o.innerHTML='<div class="kal">शेष: '+m.join(', ')+'</div>';$('lkBtn').hidden=true;return}
 o.innerHTML=lkHTML(d,false);$('lkBtn').hidden=false}
function lkPdf(){var d=lkData();if(!d||!window.NPDF)return;var w=document.createElement('div');w.innerHTML=lkHTML(d,true);var bl=[].slice.call(w.firstChild.children).map(function(x){return x.outerHTML});var j=bl.pop();bl.splice(1,0,j.replace('class="jg"','class="jg" style="grid-template-columns:1fr 1fr 1fr"'));
 bl.unshift('<style>'+LKCSS+'</style><div class="lkom">॥ श्रीगणेशाय नमः ॥</div>');
 NPDF.make({title:'नामकरण संस्कार — लेखन पत्र',sub:(d.nm?d.nm+' · ':'')+'चार नाम, जन्म पञ्चाङ्ग व नाम-श्रवण · '+d.S.n,blocks:bl,filename:'Namkaran-Lekhan-'+(d.nm?rom(d.nm):'Patra')+'.pdf',msg:$('lkMsg')}).catch(function(){})}
window.lkInit=lkInit;
// ---------- PDF (हिन्दी + English) ----------
var RES=[],CTX=null;
var NAMES=__NAMES__;
var NAK_EN=["Ashwini","Bharani","Krittika","Rohini","Mrigashira","Ardra","Punarvasu","Pushya","Ashlesha","Magha","Purva Phalguni","Uttara Phalguni","Hasta","Chitra","Swati","Vishakha","Anuradha","Jyeshtha","Mula","Purva Ashadha","Uttara Ashadha","Shravana","Dhanishtha","Shatabhisha","Purva Bhadrapada","Uttara Bhadrapada","Revati"];
var TN_EN=["Pratipada","Dwitiya","Tritiya","Chaturthi","Panchami","Shashthi","Saptami","Ashtami","Navami","Dashami","Ekadashi","Dwadashi","Trayodashi","Chaturdashi","Purnima"];
var MASA_EN=["Chaitra","Vaishakha","Jyeshtha","Ashadha","Shravana","Bhadrapada","Ashwin","Kartika","Margashirsha","Pausha","Magha","Phalguna"];
var RASHI_EN=["Mesha (Aries)","Vrishabha (Taurus)","Mithuna (Gemini)","Karka (Cancer)","Simha (Leo)","Kanya (Virgo)","Tula (Libra)","Vrishchika (Scorpio)","Dhanu (Sagittarius)","Makara (Capricorn)","Kumbha (Aquarius)","Meena (Pisces)"];
var YOGA_EN=["Vishkambha","Priti","Ayushman","Saubhagya","Shobhana","Atiganda","Sukarma","Dhriti","Shula","Ganda","Vriddhi","Dhruva","Vyaghata","Harshana","Vajra","Siddhi","Vyatipata","Variyan","Parigha","Shiva","Siddha","Sadhya","Shubha","Shukla","Brahma","Indra","Vaidhriti"];
var VAAR_EN=["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"];
function tnameEn(t){return t===30?'Amavasya':(t>15?'Krishna ':'Shukla ')+TN_EN[(t-1)%15]}
function enD(ms){return new Intl.DateTimeFormat('en-GB',{timeZone:'UTC',weekday:'long',day:'numeric',month:'long',year:'numeric'}).format(new Date(ms))}
var PBAR='<div class="pbar"><span class="pc"></span><button type="button" class="pa">सभी चुनें</button><button type="button" class="pn0">कोई नहीं</button><button type="button" class="pgo">📄 PDF · हिंदी</button><button type="button" class="pgo pen" lang="en">📄 PDF · English</button><div class="pmsg" hidden></div></div>';
function sel(){return [].slice.call(document.querySelectorAll('#mR .ck input')).filter(function(c){return c.checked}).map(function(c){return RES[+c.getAttribute('data-i')]})}
function pcount(){var n=sel().length,t=document.querySelectorAll('#mR .ck input').length;document.querySelectorAll('#mR .pc').forEach(function(e){e.textContent='चुने गए: '+n+' / '+t});document.querySelectorAll('#mR .pgo').forEach(function(b){b.disabled=!n})}
$('mR').addEventListener('change',function(e){if(e.target.closest('.ck'))pcount()});
$('mR').addEventListener('click',function(e){var t=e.target;
 if(t.classList.contains('pa')||t.classList.contains('pn0')){var v=t.classList.contains('pa');document.querySelectorAll('#mR .ck input').forEach(function(c){c.checked=v});pcount()}
 if(t.classList.contains('pgo'))makePdf(t)});
function ls(src){return new Promise(function(ok,no){if(document.querySelector('script[data-src="'+src+'"]'))return ok();var s=document.createElement('script');s.src=src;s.dataset.src=src;s.onload=ok;s.onerror=function(){no(new Error(src))};document.head.appendChild(s)})}
function esc(x){return String(x==null?'':x).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function fmtBirth(){var dv=$('mD').value;if(!dv)return null;var p=dv.split('-').map(Number),ms=Date.UTC(p[0],p[1]-1,p[2]);return {hi:hiD(ms),en:enD(ms)}}
function pdfPages(items){var r=pdfBuild(items,0);for(var lv=1;lv<=2&&r.pages.length>1;lv++){var c=pdfBuild(items,lv);if(c.pages.length<r.pages.length){r.host.remove();r=c}else c.host.remove()}return r}
// ---------- आगे के संस्कार (जन्म-तिथि से शास्त्रीय काल) ----------
var NXS=[['simant','सीमन्तोन्नयन (श्रीमंत)','Simantonnayan (Shrimant)'],['jatakarma','जातकर्म','Jatakarma'],['namkaran','नामकरण','Namkaran'],['nishkraman','निष्क्रमण','Nishkraman'],['annaprashan','अन्नप्राशन','Annaprashan'],['karnavedh','कर्णवेध','Karnavedh'],['mundan','चूडाकर्म (मुण्डन)','Chudakarma (Mundan)'],['vidyarambh','विद्यारम्भ (अक्षरारम्भ)','Vidyarambh'],['upanayan','उपनयन (यज्ञोपवीत / जनोई)','Upanayan (Janoi)']];
var HMN=['जनवरी','फ़रवरी','मार्च','अप्रैल','मई','जून','जुलाई','अगस्त','सितम्बर','अक्टूबर','नवम्बर','दिसम्बर'],EMN=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
function nxDM(ms,en){var d=new Date(ms);return d.getUTCDate()+' '+(en?EMN:HMN)[d.getUTCMonth()]+' '+d.getUTCFullYear()}
function nxMY(ms,en){var d=new Date(ms);return (en?EMN:HMN)[d.getUTCMonth()]+' '+d.getUTCFullYear()}
var ORDH=['','पहले','दूसरे','तीसरे','चौथे','पाँचवें','छठे','सातवें','आठवें','नौवें','दसवें','ग्यारहवें','बारहवें'];
function ordH(n){return ORDH[n]||n+'वें'}function ordE(n){return n+(n%10===1&&n!==11?'st':n%10===2&&n!==12?'nd':n%10===3&&n!==13?'rd':'th')}
function nxDur(a,b,base,en){var d0=Math.round((a-base)/DAY),d1=Math.round((b-base)/DAY),w=base===NXB?(en?'from birth':'जन्म के बाद'):(en?'from conception':'गर्भ के'),u,x0,x1;
 if(d1<60){u=en?'day':'दिन';x0=d0+1;x1=d1+1;if(!en)return w+' '+x0+'वें'+(x1>x0?' से '+x1+'वें':'')+' दिन'}else if(d1-d0>=300){u=en?'year':'वर्ष';x0=Math.round(d0/365.25)+1;x1=Math.max(x0,Math.round(d1/365.25))}else{u=en?'month':'मास';x0=Math.round(d0/30.44)+1;x1=Math.max(x0,Math.round(d1/30.44))}
 return en?ordE(x0)+(x1>x0?'–'+ordE(x1):'')+' '+u+' '+w:w+' '+ordH(x0)+(x1>x0?' से '+ordH(x1):'')+' '+u+' में'}
var NXB=0;
function nextList(C){if(!C||!C.b||(C.bk!=='birth'&&C.bk!=='garbh'))return null;var g=C.bk==='garbh',birth=g?C.b+266*DAY:C.b,now=today(),out=[];NXB=birth;
 var vv=$('mV')?$('mV').value:'b',up={b:[6.25,7.25],k:[9.25,10.25],v:[10.25,11.25]}[vv]||[6.25,7.25];
 NXS.forEach(function(x){var n=x[0];if(n===C.k)return;var rg=[],base=birth,r=R[n]||CFG_R(n);
  if(n==='simant'){if(!g)return;base=C.b;(r&&r.r||[]).forEach(function(q){rg.push([C.b+q[0]*DAY,C.b+q[1]*DAY])})}
  else if(n==='jatakarma'){if(!g)return;rg=[[birth,birth]]}
  else if(n==='upanayan')rg=[[birth+up[0]*365.25*DAY,birth+up[1]*365.25*DAY]];
  else (r&&r.r||[]).forEach(function(q){rg.push([birth+q[0]*DAY,birth+q[1]*DAY])});
  rg=rg.filter(function(q){return q[1]>=now}).slice(0,2);if(!rg.length)return;
  out.push({k:n,hi:x[1],en:x[2],rg:rg,base:base,txt:n==='jatakarma'?'जन्म के तुरन्त बाद, नाल-छेदन से पहले':(n==='upanayan'?(r&&r.txt||''):(r&&r.txt||''))})});
 return {g:g,birth:birth,list:out}}
function CFG_R(n){try{return R[n]}catch(e){return null}}
function nxRange(it,q,en){if(it.k==='jatakarma')return (en?'Expected birth ≈ ':'अनुमानित जन्म ≈ ')+nxMY(q[0],en);var dy=(q[1]-q[0])<20*DAY,a=dy?nxDM(q[0],en):nxMY(q[0],en),b=dy?nxDM(q[1],en):nxMY(q[1],en);if(it.k==='upanayan'){var vv=$('mV')?$('mV').value:'b',yy={b:8,k:11,v:12}[vv]||8;return (a===b?a:a+' – '+b)+(en?' ('+ordE(yy)+' year from conception)':' (गर्भ से '+ordH(yy)+' वर्ष में)')}return (a===b?a:a+' – '+b)+' ('+nxDur(q[0],q[1],it.base===NXB?NXB:it.base,en)+')'}
function nextRows(en){var N=nextList(CTX);if(!N||!N.list.length)return null;return N.list.map(function(it){return [en?it.en:it.hi,it.rg.map(function(q){return nxRange(it,q,en)}).join(en?' or ':' या ')]})}
function nextHtmlScreen(){var N=nextList(CTX);if(!N||!N.list.length)return '';
 return '<details class="nxs" open><summary>🔜 आगे के संस्कार — कब आएँगे'+(N.g?' <small>(अनुमानित जन्म-तिथि से)</small>':'')+'</summary><ul>'+N.list.map(function(it){return '<li><b>'+it.hi+'</b><span>'+it.rg.map(function(q){return nxRange(it,q,false)}).join(' या ')+'</span>'+(it.txt?'<small>'+esc(it.txt)+'</small>':'')+'</li>'}).join('')+'</ul><p class="nxn">ये शास्त्रीय काल हैं — ठीक दिन-समय उस संस्कार का मुहूर्त निकालकर तय करें।</p></details>'}
var PEN=false;
function pdfBuild(items,cmp){
 var C=CTX,k=C.k,N=NAMES[cur]||NAMES[CTX.k]||{hi:'',en:''},L=C.L,pages=[],now=new Date();
 var todayMs=Date.UTC(now.getFullYear(),now.getMonth(),now.getDate());
 var NP=window.NPDF;if(NP)NP.css();
 function head(first){if(NP)return PEN?NP.head(N.en+' Muhurat','Auspicious Muhurat Sheet · '+N.en+(first?'':' · (continued)'),true):NP.head(N.hi+' संस्कार मुहूर्त','शुभ मुहूर्त पत्रक · '+N.en+' Sanskar Muhurat'+(first?'':' · (क्रमशः)'));return '<div class="ph"><div class="pt"><div class="pk">शुभ मुहूर्त पत्रक · Auspicious Muhurat</div><h1>'+esc(N.hi)+' संस्कार मुहूर्त</h1><h2>'+esc(N.en)+' Sanskar Muhurat</h2>'+(first?'<div class="pprep">गणना तिथि · Prepared on: '+hiD(todayMs)+' · '+enD(todayMs)+'</div>':'<div class="pcont">(क्रमशः · continued)</div>')+'</div><img class="plogo" src="../../kundli/img/logo-round.webp" alt=""></div>'}
 function foot(i){if(NP)return NP.foot(PEN);return '<div class="pf"><img src="../../kundli/img/logo-wide.webp" alt=""><div><b>Niyati Hindu Religious Work Services</b> · हिंदू धार्मिक कार्य सेवाएँ<br>niyatiweddings.co.uk · 07459088180</div><span class="pno">'+i+'</span></div>'}
 var host=document.createElement('div');host.className='pdfhost'+(cmp?' pcmp':'')+(cmp>1?' pcmp2':'');document.body.appendChild(host);
 var page,body;
 function newPage(){page=document.createElement('div');page.className='ppg'+(NP?' npg':'');page.innerHTML=head(!pages.length)+'<div class="pb"></div>'+foot(pages.length+1);host.appendChild(page);body=page.querySelector('.pb');pages.push(page)}
 function add(html){if(PEN&&NP&&NP.enHtml)html=NP.enHtml(html);var el=document.createElement('div');el.innerHTML=html;el=el.firstChild;body.appendChild(el);if(body.scrollHeight>body.clientHeight+1&&body.children.length>1){body.removeChild(el);newPage();body.appendChild(el)}}
 newPage();
 // विवरण — संक्षिप्त, दो स्तम्भ
 var rows=[],bd=fmtBirth(),tv=$('mTm').value,BLEN={birth:'Birth',garbh:'Conception (approx.)',raj:'Onset of menses'},BLS={birth:'जन्म',garbh:'गर्भधारण',raj:'रजोदर्शन'};
 if(bd&&C.bk!=='none')rows.push([BLS[C.bk]+' · '+BLEN[C.bk],bd.hi+(C.bk==='birth'&&tv?' · '+tv:''),(C.bk==='birth'&&PL.bp?PL.bp.n:bd.en)]);
 rows.push(['संस्कार का स्थान · Venue',L.name,L.zone]);
 var MW=MOTHER.indexOf(k)>=0,WEN=k==='sutika'?'Mother':'Wife';
 if(MW&&C.P&&C.P.auto){var wd=$('mWD').value.split('-').map(Number),wms=Date.UTC(wd[0],wd[1]-1,wd[2]);rows.push([C.P.who+' का जन्म · '+WEN+'’s birth',hiD(wms)+' · '+$('mWT').value,PL.wp.n])}
 if(C.P)rows.push([(MW?C.P.who+' का ':'')+'नक्षत्र / राशि · '+(MW?WEN+'’s ':'')+'Nakshatra / Rashi',(C.P.nk!=null?NAK[C.P.nk]:'—')+' / '+(C.P.rashi!=null?RASHI[C.P.rashi]:'—'),(C.P.nk!=null?NAK_EN[C.P.nk]:'—')+' / '+(C.P.rashi!=null?RASHI_EN[C.P.rashi].split(' (')[0]:'—')]);
 if(k==='namkaran'){var jd=birthJd();if(jd!=null){var mb=moonAt(jd);rows.push(['नामाक्षर · Name syllable',PADA[mb.nk][mb.pada],NAK_EN[mb.nk]+' pada '+(mb.pada+1)]);var nd=naamData();if(nd){var E_=PEN?rom:function(x){return x};if(PEN)rows[rows.length-1][1]=rom(nd.ak)+' ('+nd.ak+')';rows.push(['नक्षत्र-देवता · Nakshatra deity',E_(nd.dev),'']);if(nd.dn)rows.push(['देवता-नाम · Deity name',PEN?nd.dn.split(' / ').map(rom).join(' / '):nd.dn,'']);if(nd.mn)rows.push(['मास-नाम · Month name',E_(nd.mn[1]),E_(nd.mn[0])+(nd.mnp?' / '+E_(nd.mnp[0])+' → '+E_(nd.mnp[1]):'')]);rows.push(['नक्षत्र-नाम · Nakshatra name',nd.nn?E_(nd.nn[1]):'—',nd.nn?(PEN?NAK_EN[nd.b.nk]:nd.nak):(PEN?'not given to a girl':'बालिका हेतु नहीं')]);var jc=janmaPK();if(jc){rows.push(['जन्म मास · पक्ष · तिथि · Lunar date',PEN?rom(jc.mA)+', '+rom(jc.pk)+' '+rom(jc.tithi):jc.mA+' (अमान्त), '+jc.pk+' पक्ष, '+jc.tithi,'']);rows.push(['वार · योग · करण · Day · Yoga · Karana',PEN?rom(jc.vaarN)+' · '+rom(jc.yoga)+' · '+rom(jc.kar1):jc.vaarN+' · '+jc.yoga+' · '+jc.kar1,'']);rows.push(['संवत् · Samvat',(PEN?'Vikram ':'विक्रम ')+jc.vikG+' · '+(PEN?'Shaka ':'शक ')+jc.saka,''])}rows.push(['व्यावहारिक नाम · Common name',PEN?'starting with “'+rom(nd.ak)+'” ('+nd.ak+')':'“'+nd.ak+'” से',''])}}}
 if(k==='upanayan'||k==='keshant'){var vv=$('mV');rows.push(['वर्ण · Varna',vv.options[vv.selectedIndex].text,{b:'Brahmin',k:'Kshatriya',v:'Vaishya'}[vv.value]])}
 if(NP){var H=NP.h,HM=['जनवरी','फ़रवरी','मार्च','अप्रैल','मई','जून','जुलाई','अगस्त','सितम्बर','अक्टूबर','नवम्बर','दिसम्बर'],HW=['रविवार','सोमवार','मंगलवार','बुधवार','गुरुवार','शुक्रवार','शनिवार'];
  var mr=[PEN?['Sanskar',N.en]:['संस्कार',N.hi+' · '+N.en]];rows.forEach(function(r){if(r)mr.push([PEN?(r[0].split(' · ')[1]||r[0]):r[0].split(' · ')[0],r[1]+(r[2]?' ('+r[2]+')':'')])});mr.push(['गणना तिथि',hiD(todayMs)]);
  add(H.meta(mr));if(C.txt)add(H.note('<b>शास्त्रीय काल:</b> '+esc(C.txt)));if(k==='namkaran'){var jl=janmaPK(),ndl=naamData();if(jl&&ndl)add(H.note('<b>'+(PEN?'Writing on the plate (Sanskrit)':'थाली में लेखन')+':</b> '+jl.lek+' — '+[ndl.dn?ndl.dn.split(' / ')[0]:'',ndl.mn?ndl.mn[1]:'',ndl.nn?ndl.nn[1]:''].filter(Boolean).join(', ')+(PEN?' · common name from “'+ndl.ak+'”':' · व्यावहारिक नाम “'+ndl.ak+'” से')))}
  var nu=items.filter(function(x){return x.uttam}).length;add(H.sum([[items.length,'चयनित शुभ मुहूर्त']].concat(nu?[[nu,'उत्तम मुहूर्त']]:[])));
  add(H.h2('⭐ शुभ मुहूर्त','#b8862b'));
  items.forEach(function(it){var dt=new Date(it.ms),col=it.uttam?'#1f7a45':'#b26a00',ln,bs,ex='',ex0='';
   if(it.w){var a=M.stateAt(it.w.start+0.5/1440,L.lat,L.lon),t1=tm(it.w.start,L.zone),t2=tm(it.w.end,L.zone),nx=it.w.end-it.w.start>0&&t2<t1;
    ln=tname(a.t)+' · '+NAK[a.nk]+' नक्षत्र';ex0='<p>📅 <b>'+msa(it.w.start,a.t)+'</b></p>';bs='⭐ <b>शुभ मुहूर्त</b>';
    ex='<p>योग: <b>'+YOGA[a.yoga]+'</b></p>';
   }else{var dj=it.d&&(it.night?it.d.set:it.d.rise);if(dj){var q=M.stateAt(dj+0.01,L.lat,L.lon);ln=(it.night?'रात्रि · ':'')+tname(q.t)+' · '+NAK[q.nk]+' नक्षत्र';ex0='<p>📅 <b>'+msa(dj,q.t)+'</b></p>'}else ln=(it.night?'रात्रि · ':'')+'शुभ दिन';bs='⭐ '+esc(it.hi);ex='<p><small>'+esc(it.en)+'</small></p>'}
   add('<div class="pi" style="--lc:'+col+'"><div class="dt"><div class="dn"><b>'+dt.getUTCDate()+'</b><span>'+HM[dt.getUTCMonth()]+' '+dt.getUTCFullYear()+'</span><span>'+HW[dt.getUTCDay()]+'</span></div><div>'+
    '<div class="nph"><b>'+ln+'</b><span class="npb">'+(it.uttam?'उत्तम':'शुभ')+'</span></div>'+ex0+'<p class="best">'+bs+'</p>'+ex+'</div></div></div>')});
  var NR=nextRows(PEN);if(NR){var NL=nextList(CTX);add(H.h2(PEN?'🔜 Upcoming Sanskars — when they fall':'🔜 आगे के संस्कार — कब आएँगे','#1f5fa8'));var MT='<table class="meta nxt">'+NR.map(function(r){return '<tr><td>'+esc(r[0])+'</td><td colspan="3">'+esc(r[1])+'</td></tr>'}).join('')+'</table>';add(MT);add(H.note(PEN?'These are the scriptural periods'+(NL.g?' (from the expected date of birth)':'')+'. Fix the exact day and time by taking the muhurat of that sanskar.':'ये शास्त्रीय काल हैं'+(NL.g?' (अनुमानित जन्म-तिथि से)':'')+' — ठीक दिन और समय उस संस्कार का मुहूर्त निकालकर तय करें।'))}
  add(H.note('<b>आधार:</b> मुहूर्त चिन्तामणि · गृह्यसूत्र। गणना निरयण (लाहिड़ी अयनांश), संस्कार-स्थल के सूर्योदय से। अन्तिम निर्णय आचार्य कुल-परम्परा देखकर करें।'));
  add(NP.sig(PEN));return {host:host,pages:pages}}
 if(rows.length%2)rows.push(null);
 add('<div class="pdet"><h3>विवरण · Details</h3><div class="pdg">'+rows.map(function(r){return r?'<div class="dc"><span>'+esc(r[0])+'</span><b>'+esc(r[1])+'</b><small>'+esc(r[2])+'</small></div>':'<div class="dc"></div>'}).join('')+'</div>'+(C.txt?'<div class="pkal"><b>शास्त्रीय काल:</b> '+esc(C.txt)+'</div>':'')+'</div>');
 add('<h3 class="psec">शुभ मुहूर्त · Auspicious Muhurat'+(items.length>1?'s':'')+' <small>('+items.length+')</small></h3>');
 items.forEach(function(it,i){var h,line;
  if(it.w){var a=M.stateAt(it.w.start+0.5/1440,L.lat,L.lon),t1=tm(it.w.start,L.zone),t2=tm(it.w.end,L.zone),nx=it.w.end-it.w.start>0&&tm(it.w.end,L.zone)<t1;
   var pan='<div class="ppan"><span>तिथि · Tithi: <b>'+tname(a.t)+'</b> · '+tnameEn(a.t)+'</span><span>नक्षत्र · Nakshatra: <b>'+NAK[a.nk]+'</b> · '+NAK_EN[a.nk]+'</span><span>योग · Yoga: <b>'+YOGA[a.yoga]+'</b> · '+YOGA_EN[a.yoga]+'</span></div>';
   var ex=it.dn?(it.dn<=60?' · Day '+it.dn:''):'';if(it.nt)ex=' · Night '+it.nt;
   h='';
   line='<p class="pline">'+hiD(it.ms)+' को <b>'+esc(N.hi)+'</b> संस्कार का शुभ मुहूर्त है।<br><i>On '+enD(it.ms)+', is the auspicious muhurat for '+esc(N.en)+'.</i></p>'+pan;
   add('<div class="pcard"><div class="pnum">'+(i+1)+'</div><div class="pc1"><div class="prow"><div><div class="pdate">'+hiD(it.ms)+'</div><div class="pdate2">'+enD(it.ms)+ex+(it.uttam?'<span class="put">उत्तम · Excellent</span>':'')+'</div></div>'+h+'</div>'+line+'</div></div>');
  }else{
   add('<div class="pcard"><div class="pnum">'+(i+1)+'</div><div class="pc1"><div class="pdate">'+hiD(it.ms)+(it.night?' की रात्रि':'')+'</div><div class="pdate2">'+enD(it.ms)+(it.night?' (night)':'')+'</div><div class="ptime sm">'+esc(it.hi)+'<small>'+esc(it.en)+'</small></div><p class="pline">इस दिन <b>'+esc(N.hi)+'</b> का शुभ दिन है। · <i>This is the auspicious day for '+esc(N.en)+'.</i></p></div></div>');
  }});
 var NR2=nextRows(false);if(NR2)add('<h3 class="psec">🔜 आगे के संस्कार · Upcoming Sanskars</h3>'+'<div class="pdet"><div class="pdg">'+NR2.map(function(r){return '<div class="dc"><span>'+esc(r[0])+'</span><b>'+esc(r[1])+'</b></div>'}).join('')+'</div></div>');
 add('<div class="pend"><div class="pach"><img src="../../kundli/img/acharya.webp" alt=""><div><div class="pan1">आचार्य श्री हिनलभाई भोगायता</div><div class="pan2">Acharya Shri Hinalbhai Bhogayata</div><div class="pdeg">M.A., B.Ed.</div><div class="porg">Niyati Hindu Religious Work Services · हिंदू धार्मिक कार्य सेवाएँ</div></div></div></div>');
 return {host:host,pages:pages};
}
async function makePdf(btn){PEN=btn.classList.contains('pen');var items=sel();if(!items.length||!CTX)return;var msgs=document.querySelectorAll('#mR .pmsg'),box=btn.parentNode.querySelector('.pmsg');
 function show(h){box.hidden=false;box.innerHTML=h}
 document.querySelectorAll('#mR .pgo').forEach(function(b){b.disabled=true});var R0=null;
 try{show('PDF बन रही है…');await ls('../../kundli/js/vendor/html2canvas.min.js');await ls('../../kundli/js/vendor/jspdf.umd.min.js');if(document.fonts&&document.fonts.ready)await document.fonts.ready;
  R0=pdfPages(items);if(document.fonts&&document.fonts.ready)await document.fonts.ready;await Promise.all([].slice.call(R0.host.querySelectorAll('img')).map(function(im){return im.decode?im.decode().catch(function(){}):0}));
  var pdf=new window.jspdf.jsPDF({unit:'mm',format:'a4',orientation:'portrait',compress:true}),n=R0.pages.length,N=NAMES[cur]||NAMES[CTX.k]||{en:'Sanskar'};
  pdf.setProperties({title:N.en+' Muhurat',author:'Niyati Hindu Religious Work Services',creator:'Niyati'});
  R0.pages.forEach(function(pg,i){pg.querySelector('.pno').textContent=(i+1)+' / '+n});
  for(var i=0;i<n;i++){show('PDF बन रही है… पृष्ठ '+(i+1)+' / '+n);var cv=await window.html2canvas(R0.pages[i],{scale:Math.min(screen.width,screen.height)<700?1.9:2.2,backgroundColor:'#ffffff',useCORS:true,logging:false,width:794,height:1123,windowWidth:794});
   if(i)pdf.addPage('a4','portrait');pdf.addImage(cv.toDataURL('image/jpeg',0.86),'JPEG',0,0,210,297,undefined,'FAST');cv.width=cv.height=0;await new Promise(function(r){setTimeout(r,0)})}
  var blob=pdf.output('blob'),fname='Muhurat-'+N.en.split(' ')[0]+'-'+new Date(items[0].ms).toISOString().slice(0,10)+'.pdf',url=URL.createObjectURL(blob);
  var a=document.createElement('a');a.href=url;a.download=fname;a.style.display='none';document.body.appendChild(a);a.click();a.remove();
  show('✓ PDF तैयार — <b>'+fname+'</b> ('+items.length+' मुहूर्त, '+n+' पृष्ठ) · <a href="'+url+'" target="_blank" rel="noopener">PDF खोलें · Open</a>'+(/iPhone|iPad/.test(navigator.userAgent)?'<br><small>iPhone पर “फ़ाइलें (Files)” → डाउनलोड्स में भी मिलेगी।</small>':''));if(window.NPDF&&NPDF.wa)NPDF.wa(blob,fname,box,PEN);
 }catch(e){console.error(e);show('⚠️ PDF नहीं बन सकी — पृष्ठ ताज़ा करके फिर प्रयास करें।')}
 finally{if(R0)R0.host.remove();pcount()}}
// ---------- जातक-बल (चन्द्र-बल, तारा-बल) व प्रमाण ----------
function wifeJd(){var dv=$('mWD').value,tv=$('mWT').value;if(!dv||!tv||!PL.wp)return null;var p=dv.split('-').map(Number),q=tv.split(':').map(Number),u=Date.UTC(p[0],p[1]-1,p[2],q[0],q[1]);return (u-A.tzOffsetMinutes(u,PL.wp.tz)*60000)/DAY+2440587.5}
var WAUTO=null;
function wcalc(){var e=$('iW'),jd=wifeJd();WAUTO=null;
 if(jd==null){var miss=[];if(!$('mWD').value)miss.push('तारीख');if(!$('mWT').value)miss.push('समय');if(!PL.wp)miss.push('स्थान (सूची से चुनें)');e.className='wres bad';e.textContent=miss.length<3?'शेष: '+miss.join(', '):'';return}
 var m=moonAt(jd);WAUTO={nk:m.nk,rashi:m.rashi,pada:m.pada};$('mNk').value=m.nk;$('mRa').value=m.rashi;
 e.className='wres';e.textContent='✅ '+(CFG[cur]==='sutika'?'माता':'पत्नी')+': '+NAK[m.nk]+' नक्षत्र ('+(m.pada+1)+' चरण) · '+RASHI[m.rashi]+' राशि — स्वतः गणना'}
function person(k){if(BALA.indexOf(k)<0)return null;
 if(MOTHER.indexOf(k)>=0){var n=$('mNk').value,r=$('mRa').value;if(n===''&&r==='')return null;var nn=n===''?null:+n,rr=r===''?null:+r;if(rr==null&&nn!=null&&Math.floor(nn*4/9)===Math.floor((nn*4+3)/9))rr=Math.floor(nn*4/9);return {nk:nn,rashi:rr,who:k==='sutika'?'माता':'पत्नी',auto:!!(WAUTO&&WAUTO.nk===nn&&WAUTO.rashi===rr)}}
 var jd=birthJd();if(jd==null)return null;var b=moonAt(jd);return {nk:b.nk,rashi:b.rashi,who:'जातक'}}
function pb(st,P){var ch=((st.moonSign-(P.rashi||0)+12)%12)+1,sh=st.t<=15;var cok=P.rashi==null||[1,3,6,7,10,11].indexOf(ch)>=0||(sh&&[2,5,9].indexOf(ch)>=0);var ta=P.nk==null?0:((st.nk-P.nk+27)%27)%9+1;var tok=!ta||[3,5,7].indexOf(ta)<0;return {ok:cok&&tok,ch:ch,ta:ta}}
function balaSplit(ws,P,L){var out=[],stp=10/1440;
 function at(j){return M.stateAt(j,L.lat,L.lon)}
 function bis(a,b,okA){for(var i=0;i<6;i++){var m=(a+b)/2;if(pb(at(m),P).ok===okA)a=m;else b=m}return okA?a:b}
 ws.forEach(function(w){var run=null,pj=null;for(var j=w.start;j<w.end;j+=stp){var st=at(j),ok=pb(st,P).ok;
   if(ok&&!run)run={start:pj==null?w.start:bis(pj,j,false),t:st.t,nk:st.nk};
   if(!ok&&run){run.end=bis(pj,j,true);out.push(run);run=null}pj=j}
  if(run){run.end=w.end;out.push(run)}});
 return out.filter(function(w){return (w.end-w.start)*1440>=47})}
function proof(T,d,w,L,P){var a=M.stateAt(w.start+0.5/1440,L.lat,L.lon),z=M.stateAt(w.end-0.5/1440,L.lat,L.lon),li=[];
 function tr(x,y,f){return f(x)+(y!==x?' → '+f(y):'')}
 li.push('<b>तिथि:</b> '+tr(a.t,z.t,tname)+' ✓ ग्रन्थोक्त ग्राह्य तिथि');
 li.push('<b>वार:</b> '+VAAR[d.wd]+' ✓ '+(T.vg.indexOf(d.wd)>=0?'उत्तम':'मध्यम')+' वार');
 li.push('<b>नक्षत्र:</b> '+tr(a.nk,z.nk,function(i){return NAK[i]})+' ✓ ग्रन्थोक्त नक्षत्र');
 li.push('<b>योग:</b> '+tr(a.yoga,z.yoga,function(i){return YOGA[i]})+' ✓ अशुभ योग नहीं');
 li.push('<b>करण:</b> भद्रा (विष्टि) नहीं ✓ · <b>गण्डान्त:</b> नहीं ✓');
 li.push('<b>लग्न:</b> '+tr(a.lagna,z.lagna,function(i){return RASHI[i]})+(T.lg?(T.lg.indexOf(a.lagna)>=0?' ✓ शुभ लग्न':' (मध्यम लग्न)'):''));
 li.push('<b>राहुकाल:</b> छोड़ा गया ✓');
 var f=d.flags,c=[];if(T.mu)c.push(MASA[f.month]+' मास ✓');else c.push(MASA[f.month]+' मास');if(T.sun&&T.sun.length===6)c.push('उत्तरायण ✓');if(T.ast)c.push('गुरु-शुक्र उदित ✓');if(T.kh)c.push('खरमास नहीं ✓');if(T.adh)c.push('अधिक मास नहीं ✓');if(T.ch)c.push('चातुर्मास नहीं ✓');if(T.ho)c.push('होलाष्टक नहीं ✓');if(T.ky)c.push('क्षय तिथि नहीं ✓');
 li.push('<b>काल-शुद्धि:</b> '+c.join(' · '));
 if(P){var q=pb(a,P);if(P.rashi!=null)li.push('<b>चन्द्र-बल:</b> '+P.who+' की राशि '+RASHI[P.rashi]+' से चन्द्रमा '+q.ch+'वें भाव में ✓');if(P.nk!=null)li.push('<b>तारा-बल:</b> '+P.who+' के नक्षत्र '+NAK[P.nk]+' से '+q.ta+'वीं — '+TARA[q.ta-1]+' तारा ✓')}
 return '<details class="pr"><summary>प्रमाण — हर नियम की जाँच</summary><ul>'+li.map(function(x){return '<li>'+x+'</li>'}).join('')+'</ul></details>'}
function isoD(ms){return new Date(ms).toISOString().slice(0,10)}
function own(){if(!$('mOwn').checked||!$('mF').value||!$('mT').value)return null;var f=dOf($('mF').value.split('-').map(Number)),t=dOf($('mT').value.split('-').map(Number));if(t<f)return null;return [f,Math.min(t,f+400*DAY)]}
(function(){var t0;try{t0=today()}catch(e){var n=new Date();t0=Date.UTC(n.getFullYear(),n.getMonth(),n.getDate())}$('mF').value=isoD(t0);$('mT').value=isoD(t0+60*DAY);
 $('mOwn').onchange=function(){$('mOwnB').hidden=!this.checked};
 [].forEach.call(document.querySelectorAll('.qk button'),function(b){b.onclick=function(){var f=$('mF').value?dOf($('mF').value.split('-').map(Number)):today();if(!$('mF').value)$('mF').value=isoD(f);var d=new Date(f);d.setUTCMonth(d.getUTCMonth()+(+b.dataset.mo));$('mT').value=isoD(d.getTime())}})})();
$('mGo').onclick=function(){RES=[];
 var k=CFG[cur],bk=bkind(),dv=$('mD').value,out=$('mR');
 if(bk!=='none'&&!dv){out.innerHTML='<p class="none">कृपया '+BL[bk]+' भरें।</p>';return}
 if(cB&&!PL.bp&&$('mBP').value.trim())cB.ensure();if(cE&&!PL.ep&&$('mEP').value.trim())cE.ensure();
 if(!loc()){out.innerHTML='<p class="none">कृपया '+(bk==='birth'?'जन्म स्थान (और यदि अलग हो तो संस्कार का स्थान)':'संस्कार का स्थान')+' लिखकर सूची से चुनें — विश्व का कोई भी शहर या गाँव।</p>';return}
 save();var b=dv?dOf(dv.split('-').map(Number)):0,now=today(),L=loc(),rows=[],head='',P=person(k);
 var LH='<div class="loc">📍 '+L.name+' · '+Math.abs(L.lat).toFixed(2)+'°'+(L.lat>=0?'N':'S')+', '+Math.abs(L.lon).toFixed(2)+'°'+(L.lon>=0?'E':'W')+' · समय-क्षेत्र '+L.zone+(bk==='birth'&&PL.bp?' · जन्म स्थान: '+PL.bp.n:'')+'</div>';
 if(BALA.indexOf(k)>=0)LH+=P?'<div class="loc">👤 '+P.who+': '+(P.nk!=null?NAK[P.nk]+' नक्षत्र':'')+(P.rashi!=null?' · '+RASHI[P.rashi]+' राशि':'')+(P.auto?' <small>(जन्म-विवरण से स्वतः)</small>':'')+' — <b>चन्द्र-बल व तारा-बल सहित</b> मुहूर्त</div>':'<div class="loc">ℹ️ '+(MOTHER.indexOf(k)>=0?(k==='sutika'?'माता':'पत्नी')+' की जन्म तारीख, समय व स्थान (या नक्षत्र/राशि)':'जन्म समय व जन्म स्थान')+' भरें तो चन्द्र-बल व तारा-बल भी जाँचा जाएगा।</div>';
 out.innerHTML='<p class="none">गणना हो रही है…</p>';
 var fin=function(){CTX={k:k,L:L,P:P,b:b,bk:bk,dv:dv,txt:(R[k]||{}).txt||''};out.innerHTML=LH+head+(rows.length?PBAR+rows.join('')+PBAR:'<p class="none">इस अवधि में नियमों के अनुसार कोई शुभ समय नहीं मिला।</p>');pcount();out.insertAdjacentHTML('beforeend',nextHtmlScreen())};
 if(k==='dugdhapan'){
  var d31=b+30*DAY,d31i=di(d31,L),dok=d31i&&R.dolarohan.T.vg.indexOf(d31i.wd)>=0;head='<div class="kal"><b>दुग्धपान (ग्रन्थ):</b> जन्म से 31वाँ दिन — <b>'+hiD(d31)+'</b>'+(d31<now?' (बीत चुका)':'')+(d31i?'<br><small>'+tname(d31i.samples[0].t)+' · '+NAK[d31i.samples[0].nk]+' · '+(dok?'वार ग्राह्य':'वार ग्राह्य नहीं (सोम, बुध, गुरु, शुक्र श्रेष्ठ)')+'</small>':'')+'</div>';
  var jd=birthJd();if(jd==null){out.innerHTML=LH+head+'<p class="none">जन्म-नक्षत्र वाले दिन देखने के लिए जन्म समय भी भरें।</p>';return}
  var nk=moonAt(jd).nk;head+='<div class="kal">अथवा जन्म-नक्षत्र <b>'+NAK[nk]+'</b> वाला दिन — यह नक्षत्र जिन दिनों सूर्योदय पर है (जन्म से 60 दिन तक):</div>';
  if(now>b+60*DAY){out.innerHTML=LH+head+'<p class="none">जन्म से 60 दिन बीत चुके हैं — दुग्धपान का काल निकल गया।</p>';return}
  scan([[Math.max(b+DAY,now),b+60*DAY]],function(d,ms){if(d.samples[0].nk!==nk)return false;var vk=R.dolarohan.T.vg.indexOf(d.wd)>=0;RES.push({ms:ms,d:d,day:1,hi:'जन्म-नक्षत्र '+NAK[nk],en:'Janma nakshatra '+NAK_EN[nk],dn:Math.round((ms-b)/DAY)+1});rows.push('<div class="d">'+'<label class="ck"><input type="checkbox" checked data-i="'+(RES.length-1)+'"><span>PDF</span></label>'+'<b>'+hiD(ms)+'</b><span class="w">'+NAK[nk]+'</span><small>'+tname(d.samples[0].t)+' · '+msa(d.rise,d.samples[0].t)+' · जन्म से '+ord(Math.round((ms-b)/DAY)+1)+' दिन'+(vk?'<span class="ut">शुभ वार</span>':'')+'</small></div>');return true},6,fin);return}
 if(k==='shashthi'){var rowsS=[4,5].map(function(n){var ms=b+n*DAY,dd=di(ms,L);RES.push({ms:ms,d:dd,day:1,night:1,hi:'जन्म से '+ord(n+1)+' रात्रि'+(dd?' · सूर्यास्त के बाद':''),en:'Night '+(n+1)+' after birth'+(dd?' · after sunset':'')});return '<div class="d">'+'<label class="ck"><input type="checkbox" checked data-i="'+(RES.length-1)+'"><span>PDF</span></label>'+'<b>'+hiD(ms)+' की रात्रि</b><span class="w">जन्म से '+ord(n+1)+' रात्रि'+(dd?' · सूर्यास्त के बाद':'')+'</span>'+(dd?(function(){var q=M.stateAt(dd.set+0.01,L.lat,L.lon);return '<small>'+tname(q.t)+' · '+NAK[q.nk]+' नक्षत्र · '+msa(dd.set,q.t)+'</small>'})():'')+(ms+DAY<now?'<small>बीत चुकी</small>':'')+'</div>'});
  head='<div class="kal"><b>षष्ठी पूजन (ग्रन्थ):</b> जन्म से पाँचवीं या छठी रात्रि — मुहूर्त-विचार नहीं; सूर्यास्त के बाद पूजन।</div>';rows=rowsS;fin();return}
 if(k==='vardhapan'){
  var bt=birthT();if(bt==null){out.innerHTML='<p class="none">गणना नहीं हो सकी।</p>';return}
  var age=(now-b)/DAY;
  head='<div class="kal">जन्म-तिथि: <b>'+tname(bt)+'</b>'+($('mTm').value?'':' <small>(जन्म समय न होने से जन्म-दिन के सूर्योदय की तिथि ली गई)</small>')+'<br>'+(age<365?'प्रथम वर्ष: हर मास जन्म-तिथि के दिन वर्धापन — आगे के दिन:':'प्रतिवर्ष वर्षगाँठ पर वर्धापन — आगे के जन्म-तिथि वाले दिन (जन्म-मास वाला दिन वर्षगाँठ है):')+'</div>';
  var bm=null;try{var bd=di(b,L);bm=bd?M.lunarMonth(bd.rise).idx:null}catch(e){}
  var last=-1e15;scan([[Math.max(now,b+DAY),now+400*DAY]],function(d,ms){var hit=d.samples[0].t===bt||(d.flags.kshaya||[]).indexOf(bt)>=0;if(!hit||ms-last<=DAY*1.5){if(hit)last=ms;return false}last=ms;var lm=M.lunarMonth(d.rise).idx,yr=(age>=330&&lm===bm);
   RES.push({ms:ms,d:d,day:1,hi:tname(bt)+' · '+MASA[lm]+' मास'+(yr?' · वर्षगाँठ':'')+'',en:tnameEn(bt)+' · '+MASA_EN[lm]+' month'+(yr?' · Birthday (anniversary)':'')+''});
   rows.push('<div class="d">'+'<label class="ck"><input type="checkbox" checked data-i="'+(RES.length-1)+'"><span>PDF</span></label>'+'<b>'+hiD(ms)+'</b><span class="w">'+tname(bt)+' · '+msa(d.rise,bt)+(yr?' · 🎉 वर्षगाँठ':'')+'</span></div>');return true},age<365?12:13,fin);return}
 var Q=R[k],r=Q.r;
 if(k==='upanayan'){var n={b:8,k:11,v:12}[$('mV').value];r=[[(n-1)*365-270,n*365-270]];Q.txt='गर्भ से '+n+'वाँ वर्ष; माघ से ज्येष्ठ'}
 if(k==='keshant'){var n2={b:16,k:22,v:24}[$('mV').value];r=[[(n2-1)*365,n2*365]];Q.txt=n2+'वाँ वर्ष; उत्तरायण, शुक्ल पक्ष (चौल के नियम)'}
 if(k==='dolarohan'){r=$('mG').value==='f'?[[9,9],[12,12],[15,15],[21,21]]:R.dolarohan.r}
 if(k==='annaprashan'){r=$('mG').value==='f'?[[120,151],[180,211]]:R.annaprashan.r}
 if(k==='vivah'){r=null}
 var rs,LIM=400*DAY;
 if(r){rs=r.map(function(x){var f=Math.max(b+x[0]*DAY,now);return [f,Math.min(b+x[1]*DAY,f+LIM)]}).filter(function(x){return x[1]>=x[0]});
  head='<div class="kal"><b>शास्त्रीय काल:</b> '+Q.txt+'<br>'+(k==='garbhadhan'?'📅 '+hiD(b+3*DAY)+' — '+hiD(b+15*DAY):r.map(function(x){return '📅 '+hiD(b+x[0]*DAY)+(x[1]>x[0]?' — '+hiD(b+x[1]*DAY):'')}).join('<br>'))+'</div>';
  if(k==='namkaran')head=akshar()+head;
  if(!rs.length){if(k==='garbhadhan'){out.innerHTML=LH+head+'<p class="none">यह ऋतुकाल बीत चुका है — अगले रजोदर्शन की तारीख भरें।</p>';return}
   head+='<p class="none">शास्त्रीय काल बीत चुका है। कुल-परम्परा अनुसार आगे के शुभ दिन (आज से 6 मास):</p>';rs=[[now,now+180*DAY]]}}
 else{rs=[[now,now+365*DAY]];head='<div class="kal"><b>विवाह मुहूर्त</b> — आज से आगे 12 मास (वर-कन्या की कुण्डली से गुण-मेलन व चन्द्र/गुरु-बल अलग से देखें):</div>'}
 var fn=function(d,ms){var res=M.evalDay(Q.T,d);if(!res)return false;var ws=res.wins;
  if(k==='garbhadhan'){ws=ws.map(function(w){return Object.assign({},w,{start:Math.max(w.start,d.set)})}).filter(function(w){return (w.end-w.start)*1440>=47});if(!ws.length)return false}
  if(P){ws=balaSplit(ws,P,L);if(!ws.length)return false}
  var extra='';
  if(bk==='birth'){var dn=Math.round((ms-b)/DAY)+1;extra=dn<=60?' · जन्म से '+ord(dn)+' दिन':' · आयु '+Math.floor((dn-1)/365.25)+' वर्ष '+Math.floor(((dn-1)%365.25)/30.44)+' मास';if((k==='namkaran'&&[11,12,13,16,18,22].indexOf(dn)>=0)||(k==='dolarohan'&&[10,12,13,16,22].indexOf(dn)>=0))extra+='<span class="ut">ग्रन्थोक्त दिन</span>'}
  if(k==='garbhadhan'){var nt=Math.round((ms-b)/DAY)+1;extra=' · '+ord(nt)+' रात्रि ('+(nt%2?'विषम':'सम')+')'}
  rows.push('<div class="d"><b>'+hiD(ms)+'</b><small>'+extra+(res.grade==='uttam'?'<span class="ut">उत्तम</span>':'')+'</small>'+ws.slice(0,1).map(function(w){var h='<div class="wn">'+'<label class="ck"><input type="checkbox" checked data-i="'+RES.length+'"><span>PDF</span></label>'+'<span class="w">⭐ शुभ मुहूर्त</span></div><small>'+tname(w.t)+' · '+NAK[w.nk]+' नक्षत्र · '+msa(w.start,w.t)+'</small>'+proof(Q.T,d,w,L,P);RES.push({ms:ms,d:d,w:w,uttam:res.grade==='uttam',dn:bk==='birth'?Math.round((ms-b)/DAY)+1:null,nt:k==='garbhadhan'?Math.round((ms-b)/DAY)+1:null});return h}).join('')+'</div>');return true};
 var OW=k!=='garbhadhan'&&own();if(OW){rs=[OW];head+='<div class="kal">📅 <b>आपकी चुनी अवधि:</b> '+hiD(OW[0])+' — '+hiD(OW[1])+'</div>'}
 var mx=OW?40:k==='vivah'?20:15,last=rs[rs.length-1][1];
 scan(rs,fn,mx,function(){if(rows.length||OW||k==='garbhadhan'||k==='vivah'){if(!rows.length&&k==='garbhadhan')head+='<p class="none">इस ऋतुकाल में नियमों के अनुसार शुभ रात्रि नहीं मिली — अगले ऋतुकाल (अगले मास) की तारीख भरकर देखें।</p>';return fin()}
  head+='<p class="none">इस शास्त्रीय काल में नियमों के अनुसार कोई शुभ दिन नहीं मिला। आगे के शुभ दिन (कुल-परम्परा व आचार्य की सम्मति से):</p>';var f=Math.max(last+DAY,now);scan([[f,f+(Q.fb||365)*DAY]],fn,mx,fin)})};
route();
})();
</script>
'''
cfg = json.dumps(CFGJS, ensure_ascii=False)
EN = {'garbhadhan':'Garbhadhana','pumsavan':'Pumsavana','simant':'Simantonnayana (Shrimant)','sutika':'Sutika Snana','namkaran':'Namakarana (Naming Ceremony)','dolarohan':'Dolarohana (Cradle Ceremony)','dugdhapan':'Dugdhapana','shashthi':'Shashthi Pujan (Chhathi)','nishkraman':'Nishkramana (First Outing)','annaprashan':'Annaprashana (First Feeding)','mundan':'Chudakarma (Mundan)','karnavedh':'Karnavedha (Ear Piercing)','vidyarambh':'Vidyarambha (Akshararambha)','upanayan':'Upanayana (Yajnopavita)','keshant':'Keshanta (Godana)','vivah':'Vivaha (Marriage)','vardhapan':'Vardhapana (Birthday)','markandeya':'Varshavriddhi · Markandeya Pujan (Birthday)'}
NAMES = {x['id']: {'hi': x['name'], 'en': EN.get(x['id'], x['id'])} for x in C.SANS if x['mu']}
import re as _re
LKCSS_PY = ' '.join(_re.findall(r'(?m)^(\.lkrs\{.*|\.lkh\{.*|\.jpk,\.lek\{.*|\.npt\{.*)$', CSS))
APP = APP.replace('__MANO__', json.dumps(C.MANOJUTI, ensure_ascii=False)).replace('__LKCSS__', json.dumps(LKCSS_PY, ensure_ascii=False)).replace('__MASANAMAF__', json.dumps(C.MASA_NAMA_F, ensure_ascii=False)).replace('__MASANAMA__', json.dumps(C.MASA_NAMA, ensure_ascii=False)).replace('__NAKNAMA__', json.dumps(C.NAK_NAMA, ensure_ascii=False)).replace('__NAMES__', json.dumps(NAMES, ensure_ascii=False)).replace('__CFG__', cfg).replace('__NK__', nkdata).replace('__JANOI__', janoi)
BODY = '\n<main class="wrap">\n' + '\n'.join(home) + '\n'.join(views) + MU + '\n</main>\n'
page = head_top + CSS + gvcss + nb_to_head + '</head>\n' + body_lock + BODY + APP + tail
page = page.replace('<h1>ग्रंथालय · Granthalaya</h1>', '<h1>संस्कार प्रयोग पद्धति</h1>', 1)
open(f'{out}/index.html', 'w', encoding='utf-8').write(page)
shutil.copy(f'{G}/granthalaya/nitya-tarpan-vidhi/guruji-cutout.webp', out)
shutil.copy(f'{DEV}/tools/sanskar/world-cities.js', out)

# old URLs → redirect into the app
RED = '''<!DOCTYPE html><html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>संस्कार प्रयोग पद्धति</title>
<script>location.replace("{u}{h}")</script>
<meta http-equiv="refresh" content="0;url={u}{h}"></head><body><p><a href="{u}{h}">संस्कार प्रयोग पद्धति खोलें →</a></p></body></html>
'''
os.makedirs(f'{G}/granthalaya/shishu-sanskar', exist_ok=True)
for f in os.listdir(f'{G}/granthalaya/shishu-sanskar'): os.remove(f'{G}/granthalaya/shishu-sanskar/{f}')
open(f'{G}/granthalaya/shishu-sanskar/index.html', 'w', encoding='utf-8').write(RED.format(u='../sanskar-paddhati/', h='#annaprashan'))
# /namkaran/ — standalone Namkaran app (same code as the granth's namkaran view, opens on "लेखन कार्य")
nk = page
for a, b in [('"../../', '"../'), ("'../../", "'../"), ('src="world-cities.js', 'src="../granthalaya/sanskar-paddhati/world-cities.js'),
             ('src="guruji-cutout.webp', 'src="../granthalaya/sanskar-paddhati/guruji-cutout.webp'), ('href="../vivah-paddhati/', 'href="../granthalaya/vivah-paddhati/'),
             ('href="../markandeya-pujan/', 'href="../granthalaya/markandeya-pujan/'), ('href="../"', 'href="../granthalaya/"')]:
    nk = nk.replace(a, b)
nk = re.sub(r'<link rel="manifest"[^>]*>', '', nk)
nk = re.sub(r'<title>[^<]*</title>', '<title>नामकरण · नामाक्षर व लेखन · Niyati</title>', nk, 1)
nk = nk.replace('<h1>संस्कार प्रयोग पद्धति</h1>', '<h1>नामकरण · नामाक्षर</h1>', 1)
nk = nk.replace('</head>', '<script>window.NK_ONLY=1</script><style>#v-home,#v-namkaran .back{display:none!important}#v-namkaran .tabs button[data-p=lekh]{order:-1}</style></head>', 1)
open(f'{G}/namkaran/index.html', 'w', encoding='utf-8').write(nk)
print('built', len(page))
