#!/usr/bin/env python3
"""Build granthalaya/sanskar-paddhati/ — संस्कार प्रयोग पद्धति (मुहूर्त सहित), an app-style locked granth:
every sanskar with नियम, मुहूर्त finder (namkaran/lib/muhurta.js engine), विधि and सामग्री.
Book text: granth-src/shishu-sanskar/text1-3.md (श्रीनैमित्तिककर्मप्रकाश pp.202-207).
Also writes redirect pages for the old granthalaya/shishu-sanskar/ and /namkaran/ URLs.
Usage: build.py <gh-pages worktree> <dev repo>"""
import sys, os, re, json, shutil, html as H
G, DEV = sys.argv[1], sys.argv[2]
sys.path.insert(0, DEV + '/tools/panchang'); import skp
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
        pans.append('<div class="mslot"></div>' + (f'<p class="note"><a href="../../muhurat/?t={s["mu"]}">विस्तृत मुहूर्त पोर्टल में देखें →</a></p>' if s['mu'] in PORTAL else ''))
    vd = SKD if sid not in ('vivah', 'antyeshti') else ''
    tg = {x[3] for x in s['vidhi'] if len(x) > 3 and x[3]}
    if tg: vd += '<p class="lg">' + ' '.join(f'<span class="st {k}">{C.TAGS[k]}</span>' for k in 'gpl' if k in tg) + ' <span>— ग्रन्थ = श्रीनैमित्तिककर्मप्रकाश · पारस्कर = पारस्कर गृह्यसूत्र · लोकाचार = कुल/गुजराती परम्परा</span></p>'
    vd += steps(s['vidhi'])
    if bk and bk[1]: vd += book(bk[1], 'मूल ग्रन्थ-पाठ · प्रयोग')
    if s.get('link'): vd += f'<a class="go" href="{s["link"][0]}">{s["link"][1]}</a>'
    tabs.append(('vidhi', 'पूजा विधि')); pans.append(vd)
    if s.get('samagri'):
        tabs.append(('sam', 'सामग्री')); pans.append('<ul class="sam">' + ''.join(f'<li>{e(x)}</li>' for x in s['samagri']) + '</ul>')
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

MU = '''<div class="mbox" id="mform">
<div class="mf">
<label id="lD"><span id="lDt">जन्म तारीख</span><input type="date" id="mD"></label>
<label id="lTm"><span>जन्म समय <small>(वैकल्पिक)</small></span><input type="time" id="mTm"></label>
<label id="lG"><span>शिशु</span><select id="mG"><option value="b">बालक</option><option value="f">बालिका</option></select></label>
<label id="lV"><span>वर्ण</span><select id="mV"><option value="b">ब्राह्मण</option><option value="k">क्षत्रिय</option><option value="v">वैश्य</option></select></label>
<label class="full"><span>स्थान</span><select id="mL"></select></label>
</div>
<button type="button" class="mgo" id="mGo">शुभ मुहूर्त दिखाएँ</button>
<div class="mr" id="mR" aria-live="polite"></div>
<p class="note">गणना खगोलीय सूत्रों (लाहिरी अयनांश) से — तिथि, वार, नक्षत्र, मास के साथ अशुभ योग, भद्रा, राहुकाल, गण्डान्त भी छोड़े जाते हैं। अन्तिम निर्णय आचार्य स्थानीय पंचांग व कुल-परम्परा देखकर करें।</p>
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
.note{font-size:.78em;color:var(--mute);margin-top:10px}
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
@media (max-width:420px){.mf{grid-template-columns:1fr}}
@media print{.tabs,.back,.mbox,.skd{display:none}.pn[hidden]{display:block!important}details>*{display:block}}
</style>
'''

nkdata = open(f'{DEV}/tools/sanskar/nkdata.js', encoding='utf-8').read()

APP = r'''<script src="../../namkaran/lib/astro.js?v=20261211a"></script>
<script src="../../namkaran/lib/muhurta.js?v=20261211b"></script>
<script>
(function(){
"use strict";
var M=window.Muhurta,A=window.Astro,$=function(i){return document.getElementById(i)},DAY=864e5;
var CFG=__CFG__;
__NK__
var TN=["प्रतिपदा","द्वितीया","तृतीया","चतुर्थी","पंचमी","षष्ठी","सप्तमी","अष्टमी","नवमी","दशमी","एकादशी","द्वादशी","त्रयोदशी","चतुर्दशी","पूर्णिमा"];
var MASA=["चैत्र","वैशाख","ज्येष्ठ","आषाढ़","श्रावण","भाद्रपद","आश्विन","कार्तिक","मार्गशीर्ष","पौष","माघ","फाल्गुन"];
var VAAR=["रवि","सोम","मंगल","बुध","गुरु","शुक्र","शनि"];
var FL={ast:"गुरु-शुक्र अस्त",kh:"खरमास",ch:"चातुर्मास",adh:"अधिक मास",ho:"होलाष्टक",pp:"पितृपक्ष",ky:"क्षय तिथि"};
function tname(t){if(t===30)return 'अमावस्या';return (t>15?'कृष्ण ':'शुक्ल ')+TN[(t-1)%15]}
var LOC=[["लंदन",51.5072,-0.1276,"Europe/London"],["लेस्टर",52.6369,-1.1398,"Europe/London"],["बर्मिंघम",52.4862,-1.8904,"Europe/London"],["मैनचेस्टर",53.4808,-2.2426,"Europe/London"],["एडिनबरा",55.9533,-3.1883,"Europe/London"],["ग्लासगो",55.8642,-4.2518,"Europe/London"],
 ["अहमदाबाद",23.0225,72.5714,"Asia/Kolkata"],["वडोदरा",22.3072,73.1812,"Asia/Kolkata"],["सूरत",21.1702,72.8311,"Asia/Kolkata"],["राजकोट",22.3039,70.8022,"Asia/Kolkata"],["मुंबई",19.076,72.8777,"Asia/Kolkata"],["दिल्ली",28.6139,77.209,"Asia/Kolkata"]];
LOC.forEach(function(l,i){var o=document.createElement('option');o.value=i;o.textContent=l[0]+(l[3]==='Europe/London'?' (UK)':' (भारत)');$('mL').appendChild(o)});
var base=function(id){return M.byId[id]};
var X=function(id,o){return Object.assign({},base(id),o||{})};
// ग्रंथ-नियम: श्रीनैमित्तिककर्मप्रकाश (पूर्वार्ध) · मुहूर्त चिन्तामणि
var UTT=[9,10,11,0,1,2];
var CHAUL={id:'mundan',nak:[0,4,6,7,12,13,14,17,21,22,26],ts:[2,3,5,6,7,8,10,11,12,13,15],tk:[],vg:[1,3,4,5],vm:[],sun:UTT,ast:1,kh:1,ch:1,adh:1,lg:[1,2,3,5,6,8,11],lm:[]};
var R={
 garbhadhan:{T:{id:'garbhadhan',nak:[3,4,11,12,14,16,20,21,22,23,25],ts:[1,3,5,10,11,13],tk:[1,3,5,10,11,13],vg:[1,3,4,5],vm:[],night:1},base:'raj',r:[[3,9],[11,11],[13,15]],txt:'रजोदर्शन से 4थी से 16वीं रात्रि (11वीं, 13वीं छोड़कर)'},
 pumsavan:{T:base('pumsavan'),base:'garbh',r:[[30,91]],txt:'गर्भ का दूसरा या तीसरा मास'},
 simant:{T:X('simant',{nak:[12,4,7,18,21,6,11,20,25,3,26],ts:[1,2,3,5,7,10,11,13,15],tk:[1,2,3,5,7,10,11,13],vg:[0,2,4],vm:[]}),base:'garbh',r:[[150,181],[210,241]],txt:'गर्भ का छठा या आठवाँ मास'},
 sutika:{T:{id:'sutika',nak:[0,3,4,10,11,12,14,16,17,20,22,25,26],ts:[1,2,3,5,6,7,8,10,11,12,13,15],tk:[1,2,3,5,6,7,8,10,11,12,13],vg:[0,2,4],vm:[]},base:'birth',r:[[10,40]],txt:'जन्म से दस दिन पूरे होने के बाद',fb:60},
 namkaran:{T:X('namkaran',{nak:[0,3,4,6,7,11,12,14,16,20,21,22,23,25,26],ts:[1,2,3,5,7,10,11,13],tk:[1,2,3,5,7,10,11,13],vg:[1,3,4,5],vm:[],lg:[1,4,7,10],lm:[]}),base:'birth',r:[[10,12],[15,15],[17,17],[21,21],[29,40]],txt:'जन्म से 11वाँ दिन; न हो सके तो 12, 13, 16, 18, 22वाँ दिन या एक मास पर',fb:120},
 dolarohan:{T:{id:'dolarohan',nak:[0,3,4,6,7,11,12,13,14,16,20,21,25,26],ts:[1,2,3,5,6,7,8,10,11,12,13,15],tk:[1,2,3,5,6,7,8,10,11,12,13],vg:[1,3,4,5],vm:[]},base:'birth',r:[[9,9],[11,12],[15,15],[21,21]],txt:'जन्म से 10, 12 (पुत्री 13), 16 या 22वाँ दिन',fb:40},
 nishkraman:{T:X('nishkraman',{nak:[0,3,4,6,7,11,12,16,20,21,22,25,26],ts:[1,2,3,5,6,7,8,10,11,12,13,15],tk:[1,2,3,5,6,7,8,10,11],vg:[3,4,5],vm:[]}),base:'birth',r:[[60,121]],txt:'जन्म से तीसरा या चौथा मास'},
 annaprashan:{T:base('annaprashan'),base:'birth',r:[[150,181],[210,241]],txt:'जन्म से छठा या आठवाँ मास (बालिका: पाँचवाँ या सातवाँ)'},
 mundan:{T:CHAUL,base:'birth',r:[[0,365],[730,1095],[1460,1825]],txt:'पहला या तीसरा वर्ष (नारद: तीसरा श्रेष्ठ; पाँचवाँ मध्यम); उत्तरायण, शुक्ल पक्ष'},
 karnavedh:{T:X('karnavedh',{nak:[0,11,12,13,20,22,25,26],ts:[2,3,5,6,7,10,12,13],tk:[2,3,5,6,7,10,12,13],vg:[1,3,4,5],vm:[],mu:[0,7,9,11],mm:[],kh:0,ch:0,adh:0,ast:0}),base:'birth',r:[[180,241],[270,301],[330,361],[730,1095],[1460,1825]],txt:'सातवाँ, आठवाँ, दसवाँ या बारहवाँ मास, अथवा तीसरा या पाँचवाँ वर्ष; मास: कार्तिक, पौष, फाल्गुन, चैत्र'},
 vidyarambh:{T:X('vidyarambh',{nak:[0,4,5,6,7,8,10,12,13,14,16,19,21,22,23,24,26],ts:[2,3,5,7,10,11,12,13],tk:[2,3,5,7,10,11,12,13],vg:[1,3,4,5],vm:[0],sun:UTT}),base:'birth',r:[[1460,1825]],txt:'पाँचवाँ वर्ष, उत्तरायण'},
 upanayan:{T:X('upanayan',{nak:[0,4,7,12,13,14,17,21,22,23,26],ts:[2,3,5,6,7,10,11,12,13],tk:[2,3,5],vg:[3,4,5],vm:[0,1,6],sun:null,mu:[10,11,0,1],mm:[2],kh:0}),base:'birth',txt:'गर्भ से 8वाँ (ब्राह्मण), 11वाँ (क्षत्रिय), 12वाँ (वैश्य) वर्ष; माघ से ज्येष्ठ'},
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
 var bs=v.querySelectorAll('.tabs button'),t=tab||curTab[id]||bs[0].getAttribute('data-p');
 if(!v.querySelector('.pn[data-p="'+t+'"]'))t=bs[0].getAttribute('data-p');
 bs.forEach(function(b){b.setAttribute('aria-selected',b.getAttribute('data-p')===t)});
 v.querySelectorAll('.pn').forEach(function(p){p.hidden=p.getAttribute('data-p')!==t});curTab[id]=t;
}
document.querySelectorAll('.tabs button').forEach(function(b){b.addEventListener('click',function(){var t=b.getAttribute('data-p');history.replaceState(null,'','#'+cur+(t==='niyam'?'':'/'+t));show(cur,t);var tb=b.parentNode;if(tb.getBoundingClientRect().top<0||window.scrollY>tb.offsetTop)window.scrollTo(0,tb.offsetTop-4)})});
function route(){var h=decodeURIComponent(location.hash.slice(1)).split('/');var id=h[0]==='shishu'?'annaprashan':h[0];show(id,h[1]);window.scrollTo(0,0)}
window.addEventListener('hashchange',route);

// ---------- muhurat form ----------
var ST={};try{ST=JSON.parse(localStorage.getItem('sanskar_mu')||'{}')}catch(e){}
try{var old=JSON.parse(localStorage.getItem('shishu_mu')||'null');if(old&&!ST.birth){ST.birth=old.d;ST.tm=old.tm;ST.l=old.l}}catch(e){}
if(ST.l!=null)$('mL').value=ST.l;if(ST.tm)$('mTm').value=ST.tm;if(ST.g)$('mG').value=ST.g;if(ST.v)$('mV').value=ST.v;
var BL={birth:'जन्म तारीख',garbh:'गर्भधारण की (अनुमानित) तारीख',raj:'रजोदर्शन (मासिक धर्म आरम्भ) की तारीख'};
function bkind(){var k=CFG[cur];return k==='dugdhapan'||k==='vardhapan'||k==='shashthi'?'birth':(R[k]||{}).base}
function save(){var k=bkind();if(k&&k!=='none')ST[k]=$('mD').value;ST.tm=$('mTm').value;ST.l=$('mL').value;ST.g=$('mG').value;ST.v=$('mV').value;try{localStorage.setItem('sanskar_mu',JSON.stringify(ST))}catch(e){}}
function setup(id){var k=CFG[id],b=bkind();
 $('lD').hidden=b==='none';$('lDt').textContent=BL[b]||'';$('mD').value=ST[b]||'';
 $('lTm').hidden=b!=='birth'||k==='shashthi';$('lG').hidden=['namkaran','dolarohan','annaprashan'].indexOf(k)<0;$('lV').hidden=k!=='upanayan'&&k!=='keshant';
 $('mR').innerHTML=''}
['mD','mTm','mL','mG','mV'].forEach(function(i){$(i).addEventListener('change',function(){save();$('mR').innerHTML=''})});
function dOf(a){return Date.UTC(a[0],a[1]-1,a[2])}
function arr(ms){var d=new Date(ms);return [d.getUTCFullYear(),d.getUTCMonth()+1,d.getUTCDate()]}
function today(){var o={};new Intl.DateTimeFormat('en-GB',{timeZone:LOC[+$('mL').value][3],year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(new Date()).forEach(function(p){o[p.type]=p.value});return Date.UTC(+o.year,o.month-1,+o.day)}
function hiD(ms){return new Intl.DateTimeFormat('hi-IN',{timeZone:'UTC',weekday:'long',day:'numeric',month:'long',year:'numeric'}).format(new Date(ms))}
function tm(jd,z){return new Intl.DateTimeFormat('en-GB',{timeZone:z,hourCycle:'h23',hour:'2-digit',minute:'2-digit'}).format(new Date((jd-2440587.5)*DAY))}
function loc(){var l=LOC[+$('mL').value];return {name:l[0],lat:l[1],lon:l[2],zone:l[3]}}
function di(ms,L){var a=arr(ms);return M.dayInfo(a[0],a[1],a[2],L)}
var busy=0,run=0;
function scan(ranges,fn,max,done){var L=loc(),i=0,ms=ranges.length?ranges[0][0]:0,found=0,my=++run;
 (function step(){if(my!==run)return;var t0=Date.now();
  while(i<ranges.length&&Date.now()-t0<40){if(ms>ranges[i][1]){i++;if(i<ranges.length)ms=ranges[i][0];continue}
   var d=di(ms,L);if(d&&fn(d,ms,L))found++;ms+=DAY;if(found>=max){i=ranges.length;break}}
  if(i<ranges.length)setTimeout(step,0);else done(found)})()}
function birthJd(){var dv=$('mD').value,tv=$('mTm').value;if(!dv||!tv)return null;var p=dv.split('-').map(Number),q=tv.split(':').map(Number),L=loc();
 var off=A.tzOffsetMinutes(Date.UTC(p[0],p[1]-1,p[2],q[0],q[1]),L.zone);return (Date.UTC(p[0],p[1]-1,p[2],q[0],q[1])-off*60000)/DAY+2440587.5}
function moonAt(jd){var s=A.siderealPositionsAt(jd),NKD=360/27;return {nk:Math.floor(s.Moon/NKD),pada:Math.floor((s.Moon%NKD)/(NKD/4)),rashi:Math.floor(s.Moon/30),t:Math.floor((((s.Moon-s.Sun)%360+360)%360)/12)+1}}
function birthT(){var jd=birthJd();if(jd==null){var b=di(dOf($('mD').value.split('-').map(Number)),loc());return b?b.samples[0].t:null}return moonAt(jd).t}
function ord(n){return n+'वाँ'}
function wins(d,L,list){return list.map(function(w){return '<span class="w">⏰ '+tm(w.start,L.zone)+' – '+tm(w.end,L.zone)+'</span><small>'+tname(w.t)+' · '+NAK[w.nk]+' नक्षत्र</small>'}).join('')}
function akshar(){var jd=birthJd();if(jd==null)return '<div class="kal">नामाक्षर के लिए <b>जन्म समय</b> भी भरें।</div>';
 var b=moonAt(jd),pl=PADA[b.nk],boy=$('mG').value!=='f';
 return '<div class="ak"><div class="big">'+pl[b.pada]+'<small>नामाक्षर</small></div><p><b>'+NAK[b.nk]+'</b> नक्षत्र, '+(b.pada+1)+'वाँ चरण · राशि <b>'+RASHI[b.rashi]+'</b><br>चारों चरण-अक्षर: '+pl.join(' · ')+'<br>राशि-अक्षर (गुजराती परम्परा): <b>'+RASHI_HI[b.rashi]+'</b> · '+RASHI_GU[b.rashi]+'<br><small>नक्षत्र देवता: '+NAK_DEVA[b.nk]+' · '+(boy?'बालक: सम अक्षरों (2, 4) का नाम शुभ':'बालिका: विषम अक्षरों (3, 5) का नाम शुभ')+'</small></p></div>'+(GANDA.indexOf(b.nk)>=0?'<div class="kal">⚠️ '+NAK[b.nk]+' गण्डमूल नक्षत्र है — 27वें दिन इसी नक्षत्र में मूल-शान्ति का विचार करें।</div>':'')}
$('mGo').onclick=function(){
 var k=CFG[cur],bk=bkind(),dv=$('mD').value,out=$('mR');
 if(bk!=='none'&&!dv){out.innerHTML='<p class="none">कृपया '+BL[bk]+' भरें।</p>';return}
 save();var b=dv?dOf(dv.split('-').map(Number)):0,now=today(),L=loc(),rows=[],head='';
 out.innerHTML='<p class="none">गणना हो रही है…</p>';
 var fin=function(){out.innerHTML=head+(rows.length?rows.join(''):'<p class="none">इस अवधि में नियमों के अनुसार कोई शुभ समय नहीं मिला।</p>')};
 if(k==='dugdhapan'){
  var d31=b+30*DAY,d31i=di(d31,L),dok=d31i&&R.dolarohan.T.vg.indexOf(d31i.wd)>=0;head='<div class="kal"><b>दुग्धपान (ग्रन्थ):</b> जन्म से 31वाँ दिन — <b>'+hiD(d31)+'</b>'+(d31<now?' (बीत चुका)':'')+(d31i?'<br><small>'+tname(d31i.samples[0].t)+' · '+NAK[d31i.samples[0].nk]+' · '+(dok?'वार ग्राह्य':'वार ग्राह्य नहीं (सोम, बुध, गुरु, शुक्र श्रेष्ठ)')+'</small>':'')+'</div>';
  var jd=birthJd();if(jd==null){out.innerHTML=head+'<p class="none">जन्म-नक्षत्र वाले दिन देखने के लिए जन्म समय भी भरें।</p>';return}
  var nk=moonAt(jd).nk;head+='<div class="kal">अथवा जन्म-नक्षत्र <b>'+NAK[nk]+'</b> वाला दिन — यह नक्षत्र जिन दिनों सूर्योदय पर है (जन्म से 60 दिन तक):</div>';
  if(now>b+60*DAY){out.innerHTML=head+'<p class="none">जन्म से 60 दिन बीत चुके हैं — दुग्धपान का काल निकल गया।</p>';return}
  scan([[Math.max(b+DAY,now),b+60*DAY]],function(d,ms){if(d.samples[0].nk!==nk)return false;var vk=R.dolarohan.T.vg.indexOf(d.wd)>=0;rows.push('<div class="d"><b>'+hiD(ms)+'</b><span class="w">सूर्योदय '+tm(d.rise,L.zone)+' · '+NAK[nk]+'</span><small>'+tname(d.samples[0].t)+' · जन्म से '+ord(Math.round((ms-b)/DAY)+1)+' दिन'+(vk?'<span class="ut">शुभ वार</span>':'')+'</small></div>');return true},6,fin);return}
 if(k==='shashthi'){var rowsS=[4,5].map(function(n){var ms=b+n*DAY,dd=di(ms,L);return '<div class="d"><b>'+hiD(ms)+' की रात्रि</b><span class="w">जन्म से '+ord(n+1)+' रात्रि'+(dd?' · सूर्यास्त '+tm(dd.set,L.zone):'')+'</span>'+(ms+DAY<now?'<small>बीत चुकी</small>':'')+'</div>'});
  out.innerHTML='<div class="kal"><b>षष्ठी पूजन (ग्रन्थ):</b> जन्म से पाँचवीं या छठी रात्रि — मुहूर्त-विचार नहीं; सूर्यास्त के बाद पूजन।</div>'+rowsS.join('');return}
 if(k==='vardhapan'){
  var bt=birthT();if(bt==null){out.innerHTML='<p class="none">गणना नहीं हो सकी।</p>';return}
  var age=(now-b)/DAY;
  head='<div class="kal">जन्म-तिथि: <b>'+tname(bt)+'</b>'+($('mTm').value?'':' <small>(जन्म समय न होने से जन्म-दिन के सूर्योदय की तिथि ली गई)</small>')+'<br>'+(age<365?'प्रथम वर्ष: हर मास जन्म-तिथि के दिन वर्धापन — आगे के दिन:':'प्रतिवर्ष वर्षगाँठ पर वर्धापन — आगे के जन्म-तिथि वाले दिन (जन्म-मास वाला दिन वर्षगाँठ है):')+'</div>';
  var bm=null;try{var bd=di(b,L);bm=bd?M.lunarMonth(bd.rise).idx:null}catch(e){}
  var last=-1e15;scan([[Math.max(now,b+DAY),now+400*DAY]],function(d,ms){var hit=d.samples[0].t===bt||(d.flags.kshaya||[]).indexOf(bt)>=0;if(!hit||ms-last<=DAY*1.5){if(hit)last=ms;return false}last=ms;var lm=M.lunarMonth(d.rise).idx,yr=(age>=330&&lm===bm);
   rows.push('<div class="d"><b>'+hiD(ms)+'</b><span class="w">'+tname(bt)+' · '+MASA[lm]+' मास'+(yr?' · 🎉 वर्षगाँठ':'')+'</span><small>सूर्योदय '+tm(d.rise,L.zone)+'</small></div>');return true},age<365?12:13,fin);return}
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
  if(!rs.length){if(k==='garbhadhan'){out.innerHTML=head+'<p class="none">यह ऋतुकाल बीत चुका है — अगले रजोदर्शन की तारीख भरें।</p>';return}
   head+='<p class="none">शास्त्रीय काल बीत चुका है। कुल-परम्परा अनुसार आगे के शुभ दिन (आज से 6 मास):</p>';rs=[[now,now+180*DAY]]}}
 else{rs=[[now,now+365*DAY]];head='<div class="kal"><b>विवाह मुहूर्त</b> — आज से आगे 12 मास (वर-कन्या की कुण्डली से गुण-मेलन व चन्द्र/गुरु-बल अलग से देखें):</div>'}
 var fn=function(d,ms){var res=M.evalDay(Q.T,d);if(!res)return false;var ws=res.wins;
  if(k==='garbhadhan'){ws=ws.map(function(w){return Object.assign({},w,{start:Math.max(w.start,d.set)})}).filter(function(w){return (w.end-w.start)*1440>=47});if(!ws.length)return false}
  var extra='';
  if(bk==='birth'){var dn=Math.round((ms-b)/DAY)+1;extra=dn<=60?' · जन्म से '+ord(dn)+' दिन':' · आयु '+Math.floor((dn-1)/365.25)+' वर्ष '+Math.floor(((dn-1)%365.25)/30.44)+' मास';if((k==='namkaran'&&[11,12,13,16,18,22].indexOf(dn)>=0)||(k==='dolarohan'&&[10,12,13,16,22].indexOf(dn)>=0))extra+='<span class="ut">ग्रन्थोक्त दिन</span>'}
  if(k==='garbhadhan'){var nt=Math.round((ms-b)/DAY)+1;extra=' · '+ord(nt)+' रात्रि ('+(nt%2?'विषम':'सम')+')'}
  rows.push('<div class="d"><b>'+hiD(ms)+'</b><small>'+extra+(res.grade==='uttam'?'<span class="ut">उत्तम</span>':'')+'</small>'+wins(d,L,ws)+'</div>');return true};
 var mx=k==='vivah'?20:15,last=rs[rs.length-1][1];
 scan(rs,fn,mx,function(){if(rows.length||k==='garbhadhan'||k==='vivah'){if(!rows.length&&k==='garbhadhan')head+='<p class="none">इस ऋतुकाल में नियमों के अनुसार शुभ रात्रि नहीं मिली — अगले ऋतुकाल (अगले मास) की तारीख भरकर देखें।</p>';return fin()}
  head+='<p class="none">इस शास्त्रीय काल में नियमों के अनुसार कोई शुभ दिन नहीं मिला। आगे के शुभ दिन (कुल-परम्परा व आचार्य की सम्मति से):</p>';var f=Math.max(last+DAY,now);scan([[f,f+(Q.fb||365)*DAY]],fn,mx,fin)})};
route();
})();
</script>
'''
cfg = json.dumps(CFGJS, ensure_ascii=False)
APP = APP.replace('__CFG__', cfg).replace('__NK__', nkdata)
BODY = '\n<main class="wrap">\n' + '\n'.join(home) + '\n'.join(views) + MU + '\n</main>\n'
page = head_top + CSS + gvcss + nb_to_head + '</head>\n' + body_lock + BODY + APP + tail
page = page.replace('<h1>ग्रंथालय · Granthalaya</h1>', '<h1>संस्कार प्रयोग पद्धति</h1>', 1)
open(f'{out}/index.html', 'w', encoding='utf-8').write(page)
shutil.copy(f'{G}/granthalaya/nitya-tarpan-vidhi/guruji-cutout.webp', out)

# old URLs → redirect into the app
RED = '''<!DOCTYPE html><html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>संस्कार प्रयोग पद्धति</title>
<script>location.replace("{u}{h}")</script>
<meta http-equiv="refresh" content="0;url={u}{h}"></head><body><p><a href="{u}{h}">संस्कार प्रयोग पद्धति खोलें →</a></p></body></html>
'''
os.makedirs(f'{G}/granthalaya/shishu-sanskar', exist_ok=True)
for f in os.listdir(f'{G}/granthalaya/shishu-sanskar'): os.remove(f'{G}/granthalaya/shishu-sanskar/{f}')
open(f'{G}/granthalaya/shishu-sanskar/index.html', 'w', encoding='utf-8').write(RED.format(u='../sanskar-paddhati/', h='#annaprashan'))
open(f'{G}/namkaran/index.html', 'w', encoding='utf-8').write(RED.format(u='../granthalaya/sanskar-paddhati/', h='#namkaran/mu'))
print('built', len(page))
