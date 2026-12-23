#!/usr/bin/env python3
"""Build granthalaya/din-muhurat/ — choose a date (UK / India city) and get the day's muhurat:
panchang, best times (choghadiya minus Rahu/Yamaganda/Gulika/Durmuhurta/Bhadra), times to avoid, Brahma/Abhijit/Pradosh,
what the day suits (nakshatra group, vaar, tithi, yoga) and the full day/night choghadiya. Reuses the lock, menu and footer of
nitya-tarpan-vidhi and the PK astronomy (tools/panchang/pk.js). Also adds a tile in portal.html. Usage: build.py <gh-pages worktree>"""
import sys, os, re, shutil
G = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__))
src = open(f'{G}/granthalaya/nitya-tarpan-vidhi/index.html', encoding='utf-8').read()
out = f'{G}/granthalaya/din-muhurat'; os.makedirs(out, exist_ok=True)
head_top = src[:src.index('<style>\n:root')]
nb_to_head = src[src.index('<!--nb-->'):src.index('</head>')]
b0 = src.index('<body>'); lk = src.index('document.getElementById("nLockF")', b0)
body_lock = src[b0:src.index('</script>', lk) + 9]
tail = src[src.index('<!--nf-->'):]
head_top = re.sub(r'<title>[^<]*</title>\n?', '', head_top)
head_top = head_top.replace('<meta name="viewport" content="width=device-width, initial-scale=1">',
 '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n<title>दिवस मुहूर्त · Din Muhurat · Niyati</title>\n'
 '<link rel="apple-touch-icon" href="../aaj-ka-panchang/icon-180.png">\n<meta name="theme-color" content="#4e100c">')
pk = open(os.path.join(H, '..', 'panchang', 'pk.js'), encoding='utf-8').read().replace(
 'window.PK={', 'window.PKX={sunLon:sunLon,moonLon:moonLon,ayan:ayan,sunTimes:sunTimes,karName:karName,NAKS:NAKS,YOGA:YOGA};window.PK={', 1)
assert 'window.PKX' in pk
CSS = r"""<style>
:root{--bg:#fbf4e6;--ink:#2b1d12;--mute:#7a6650;--mar:#6e0d0d;--gold:#d9ad3c;--line:#e3cfa9;--card:#fffdf8}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:Mukta,'Noto Serif Devanagari',system-ui,sans-serif;line-height:1.5;-webkit-text-size-adjust:100%}
.dm{max-width:680px;margin:0 auto;padding:12px 12px 28px}
.dh{text-align:center;padding:18px 12px 14px;border-radius:22px;color:#fbe9c6;background:radial-gradient(90% 120% at 0 0,rgba(255,193,7,.3),transparent 60%),linear-gradient(120deg,#7a1520,#a8321b 55%,#5c0f12);border:2px solid var(--gold);box-shadow:inset 0 0 0 4px rgba(0,0,0,.15),0 10px 24px rgba(92,15,18,.22)}
.dh h1{margin:0;font:400 clamp(26px,7vw,34px)/1.2 "Yatra One",serif;color:#ffe08a}
.dh p{margin:4px 0 0;font-size:15px;opacity:.92}
.ctl{margin:12px 0;padding:12px;border-radius:18px;background:var(--card);border:1px solid var(--line);display:grid;gap:10px}
.dr{display:flex;gap:8px;align-items:center}
.dr input{flex:1;min-width:0;font:600 17px Mukta,sans-serif;padding:10px 12px;border-radius:12px;border:2px solid var(--gold);background:#fff;color:var(--ink)}
.dr button,#dmR button{all:unset;cursor:pointer;-webkit-tap-highlight-color:transparent;padding:9px 13px;border-radius:12px;background:#f6e3b8;color:var(--mar);font:700 16px Mukta,sans-serif;text-align:center}
#dmT{background:var(--mar)!important;color:#ffe08a!important}
.pl{display:flex;gap:8px;align-items:center}
#dmR{display:inline-flex;padding:3px;border-radius:999px;background:#f1e4c8}
#dmR button{padding:6px 14px;border-radius:999px;font-size:15px;background:none}
#dmR button.on{background:var(--mar);color:#ffe08a}
.pl select{flex:1;min-width:0;font:600 16px Mukta,sans-serif;padding:9px 10px;border-radius:12px;border:1px solid var(--line);background:#fff;color:var(--ink)}
.dc{margin:0 0 12px;padding:14px;border-radius:18px;background:var(--card);border:1px solid var(--line);box-shadow:0 4px 12px rgba(92,15,18,.06)}
.dc h2{margin:0 0 10px;font:400 21px/1.3 "Yatra One",serif;color:var(--mar)}
.dc h2 small{display:block;font:500 14px Mukta,sans-serif;color:var(--mute)}
.pg{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.pg>div{padding:8px 10px;border-radius:12px;background:#fbf0d9}
.pg .w2{grid-column:1/-1}
.pg i{display:block;font-style:normal;font-size:13px;color:var(--mute)}
.pg b{font-size:17px;color:var(--mar)}.pg small{font-size:13.5px;color:var(--mute)}
.t{white-space:nowrap;font-weight:700}.t sup{font-size:10px;color:#c43e00}
.tl{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.tl li{padding:10px 12px;border-radius:14px;border-left:6px solid #2e7d32;background:#eef7ee}
.tl li>div{font-size:16.5px;color:#1b3d1b}.tl li b{display:block;font-size:17px;color:#1b5e20}.tl li small{display:block;color:#4a5a4a;font-size:14px}
.tl li.ab{border-color:#c99700;background:#fff6d6}.tl li.ab b{color:#8a5a00}.tl li.q1{border-color:#c99700;background:#fff8e1}.tl li.q1 b{color:#8a5a00}
.no .tl li{border-color:#b71c1c;background:#fdecea}.no .tl li>div{color:#5c0f12}.no .tl li b{color:#b71c1c}
.sp .tl li{border-color:#283593;background:#eef0fb}.sp .tl li>div{color:#1a237e}.sp .tl li b{color:#283593}
.nl{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.nl li{padding:10px 12px;border-radius:14px;background:#f5f5f5;border-left:6px solid #999}
.nl li b{display:block;font-size:16.5px}.nl li small{display:block;font-size:14.5px;color:#4a3a2a}
.nl .z2{background:#eef7ee;border-color:#2e7d32}.nl .z2 b{color:#1b5e20}.nl .z0{background:#fdecea;border-color:#b71c1c}.nl .z0 b{color:#b71c1c}.nl .z1{background:#fff8e1;border-color:#c99700}.nl .z1 b{color:#8a5a00}
.nt{margin:8px 0 0;font-size:13px;color:var(--mute)}
.chd>summary{cursor:pointer;font:400 19px "Yatra One",serif;color:var(--mar);list-style:none}
.chd>summary::-webkit-details-marker{display:none}.chd>summary:after{content:" ›";display:inline-block;transition:transform .3s}.chd[open]>summary:after{transform:rotate(90deg)}
.cg{display:grid;grid-template-columns:1fr;gap:10px;margin-top:10px}
@media(min-width:560px){.cg{grid-template-columns:1fr 1fr}}
.cg h3{margin:0 0 6px;font-size:16px;color:var(--mar)}
.cg ul{list-style:none;margin:0;padding:0;display:grid;gap:5px}
.cg li{display:flex;justify-content:space-between;gap:8px;padding:6px 10px;border-radius:10px;font-size:14.5px}
.cg li b{font-size:15px}.cg .c2{background:#e3f2e3;color:#1b5e20}.cg .c1{background:#fff3c4;color:#7a5200}.cg .c0{background:#fbe0dd;color:#8e1b16}
.cks{display:grid;grid-template-columns:1fr 1fr;gap:6px}
.ck{display:block;padding:6px 9px;border-radius:12px;font-size:13.5px;line-height:1.3;border:1px solid}
.ck b{display:block;font-weight:700;font-size:14px}.ck .t{font-weight:600}
.ka{background:#fff4cc;border-color:#e0b100;color:#6b4700}.kb{background:#eef0fb;border-color:#9aa3df;color:#1a237e}.kp{background:#f3e8fb;border-color:#b58ad6;color:#4a1a70}
.kn{background:#fdecea;border-color:#e3a19b;color:#8e1b16}.kx{background:#f3f3f3;border-color:#ccc;color:#555}
.rw{list-style:none;margin:0;padding:0;display:grid;gap:5px}
.rw li{display:grid;grid-template-columns:auto 1fr;gap:10px;align-items:center;padding:7px 10px;border-radius:12px;border-left:6px solid #bbb;background:#f6f6f6}
.rw .rt{font-size:14.5px;display:flex;flex-direction:column;line-height:1.25;min-width:96px}.rw .rt i{display:none}
.rw .rl b{display:block;font-size:15.5px;line-height:1.3}.rw .rl small{display:block;font-size:13px;color:#5a4a3a;line-height:1.35}
.rw .rg{background:#e9f6ea;border-color:#2e7d32}.rw .rg b{color:#1b5e20}
.rw .ra{background:#fff4cc;border-color:#e0b100}.rw .ra b{color:#7a5200}
.rw .rc{background:#fffbea;border-color:#e6c65a}.rw .rc b{color:#7a5a00}
.rw .rx{background:#f4f1ec;border-color:#c9bfb0}.rw .rx b{color:#6b5d4d}
.rw .rb{background:#fdecea;border-color:#c62828}.rw .rb b{color:#b71c1c}
.lgr{display:flex;justify-content:center}#dmLg{display:inline-flex;padding:3px;border-radius:999px;background:#f1e4c8}#dmLg button{all:unset;cursor:pointer;padding:7px 16px;border-radius:999px;font:700 15px Mukta,"Noto Sans Gujarati",sans-serif;color:var(--mar)}#dmLg button.on{background:var(--mar);color:#ffe08a}
.pdr{text-align:center;margin:4px 0 12px}#dmPdf{all:unset;cursor:pointer;display:inline-block;padding:13px 22px;border-radius:999px;background:linear-gradient(135deg,#7a1520,#a8321b);color:#ffe08a;font:700 17px Mukta,"Noto Sans Gujarati",sans-serif;box-shadow:0 6px 16px rgba(92,15,18,.25)}#dmMsg{margin-top:8px}
.rec{border:2px solid #2e7d32;background:linear-gradient(#f3fbf3,#fffdf8)}.rcg{display:grid;grid-template-columns:1fr;gap:8px}@media(min-width:560px){.rcg{grid-template-columns:repeat(3,1fr)}}
.rcc{padding:10px;border-radius:14px;background:#fff;border:1px solid #cfe6cf}.rcc.rc1{border:2px solid #2e7d32;background:#eef8ee}.rcc h3{margin:0;font-size:16.5px;color:#1b5e20}.rcc h3 em{font-style:normal;font-size:12px;padding:1px 8px;border-radius:999px;background:#2e7d32;color:#fff;margin-left:4px;vertical-align:2px}
.rcc p{margin:2px 0 6px;font-size:13px;color:var(--mute)}.rci{padding:6px 8px;border-radius:10px;background:#e3f2e3;margin-top:5px}.rci .t2{display:block;font-weight:700;color:#1b3d1b;font-size:15.5px}.rci b{display:block;color:#1b5e20;font-size:14.5px}.rci small{display:block;font-size:12.5px;color:#4a5a4a}.rci.rno{background:#f4f1ec;color:#6b5d4d;font-size:13.5px}
.fn{text-align:center;font-size:12.5px;color:var(--mute);margin-top:10px}
</style>
"""
BODY = r"""
<main class="dm">
<header class="dh"><h1>दिवस मुहूर्त</h1><p>दिनांक चुनें — उस दिन के शुभ समय, राहुकाल, चौघड़िया और पूरा मुहूर्त-विचार</p></header>
<div class="ctl">
<div class="lgr"><span id="dmLg" role="group" aria-label="भाषा / Language"><button type="button" data-l="hi">हिंदी</button><button type="button" data-l="en">English</button><button type="button" data-l="gu">ગુજરાતી</button></span></div>
<div class="dr"><button type="button" id="dmP" aria-label="पिछला दिन">◀</button><input type="date" id="dmD" aria-label="दिनांक"><button type="button" id="dmN" aria-label="अगला दिन">▶</button><button type="button" id="dmT">आज</button></div>
<div class="pl"><span id="dmR"><button type="button" data-r="uk">🇬🇧 UK</button><button type="button" data-r="in">🇮🇳 भारत</button></span><select id="dmC" aria-label="शहर"></select></div>
</div>
<div id="dmOut"></div>
<div class="pdr"><button type="button" id="dmPdf">📄 PDF बनाएँ / WhatsApp पर भेजें</button><div id="dmMsg" class="nt" aria-live="polite"></div></div>
<p class="fn">गणना स्थानीय सूर्योदय-सूर्यास्त और खगोलीय सूत्रों (लाहिरी अयनांश) से फ़ोन पर ही होती है — बिना नेट के भी।<br>विवाह, गृह प्रवेश जैसे बड़े संस्कारों हेतु आचार्य से विस्तृत मुहूर्त अवश्य दिखवाएँ।</p>
</main>
"""
html = (head_top + CSS + nb_to_head + '</head>\n' + body_lock + '\n' + BODY + '<script>' + pk + '</script>\n<script src="../../kundli/js/npdf.js"></script>\n<script>' +
        open(os.path.join(H, 'app.js'), encoding='utf-8').read() + '</script>\n' + tail)
html = html.replace('<h1>ग्रंथालय · Granthalaya</h1>', '<h1>दिवस मुहूर्त</h1>')
open(f'{out}/index.html', 'w', encoding='utf-8').write(html)
# portal tile
p = f'{G}/portal.html'; s = open(p, encoding='utf-8').read()
if 'din-muhurat' not in s:
    a = "main.push({ icon: '🧭', title: 'वास्तु विचार', desc: 'Vastu Vichar · नक्शा · PDF', url: 'https://www.niyatiweddings.co.uk/granthalaya/vastu/' });"
    assert a in s
    s = s.replace(a, a + "\n  main.push({ icon: '🕰️', title: 'दिवस मुहूर्त', desc: 'Din Muhurat · राहुकाल · चौघड़िया', url: 'https://www.niyatiweddings.co.uk/granthalaya/din-muhurat/' });", 1)
    open(p, 'w', encoding='utf-8').write(s)
print('built', out, len(html))
