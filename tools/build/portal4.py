"""पंडित पोर्टल — अंतिम प्रोफेशनल रूप (मंज़ूर डेमो docs/demo/portal-final2.html)।
केवल रूप: ताला, पासवर्ड, डेटा, ग्रंथालय, लिंक वही। पंचांग छिपा रहता है, पट्टी दबाने पर खुलता है।
portal3 के ब्लॉक हटाता है। Idempotent. Usage: portal4.py <gh-pages worktree>"""
import re, sys, json, subprocess
G = sys.argv[1]
p = f'{G}/portal.html'; s = open(p, encoding='utf-8').read()
s = re.sub(r'\n?<!--p3-->.*?<!--/p3-->', '', s, flags=re.S)
s = re.sub(r'\n?<!--p4-->.*?<!--/p4-->', '', s, flags=re.S)

# आने वाली तिथियाँ (उदय-तिथि, पोर्टल के अपने वार्षिक पंचांग से) — UK और भारत
fest = json.loads(subprocess.check_output(['node', '-e', r'''
global.window={};require(process.argv[1]);const L=window.YEARLY.loc,o={};
const N={11:'एकादशी · शुक्ल',26:'एकादशी · कृष्ण',15:'पूर्णिमा',30:'अमावस्या'};
for(const k of ['uk','in']){const d=L[k].days,ks=Object.keys(d).sort(),a=[];let prev=0;
 for(const x of ks){const t=d[x][0];if(N[t]&&t!==prev)a.push([x,N[t]]);prev=t}o[k]=a}
console.log(JSON.stringify(o))''', f'{G}/muhurat/yearly_data.js']).decode())

from PIL import Image, ImageDraw
def port(src, box, out):
    im = Image.open(src).convert('RGBA').crop(box).resize((320, 320), Image.LANCZOS)
    bg = Image.new('RGBA', (320, 320)); d = ImageDraw.Draw(bg)
    for r in range(320, 0, -2):
        t = r / 320; c = (int(251-(251-232)*t), int(243-(243-205)*t), int(226-(226-150)*t), 255)
        d.ellipse((160-r*.75, 120-r*.75, 160+r*.75, 120+r*.75), fill=c)
    bg.alpha_composite(im); bg.convert('RGB').save(out, quality=88)
port(f'{G}/granthalaya/guruji-cutout.webp', (120, -50, 580, 410), f'{G}/images/p4-guru.webp')
port(f'{G}/images/acharya-cutout.webp', (35, -40, 385, 310), f'{G}/images/p4-acharya.webp')

SV = 'fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"'
def sv(d): return f'<svg viewBox="0 0 24 24" {SV}>{d}</svg>'
I = {
 'mu': sv('<circle cx="12" cy="13" r="7"/><path d="M12 9.5V13l2.4 1.6"/><path d="M12 2.5l.8 1.6 1.7.2-1.2 1.2.3 1.7-1.6-.8-1.6.8.3-1.7-1.2-1.2 1.7-.2z"/>'),
 'ku': sv('<rect x="4.5" y="4.5" width="15" height="15"/><path d="M4.5 4.5l15 15M19.5 4.5l-15 15M12 4.5L19.5 12 12 19.5 4.5 12z"/>'),
 'pa': sv('<rect x="4" y="5.5" width="16" height="14" rx="2.5"/><path d="M4 10h16M8.5 3.5v4M15.5 3.5v4"/><path d="M14.5 13.2a2.6 2.6 0 1 0 0 4.2 3.2 3.2 0 0 1 0-4.2z"/>'),
 'ya': sv('<rect x="5.5" y="4.5" width="13" height="16" rx="2"/><path d="M9.5 4.5V3h5v1.5"/><circle cx="12" cy="10.5" r="2.2"/><path d="M8.5 17c.7-2 2-3 3.5-3s2.8 1 3.5 3"/>'),
 'mi': sv('<circle cx="9" cy="13.5" r="4.5"/><circle cx="15" cy="13.5" r="4.5"/><path d="M12 6.8c-1-1.6-3.6-1.3-3.6.8 0 1.4 1.8 2.6 3.6 3.6 1.8-1 3.6-2.2 3.6-3.6 0-2.1-2.6-2.4-3.6-.8z"/>'),
 'na': sv('<path d="M5 19l2.5-.6L18 7.9a1.8 1.8 0 0 0-2.5-2.5L5 15.9z"/><path d="M14 7l3 3"/><path d="M12 19h7"/>'),
 'gr': sv('<path d="M12 6.5c-2-1.4-4.6-1.8-7.5-1.5v13c2.9-.3 5.5.1 7.5 1.5 2-1.4 4.6-1.8 7.5-1.5V5c-2.9-.3-5.5.1-7.5 1.5z"/><path d="M12 6.5v13"/>'),
 'va': sv('<circle cx="12" cy="12" r="8"/><path d="M12 4v2M12 18v2M4 12h2M18 12h2"/><path d="M14.8 9.2l-1.6 4-4 1.6 1.6-4z"/>'),
 'di': sv('<path d="M3.5 18h17"/><path d="M6.5 18a5.5 5.5 0 0 1 11 0"/><path d="M12 6v2.5M5.2 9.2l1.7 1.7M18.8 9.2l-1.7 1.7"/>'),
 'lk': sv('<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>'),
 'se': sv('<circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.2-4.2"/>'),
 'ch': sv('<path d="M9 6l6 6-6 6"/>'),
 'ho': sv('<path d="M4 11l8-6.5 8 6.5"/><path d="M6 9.5V19h12V9.5"/>'),
 'web': sv('<circle cx="12" cy="12" r="8"/><path d="M4 12h16M12 4c2.4 2.4 2.4 13.6 0 16M12 4c-2.4 2.4-2.4 13.6 0 16"/>'),
}
PAT = '<svg class="pat" viewBox="0 0 200 200" fill="none" stroke="currentColor" stroke-width="1">' + ''.join(f'<ellipse cx="100" cy="100" rx="90" ry="28" transform="rotate({a} 100 100)"/>' for a in range(0, 180, 15)) + '<circle cx="100" cy="100" r="40"/><circle cx="100" cy="100" r="95"/></svg>'
def row(k, t, d, h): return f'<a class="p4row" href="{h}"><span class="ri">{I[k]}</span><span class="rt"><b>{t}</b><small>{d}</small></span><span class="rc">{I["ch"]}</span></a>'

HTML = ('<div id="p4">'
 f'<header class="p4hd">{PAT}<div class="bar"><img src="images/niyati-brand.webp" alt=""><div><b>Pandit Portal</b><small>नियति · पंडित पोर्टल</small></div><span class="sp"></span>'
 f'<button class="ib" id="p4s" aria-label="खोजें">{I["se"]}</button><button class="ib" id="p4l" aria-label="लॉक">{I["lk"]}</button></div>'
 '<div class="me"><small id="p4gr">🙏</small><h1>आचार्य श्री</h1></div></header>'
 '<section class="p4card p4gs">'
 '<div class="gp"><span class="ph g"><img src="images/p4-guru.webp" alt="गुरुजी"></span><div><small>॥ सद्गुरु ॥</small><b>परम पूज्य डॉ. नरेंद्र कुमार पंड्या जी</b><em>गुरु कृपा ही केवलम्</em></div></div>'
 '<div class="sep"><span>आशीर्वाद से</span></div>'
 '<div class="gp a"><span class="ph"><img src="images/p4-acharya.webp" alt="आचार्य"></span><div><small>आचार्य</small><b>आचार्य श्री हिनलभाई भोगायता</b><em>M.A., B.Ed. · संस्कृत · धर्मशास्त्र</em></div></div>'
 '</section>'
 f'<button class="p4card p4pb" id="p4pb" aria-expanded="false"><span class="ri">{I["pa"]}</span><span class="rt"><b>आज का पञ्चाङ्ग</b><small id="p4ps">दबाकर खोलें</small></span><span class="rc p4chev">{I["ch"]}</span></button>'
 '<div id="p4pp" hidden><div id="p4sk"></div>'
 '<div class="p4sh"><h3>आने वाली तिथियाँ</h3><small id="p4fl"></small></div><div class="p4fs" id="p4fs"></div>'
 f'<div class="p4card p4rows">{row("pa","पूरा दैनिक पंचांग","चौघड़िया · राहुकाल · अभिजित · PDF","muhurat/?tab=panchang")}</div></div>'
 f'<a class="p4cta" data-k="muhurat" href="muhurat/"><span class="ci">{I["mu"]}</span><span><b>शुभ मुहूर्त निकालें</b><small>विवाह · गृहप्रवेश · व्यापार · सभी संस्कार</small></span><span class="ar">{I["ch"]}</span></a>'
 '<div class="p4qa">'
 f'<a data-k="kundli" href="kundli/"><span class="qi">{I["ku"]}</span>कुंडली</a>'
 f'<a href="kundli/#milan"><span class="qi">{I["mi"]}</span>गुण मिलान</a>'
 f'<a data-k="namkaran" href="namkaran/"><span class="qi">{I["na"]}</span>नामकरण</a>'
 f'<a href="muhurat/#yajman"><span class="qi">{I["ya"]}</span>यजमान</a></div>'
 '<div class="p4sh"><h3>सेवाएँ</h3></div><div class="p4card p4rows">'
 + row('di', 'दिवस मुहूर्त', 'चौघड़िया · राहुकाल · होरा', 'granthalaya/din-muhurat/')
 + row('va', 'वास्तु विचार', 'नक्शा जाँच · PDF रिपोर्ट', 'granthalaya/vastu/')
 + row('se', 'निर्णय-सिन्धु खोज', 'व्रत-पर्व निर्णय · मुहूर्त · शास्त्र-प्रमाण', 'granthalaya/nirnay-sindhu/')
 + f'<a class="p4row" data-k="granth" href="granthalaya/"><span class="ri">{I["gr"]}</span><span class="rt"><b>ग्रंथालय <span class="lk">🔒 निजी</span></b><small>पूजा पद्धति · स्तोत्र · श्रीचक्र नित्यार्चन</small></span><span class="rc">{I["ch"]}</span></a>'
 '</div><button class="p4card p4pb" id="p4ob" aria-expanded="false"><span class="ri">📁</span><span class="rt"><b>अन्य ऐप व फ़ोल्डर</b><small id="p4os">वेबसाइट व अन्य लिंक · दबाकर खोलें</small></span><span class="rc p4chev">'+I['ch']+'</span></button></div>')
SIG = ('<div id="p4sig"><b>Niyati · Hindu Religious Work Services</b><p>॥ गुरुकृपा हि केवलम् ॥</p>'
 f'<a href="index.html">{I["web"]}वेबसाइट खोलें</a></div>')
NAV = ('<nav id="p4n">'
 f'<a class="on" href="#" data-a="top">{I["ho"]}होम</a>'
 f'<a data-k="muhurat" href="muhurat/">{I["mu"]}मुहूर्त</a>'
 f'<a href="#" data-a="pan">{I["pa"]}पंचांग</a>'
 f'<a href="muhurat/#yajman">{I["ya"]}यजमान</a>'
 f'<a data-k="granth" href="granthalaya/">{I["gr"]}ग्रंथालय</a></nav>')

CSS = '''<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Mukta:wght@400;500;600;700&family=Inter:wght@500;600;700&display=swap"><style id="p4css">
body.p4on{--bg:#f5f2ee;--sf:#fff;--sf2:#faf8f5;--ink:#17110f;--ink2:#665b54;--ink3:#9c9189;--hl:#ebe4db;--br2:#8e1d29;--gd:#b08236;--gdl:#ead09a;--tint:#f5eae8;--tab:rgba(255,255,255,.9);--sh:0 1px 2px rgba(23,17,15,.04),0 4px 14px rgba(23,17,15,.05)}
@media (prefers-color-scheme:dark){body.p4on{--bg:#0e0b0a;--sf:#181312;--sf2:#1f1918;--ink:#f3ede6;--ink2:#b0a49a;--ink3:#7a6f67;--hl:#2a2220;--br2:#e07a85;--gd:#d4a85a;--tint:#2a1a1a;--tab:rgba(24,19,18,.9);--sh:none}}
body.p4on{background:var(--bg)!important;color:var(--ink)}
body.p4on>.bg,body.p4on>video{display:none!important}
body.p4on #offpill{bottom:calc(82px + env(safe-area-inset-bottom))!important}
body.p4on #portal{padding:0 0 calc(96px + env(safe-area-inset-bottom))!important;max-width:620px;margin:0 auto;font-family:Mukta,system-ui,sans-serif}
body.p4on #portal>*{order:0!important}
body.p4on #portal>.top,body.p4on #portal>.gk,body.p4on #portal>.greet,body.p4on #portal .greet{display:none!important}
body.p4on #portal>.search{display:none!important;margin:12px 16px 0!important;background:var(--sf)!important;border:1px solid var(--hl)!important;border-radius:14px!important;color:var(--ink)!important}
body.p4on.p4srch #portal>.search{display:flex!important}
body.p4on #portal>.search input{color:var(--ink)!important}
#p4,#p4n,#p4sig,body.p4on #list{font-family:Mukta,system-ui,sans-serif}#p4oh{display:none!important}body.p4on #list .main:before,body.p4on #list .sec:before{font:600 17px Mukta,system-ui,sans-serif!important;color:var(--ink)!important;-webkit-text-fill-color:var(--ink)!important;background:none!important;opacity:1!important;letter-spacing:0!important}#p4 *,#p4n *,#p4sig b{font-family:inherit}#p4 .bar b{font-family:Inter,Poppins,system-ui,sans-serif!important}#p4 h1,#p4 h3,#p4 b{font-family:Mukta,system-ui,sans-serif}body.p4on #list .sec{font:600 17px Mukta,system-ui,sans-serif!important;color:var(--ink)!important;letter-spacing:0!important;margin:22px 4px 8px!important}#p4{color:var(--ink)}#p4 svg{display:block}#p4 a{text-decoration:none;color:inherit}#p4 button{font:inherit;color:inherit;border:0;background:none;cursor:pointer;-webkit-tap-highlight-color:transparent}
.p4hd{position:relative;overflow:hidden;background:linear-gradient(165deg,#8e1d29,#6b0f1a 55%,#3d0710);color:#fff;padding:calc(12px + env(safe-area-inset-top)) 20px 26px;border-radius:0 0 26px 26px}
.p4hd .pat{position:absolute;right:-70px;top:-60px;width:260px;height:260px;opacity:.11;color:#ead09a;pointer-events:none}
.p4hd .bar{position:relative;display:flex;align-items:center;gap:10px}.p4hd .bar img{width:30px;height:30px;border-radius:8px;background:#fff;padding:2px}.p4hd .bar b{font:600 15px Inter,Poppins,sans-serif;color:#fff}.p4hd .bar small{display:block;font:500 11px Mukta;color:#e8c9c9;margin-top:-2px}.p4hd .sp{flex:1}
#p4 .ib{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;background:rgba(255,255,255,.12);color:#fff}#p4 .ib svg{width:18px;height:18px}
.p4hd .me{position:relative;display:flex;align-items:center;gap:12px;margin-top:20px}.p4hd .av{width:48px;height:48px;border-radius:50%;overflow:hidden;box-shadow:0 0 0 2px rgba(234,208,154,.85);flex:none}.p4hd .av img{width:100%;height:100%;object-fit:cover;object-position:50% 8%;background:#f3e3c3}
.p4hd .me small{display:block;color:#e8c9c9;font-size:13.5px}.p4hd h1{font:600 20px/1.2 Mukta;color:#fff;margin:0}
.p4hd .gu{position:relative;display:inline-flex;align-items:center;gap:8px;margin-top:14px;padding:4px 12px 4px 4px;border-radius:999px;background:rgba(0,0,0,.18);border:1px solid rgba(234,208,154,.28);max-width:100%}.p4hd .gu img{width:24px;height:24px;border-radius:50%;object-fit:cover;object-position:50% 12%;background:#f3e3c3;flex:none}.p4hd .gu span{font:500 12px Mukta;color:#f3dfb6;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.p4hd .me{display:block!important;margin-top:18px!important}.p4hd .me small{font-size:14px}.p4hd h1{font-size:24px!important}
.p4hd{padding-bottom:64px!important}
.p4gs{position:relative;margin-top:-46px!important;padding:16px}
.p4gs .gp{display:flex;align-items:center;gap:14px}
.p4gs .ph{width:62px;height:62px;border-radius:50%;padding:2px;background:linear-gradient(140deg,#e9cf98,#b08236 60%,#ead09a);flex:none;box-shadow:0 4px 12px rgba(107,15,26,.15)}
.p4gs .ph.g{width:74px;height:74px;padding:3px}
.p4gs .ph img{width:100%;height:100%;border-radius:50%;object-fit:cover;display:block;border:2px solid var(--sf)}
.p4gs small{display:block;font:600 11.5px Mukta;letter-spacing:.06em;color:var(--gd)}
.p4gs b{display:block;font:600 16.5px/1.25 Mukta;color:var(--ink)}.p4gs .a b{font-size:15.5px}
.p4gs em{display:block;font-style:normal;font-family:"Tiro Devanagari Sanskrit","Tiro Devanagari Hindi",serif;font-size:13px;color:var(--br2);margin-top:1px}.p4gs .a em{font-family:Mukta,sans-serif;color:var(--ink2);font-size:12.5px}
.p4gs .sep{display:flex;align-items:center;gap:10px;margin:10px 0 10px 36px;color:var(--ink3);font:500 11.5px Mukta}.p4gs .sep:before{content:"";width:2px;height:16px;background:linear-gradient(var(--gdl),var(--gd));border-radius:2px;margin-right:16px}.p4gs .sep:after{content:"";flex:1;height:1px;background:var(--hl)}
body.p4on:not(.p4open):not(.p4srch) #list{display:none!important}
body.p4on:not(.p4srch) #list .main.p4emp{display:none!important}#p4ob{margin-top:22px!important}#p4ob .ri{font-size:18px}
.p4card{display:block;background:var(--sf);border-radius:18px;box-shadow:var(--sh);margin:12px 16px 0;overflow:hidden}
#p4 .p4pb{display:flex;align-items:center;gap:13px;width:calc(100% - 32px);text-align:left;padding:12px 14px;margin-top:14px}
.p4chev{transition:transform .2s}#p4pb[aria-expanded=true] .p4chev{transform:rotate(90deg)}
#p4 .ri{width:36px;height:36px;border-radius:10px;background:var(--tint);color:var(--br2);display:grid;place-items:center;flex:none}#p4 .ri svg{width:20px;height:20px}
#p4 .rt{flex:1;min-width:0}#p4 .rt b{display:block;font:600 15.5px/1.25 Mukta;color:var(--ink)}#p4 .rt small{display:block;color:var(--ink2);font-size:12.5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#p4 .rc{width:16px;color:var(--ink3);flex:none}#p4 .rc svg{width:16px;height:16px}
#p4sk .hero{margin:0!important;display:block!important}#p4sk .pskp{background:none!important;border:0!important;box-shadow:none!important;padding:0!important;margin:0!important}#p4sk .pskp h3{display:none}#p4sk .skw{margin:12px 16px 0!important;max-width:none}
.p4sh{display:flex;align-items:baseline;justify-content:space-between;margin:22px 20px 8px}.p4sh h3{font:600 17px Mukta;color:var(--ink);margin:0}.p4sh small{font-size:11.5px;color:var(--ink3)}
.p4fs{display:flex;gap:10px;overflow-x:auto;padding:0 16px 4px;scrollbar-width:none}.p4fs::-webkit-scrollbar{display:none}
.p4f{flex:none;width:156px;background:var(--sf);border-radius:16px;padding:12px;box-shadow:var(--sh);display:flex;gap:10px;align-items:center}
.p4f .d{width:46px;flex:none;text-align:center;border-radius:11px;background:var(--tint);padding:5px 0}.p4f .d b{display:block;font:700 18px/1.1 Inter,Poppins,sans-serif;color:var(--br2)}.p4f .d small{font:600 10.5px Mukta;color:var(--ink2)}
.p4f .t b{display:block;font:600 14px/1.2 Mukta;color:var(--ink)}.p4f .t small{font-size:11.5px;color:var(--ink3)}
.p4cta{display:flex;align-items:center;gap:14px;margin:14px 16px 0;padding:15px 16px;border-radius:18px;background:linear-gradient(135deg,#8e1d29,#6b0f1a);color:#fff!important;box-shadow:0 8px 20px rgba(107,15,26,.22)}
.p4cta .ci{width:42px;height:42px;border-radius:12px;background:rgba(255,255,255,.12);display:grid;place-items:center;color:#ead09a;flex:none}.p4cta .ci svg{width:23px;height:23px}.p4cta b{display:block;font:600 16.5px Mukta}.p4cta small{color:#e8c9c9;font-size:12.5px}.p4cta .ar{margin-left:auto;width:20px;color:#ead09a}
.p4qa{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:10px 16px 0}
.p4qa a{background:var(--sf);border-radius:16px;padding:12px 4px 10px;text-align:center;font:600 12.5px/1.2 Mukta;box-shadow:var(--sh);color:var(--ink)!important}.p4qa .qi{width:36px;height:36px;margin:0 auto 6px;border-radius:10px;background:var(--tint);color:var(--br2);display:grid;place-items:center}.p4qa .qi svg{width:20px;height:20px}
.p4row{display:flex;align-items:center;gap:13px;padding:11px 14px;position:relative}.p4row+.p4row:before{content:"";position:absolute;left:63px;right:0;top:0;height:1px;background:var(--hl)}
#p4 .lk{font:600 10.5px Mukta;color:var(--ink2);border:1px solid var(--hl);border-radius:6px;padding:0 6px;margin-left:6px;vertical-align:2px}
body.p4on #list{margin:0 16px;display:block!important}body.p4on #list>*{order:0!important;margin-left:0!important;margin-right:0!important}
body.p4on #list .main .p4cov{display:none!important}body.p4on.p4srch #list .main .p4cov{display:flex!important}
body.p4on #list .tile,body.p4on #list .folder,body.p4on #list .lnk{background:var(--sf)!important;border:0!important;box-shadow:var(--sh)!important;color:var(--ink)!important;border-radius:16px!important}
body.p4on #list b{color:var(--ink)!important}body.p4on #list small,body.p4on #list .tile span span{color:var(--ink2)!important}
body.p4on #list .main{display:grid!important;grid-template-columns:1fr 1fr!important;gap:10px!important}body.p4on #list .tile{display:flex!important;flex-direction:row!important;align-items:center!important;gap:10px!important;text-align:left!important;padding:12px!important;min-height:0!important}
body.p4on #list .tile .ic{width:36px!important;height:36px!important;font-size:20px!important;border-radius:10px!important;background:var(--tint)!important;box-shadow:none!important;border:0!important;margin:0!important;display:grid!important;place-items:center}
body.p4on #portal .foot,body.p4on #empty{color:var(--ink3)!important}
#p4sig{text-align:center;margin:26px 20px 8px;color:var(--ink3);font-size:12px}#p4sig b{display:block;color:var(--ink2);font-weight:600;font-size:13px}#p4sig p{font-family:"Tiro Devanagari Sanskrit",serif;color:var(--gd);font-size:13px;margin:2px 0 10px}
#p4sig a{display:inline-flex;align-items:center;gap:6px;font:600 13px Mukta;color:var(--br2);text-decoration:none}#p4sig svg{width:16px;height:16px}
#p4n{position:fixed;left:0;right:0;bottom:0;z-index:60;padding:6px 6px env(safe-area-inset-bottom);background:var(--tab);backdrop-filter:saturate(180%) blur(20px);-webkit-backdrop-filter:saturate(180%) blur(20px);border-top:1px solid var(--hl);display:none}
body.p4on #p4n{display:flex}
#p4n a{flex:1;display:flex;flex-direction:column;align-items:center;gap:2px;padding:4px 0 10px;font:500 10.5px Mukta;color:var(--ink3);text-decoration:none}#p4n svg{width:24px;height:24px}#p4n a.on{color:var(--br2)}
</style>'''

JS = '''<script id="p4js">(function(){
var HTML=''' + json.dumps(HTML, ensure_ascii=False) + ''',SIG=''' + json.dumps(SIG, ensure_ascii=False) + ''',NAV=''' + json.dumps(NAV, ensure_ascii=False) + ''',FEST=''' + json.dumps(fest, ensure_ascii=False) + ''';
var MO=['जन','फ़र','मार्च','अप्रै','मई','जून','जुला','अग','सित','अक्टू','नव','दिस'],WD=['रवि','सोम','मंगल','बुध','गुरु','शुक्र','शनि'];
function q(s){return document.querySelector(s)}
function greet(){var h=new Date().getHours(),g=h<12?'सुप्रभात':h<17?'नमस्कार':h<21?'शुभ सन्ध्या':'शुभ रात्रि';var e=q('#p4gr');if(e)e.textContent=g+' 🙏'}
function loc(){try{return localStorage.getItem('skp_loc')==='in'?'in':'uk'}catch(e){return 'uk'}}
function fest(){var b=q('#p4fs');if(!b)return;var L=loc(),now=new Date(),t=now.getFullYear()*10000+(now.getMonth()+1)*100+now.getDate(),a=(FEST[L]||[]).filter(function(x){return +x[0]>=t}).slice(0,6);
 b.innerHTML=a.map(function(x){var y=+x[0].slice(0,4),m=+x[0].slice(4,6),d=+x[0].slice(6),w=new Date(y,m-1,d).getDay();return '<div class="p4f"><div class="d"><b>'+(d<10?'0':'')+d+'</b><small>'+MO[m-1]+' · '+WD[w]+'</small></div><div class="t"><b>'+x[1].split(' · ')[0]+'</b><small>'+(x[1].split(' · ')[1]?x[1].split(' · ')[1]+' पक्ष':'')+'</small></div></div>'}).join('');
 var fl=q('#p4fl');if(fl)fl.textContent=(L==='in'?'भारत':'UK')+' · उदय तिथि अनुसार'}
function summ(){var k=q('#p4sk .sk-d'),e=q('#p4ps');if(!k||!e)return;var x=(k.textContent||'').replace(/^\\s*\\d{1,2}-\\d{1,2}-\\d{4}\\s*/,'').trim();if(x)e.textContent=x+' · '+(loc()==='in'?'भारत':'UK')}
function cover(){var K={kundli:/(^|\\/)kundli\\/?$/,muhurat:/(^|\\/)muhurat\\/?$/,namkaran:/(^|\\/)namkaran\\/?$/,granth:/(^|\\/)granthalaya\\/?$/};
 var seen={};document.querySelectorAll('#list .main a.tile').forEach(function(a){var h=(a.getAttribute('href')||'').replace(/^https?:\\/\\/[^\\/]+\\//,'').replace(/[?#].*$/,'');
  var cov=/(^|\\/)(kundli|muhurat|namkaran|granthalaya|granthalaya\\/vastu|granthalaya\\/din-muhurat)\\/?$/.test(h);a.classList.toggle('p4cov',cov);
  for(var k in K)if(K[k].test(h)&&!seen[k]){seen[k]=1;document.querySelectorAll('#p4 [data-k='+k+'],#p4n [data-k='+k+']').forEach(function(x){x.setAttribute('href',a.getAttribute('href'))})}});
 var vis=[].some.call(document.querySelectorAll('#list .main a.tile'),function(a){return !a.classList.contains('p4cov')})||document.querySelector('#list .folder,#list .lnk,#list details');
 var n=[].filter.call(document.querySelectorAll('#list .main a.tile'),function(a){return !a.classList.contains('p4cov')}).length+document.querySelectorAll('#list .folder').length,os=q('#p4os'),obb=q('#p4ob');if(os)os.textContent=n+' आइटम · दबाकर खोलें';if(obb)obb.style.display=n?'':'none';
 var mh=q('#list .main');if(mh){var any=[].some.call(mh.querySelectorAll('a.tile'),function(a){return !a.classList.contains('p4cov')});mh.classList.toggle('p4emp',!any)}}
function setup(){var P=q('#portal');if(!P||q('#p4'))return;
 var t=document.createElement('div');t.innerHTML=HTML;var b=t.firstChild;P.insertBefore(b,P.firstChild);
 var hero=q('#portal>.hero');if(hero){q('#p4sk').appendChild(hero);var k=hero.querySelector('.skw');if(k)k.classList.add('auto')}
 var s=q('#portal>.search'),L=q('#list');if(L)b.insertAdjacentElement('afterend',L);if(s)b.insertAdjacentElement('afterend',s);
 var f=q('#portal>.foot');t.innerHTML=SIG;(f||P.lastChild).insertAdjacentElement(f?'beforebegin':'afterend',t.firstChild);
 t.innerHTML=NAV;document.body.appendChild(t.firstChild);
 var pb=q('#p4pb'),pp=q('#p4pp');function op(v){pp.hidden=!v;var h3=q('#p4sk .pskp h3');if(v&&h3&&h3.getAttribute('aria-expanded')!=='true')h3.click();pb.setAttribute('aria-expanded',v?'true':'false');if(v){summ();fest()}}
 pb.onclick=function(){op(pp.hidden)};
 var ob=q('#p4ob');ob.onclick=function(){var v=document.body.classList.toggle('p4open');ob.setAttribute('aria-expanded',v?'true':'false');if(v){var L2=q('#list');if(L2)setTimeout(function(){ob.scrollIntoView({behavior:'smooth',block:'start'})},50)}};
 q('#p4l').onclick=function(){var o=q('#out');if(o)o.click()};
 q('#p4s').onclick=function(){var on=document.body.classList.toggle('p4srch');cover();if(on){var i=q('#q');if(i){i.focus();i.scrollIntoView({block:'center'})}}};
 q('#p4n [data-a=top]').onclick=function(e){e.preventDefault();scrollTo({top:0,behavior:'smooth'})};
 q('#p4n [data-a=pan]').onclick=function(e){e.preventDefault();op(true);pb.scrollIntoView({behavior:'smooth',block:'start'})};
 document.addEventListener('click',function(e){if(e.target.closest&&e.target.closest('.skw .sk-tg button'))setTimeout(function(){summ();fest()},60)});
 var sync=function(){var on=P.style.display==='block'||getComputedStyle(P).display!=='none'&&!!P.offsetParent;document.body.classList.toggle('p4on',on);if(on){greet();summ();cover()}};
 sync();new MutationObserver(sync).observe(P,{attributes:true,attributeFilter:['style','hidden','class']});
 if(L)new MutationObserver(cover).observe(L,{childList:true,subtree:true});
 setInterval(function(){greet();summ()},60000)}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',setup);else setup()})();</script>'''
s = s.replace('</head>', '<!--p4-->' + CSS + '<!--/p4-->\n</head>', 1)
s = s.replace('</body>', '<!--p4-->' + JS + '<!--/p4-->\n</body>', 1)
open(p, 'w', encoding='utf-8').write(s)

# मुहूर्त पेज: ?tab=panchang से सीधे दैनिक पंचांग, #yajman से यजमान-डिब्बा (portal3 वाला, idempotent)
p = f'{G}/muhurat/muhurat.js'; m = open(p, encoding='utf-8').read()
m = re.sub(r'\n  /\*p3tab\*/.*?/\*/p3tab\*/', '', m, flags=re.S)
A = 'function showTab(id)'
assert m.count(A) == 1
i = m.index(A); j = m.index('\n  }', i) + 4
m = m[:j] + '\n  /*p3tab*/ if (/[?&]tab=panchang/.test(location.search)) setTimeout(() => showTab("tabPanchang"), 0); if (location.hash === "#yajman") setTimeout(() => { const y = document.getElementById("yfIn"); if (y) y.scrollIntoView({ block: "start" }); }, 400); /*/p3tab*/' + m[j:]
open(p, 'w', encoding='utf-8').write(m)
print('portal4 ok', {k: len(v) for k, v in fest.items()})
