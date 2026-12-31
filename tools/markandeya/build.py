#!/usr/bin/env python3
"""ग्रंथालय → श्रीमार्कण्डेयमहापुराण (भाषाटीका सहित) — मूल पोथी के पृष्ठ-चित्र + पुस्तक की अपनी अध्याय-सूची।
स्रोत: श्रीवेङ्कटेश्वर स्टीम प्रेस, मुंबई; संस्कृत मूल + पं. कन्हैयालाल मिश्र (मुरादाबाद) कृत भाषाटीका (सं. 1958 पूर्ण)।
archive.org: ujxz_markandeya-purana-bhasha-tika-jwala-prasad-mishra-by-vyasa-sanskrit-and-hin (720 स्कैन)।
कोई शब्द अपनी ओर से नहीं; केवल पुस्तक के पृष्ठ व पुस्तक की अनुक्रमणिका।
Usage: build.py <gh-pages worktree> [scan-dir]   (idempotent; scan-dir हो तो चित्र बनाता है, पहले से बने हों तो छोड़ता है)"""
import sys, os, re, html
G = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from index import IDX
OUT = f'{G}/granthalaya/markandeya-puran'; os.makedirs(f'{OUT}/p', exist_ok=True)
PAGES = list(range(10, 710))          # 0010 भूमिका … 0709 अन्तिम पृष्ठ (आवरण/विज्ञापन छोड़े)
GAP_AFTER = 218                       # पत्र 102 (दोनों ओर) स्कैन में नहीं है
SRC = sys.argv[2] if len(sys.argv) > 2 else ''
if SRC and os.path.isdir(SRC):
    from PIL import Image, ImageOps
    for n in PAGES:
        o = f'{OUT}/p/{n:04d}.webp'
        if os.path.exists(o): continue
        im = Image.open(f'{SRC}/{n:04d}.jpg').convert('L')
        im = im.resize((1300, round(im.height * 1300 / im.width)), Image.LANCZOS)
        ImageOps.autocontrast(im, cutoff=1).save(o, 'WEBP', quality=36, method=6)
miss = [n for n in PAGES if not os.path.exists(f'{OUT}/p/{n:04d}.webp')]
assert not miss, f'चित्र नहीं मिले: {miss[:5]}… (scan-dir दें)'

def label(n):
    if n < 16: return 'भूमिका · अनुक्रमणिका'
    if n == 16: return 'पत्र १ · आरम्भ'
    if n <= GAP_AFTER: p, side = ((n - 15) // 2, 'अग्र') if n % 2 else ((n - 16) // 2, 'पृष्ठ')
    else: p, side = ((n - 13) // 2, 'अग्र') if n % 2 else ((n - 14) // 2, 'पृष्ठ')
    return f'पत्र {p} · {side}'
def target(p):  # अनुक्रमणिका का पत्र → उससे ठीक पहले वाला पृष्ठ-चित्र (अध्याय का आरम्भ अवश्य दिखे)
    q = p - 1
    n = 2 * q + 16 if q <= 101 else 2 * q + 14
    return 16 if p <= 1 else n
DV = str.maketrans('0123456789', '०१२३४५६७८९')

rows = ''.join(f'<a class="ar" href="#p{target(p)}" data-q="{a} {html.escape(t)}"><b>{str(a).translate(DV)}</b><span>{html.escape(t)}</span><i>पत्र {str(p).translate(DV)}</i></a>' for a, t, p in IDX)
pages = ''
for n in PAGES:
    pages += f'<figure id="p{n}"><img loading="lazy" decoding="async" src="p/{n:04d}.webp" alt="{label(n)}" width="1300" height="600"><figcaption>{label(n)}</figcaption></figure>'
    if n == GAP_AFTER:
        pages += ('<div class="gap" id="gap102"><b>पत्र १०२ (दोनों पृष्ठ) — मूल स्कैन में उपलब्ध नहीं</b>'
                  '<span>अध्याय २७ (नित्य नैमित्तिकादि श्राद्धकल्प) के श्लोक लगभग ७ से २४ इसी पत्र पर हैं। '
                  'प्रमाणित प्रति न मिलने तक यहाँ अपनी ओर से कुछ नहीं लिखा गया है।</span></div>')

src = open(f'{G}/granthalaya/nitya-tarpan-vidhi/index.html', encoding='utf-8').read()
hlock = re.search(r'<script>try\{if\(localStorage\.getItem\("niyati-acharya"\).*?</script>', src, re.S).group(0)
hstyle = re.search(r'<style>html\.nlock.*?</style>', src, re.S).group(0) + re.search(r'<!--nb-->.*?<!--/nb-->', src, re.S).group(0)
b0 = src.index('<body>') + 6; lk = src.index('document.getElementById("nLockF")', b0)
block = src[b0:src.index('</script>', lk) + 9].replace('<h1>ग्रंथालय · Granthalaya</h1>', '<h1>मार्कण्डेय पुराण</h1>', 1)

CSS = """
:root{--mr:#5c0f12;--gd:#c9a25a;--bg:#fbf5ea;--ink:#2d1a0e}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--ink);font-family:'Tiro Devanagari Hindi','Rasa',serif}
.top{position:sticky;top:0;z-index:20;background:linear-gradient(135deg,#7a141b,#3f0812);color:#f6e3b4;padding:10px 14px calc(10px);display:flex;align-items:center;gap:10px;box-shadow:0 2px 10px rgba(0,0,0,.25)}
.top a.bk{color:#f1cf73;font-size:24px;text-decoration:none;padding:4px 6px;line-height:1}
.top h1{margin:0;font-size:clamp(1.05rem,4.6vw,1.4rem);font-weight:600;line-height:1.2}.top h1 small{display:block;font-size:.72em;color:#e8c478;font-weight:400}
.top .tb{all:unset;margin-left:auto;cursor:pointer;background:#f1cf73;color:#3f0812;border-radius:20px;padding:7px 13px;font:600 14px 'Tiro Devanagari Hindi',serif}
.wrap{max-width:1100px;margin:0 auto;padding:14px}
.intro{background:#fff;border:1px solid #e6cf9c;border-radius:16px;padding:16px 18px;margin:6px 0 14px;line-height:1.7}
.intro h2{margin:0 0 6px;color:var(--mr);font-size:clamp(1.2rem,5vw,1.6rem);text-align:center}
.intro .sk{text-align:center;font-family:'Tiro Devanagari Sanskrit',serif;color:#7a141b;font-size:1.05rem;margin:4px 0 10px}
.intro p{margin:6px 0;font-size:.98rem}.intro .nt{background:#fff4e2;border-left:4px solid #c9a25a;padding:8px 12px;border-radius:8px;font-size:.93rem}
#idx{background:#fff;border:1px solid #e6cf9c;border-radius:16px;padding:12px;margin-bottom:18px}
#idx summary{cursor:pointer;font-size:1.15rem;color:var(--mr);font-weight:600;padding:4px 2px}
#q{width:100%;margin:10px 0;padding:11px 14px;border:1px solid #d9bf86;border-radius:12px;font:inherit;font-size:16px;background:#fffdf8}
.ar{display:grid;grid-template-columns:44px 1fr auto;gap:10px;align-items:center;padding:9px 6px;border-top:1px dashed #ead8b4;color:inherit;text-decoration:none}
.ar b{display:grid;place-items:center;width:38px;height:38px;border-radius:50%;background:var(--mr);color:#f6e3b4;font-size:.95rem}
.ar span{font-size:1rem;line-height:1.45}.ar i{font-style:normal;font-size:.85rem;color:#8a6a3c;white-space:nowrap}.ar.hid{display:none}
figure{margin:0 0 14px;background:#fff;border:1px solid #e6cf9c;border-radius:10px;overflow:hidden;scroll-margin-top:70px}
figure img{display:block;width:100%;height:auto;background:#f3ead8}
figcaption{font-size:.82rem;color:#7b6248;padding:5px 10px;border-top:1px solid #f0e2c4;text-align:right}
.gap{margin:0 0 14px;padding:16px;border:2px dashed #c9a25a;border-radius:10px;background:#fff8ea;text-align:center;line-height:1.6}.gap b{display:block;color:#8e1b22}
.fab{all:unset;position:fixed;left:14px;bottom:calc(14px + env(safe-area-inset-bottom));z-index:30;cursor:pointer;background:#3f0812;color:#f1cf73;border:1px solid #d4a437;border-radius:30px;padding:9px 15px;font:600 14px 'Tiro Devanagari Hindi',serif;box-shadow:0 6px 16px rgba(0,0,0,.3);position:fixed}
@media (prefers-color-scheme:dark){.intro h2,.intro .sk,#idx summary{color:#f1cf73}body{background:#1b1210;color:#efe3cf}.intro,#idx,figure{background:#261a16;border-color:#5a4426}.intro .nt{background:#33241a}#q{background:#1b1210;color:#efe3cf;border-color:#5a4426}figcaption{color:#c7ab84;border-color:#3d2c1c}.ar{border-color:#3d2c1c}.ar i{color:#c7ab84}.gap{background:#2a1d14}figure img{background:#f3ead8}}
"""
JS = """<script>(function(){var q=document.getElementById('q'),rs=[].slice.call(document.querySelectorAll('.ar'));
q.addEventListener('input',function(){var v=q.value.trim();rs.forEach(function(r){r.classList.toggle('hid',v&&r.dataset.q.indexOf(v)<0&&r.querySelector('b').textContent!==v)})});
rs.forEach(function(r){r.addEventListener('click',function(){document.getElementById('idx').open=false})});
document.getElementById('fab').onclick=function(){var d=document.getElementById('idx');d.open=true;d.scrollIntoView({behavior:'smooth'})};
document.getElementById('tb').onclick=document.getElementById('fab').onclick;})();</script>"""

page = f"""<!DOCTYPE html><html lang="hi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<title>श्रीमार्कण्डेयमहापुराण · भाषाटीका सहित</title>
{hlock}
{hstyle}
<link rel="icon" href="../../images/favicon.png" type="image/png">
<style>{CSS}</style></head><body>
{block}
<header class="top"><a class="bk" href="../" aria-label="ग्रंथालय">←</a><h1>श्रीमार्कण्डेयमहापुराण<small>संस्कृत मूल · भाषाटीका सहित · १३४ अध्याय</small></h1><button class="tb" id="tb">अध्याय</button></header>
<main class="wrap">
<section class="intro"><h2>श्रीमार्कण्डेयमहापुराणम्</h2><div class="sk">॥ श्रीगणेशाय नमः ॥ ॥ अथ मार्कण्डेयपुराणभाषाटीकाप्रारंभः ॥</div>
<p><b>मूल पोथी:</b> श्रीवेङ्कटेश्वर (स्टीम्) मुद्रणालय, मुंबई — खेमराज श्रीकृष्णदास द्वारा प्रकाशित। संस्कृत मूल श्लोक एवं <b>पं. कन्हैयालाल मिश्र</b> (मुरादाबाद) कृत भाषाटीका; टीका की पूर्णता संवत् १९५८ (पुष्पिका: “सम्वत वसु शर अंक विधु”)।</p>
<p>नीचे पुस्तक के <b>मूल पृष्ठ अक्षरशः</b> (स्कैन) हैं — हर पृष्ठ पर ऊपर संस्कृत श्लोक और उनके नीचे-ऊपर भाषाटीका। अध्याय-सूची पुस्तक की अपनी “विषयानुक्रमणिका” से ज्यों-की-त्यों ली गई है; अध्याय दबाते ही उस पृष्ठ पर पहुँचेंगे।</p>
<p class="nt">स्कैन में केवल <b>पत्र १०२</b> (अध्याय २७ का मध्य भाग) उपलब्ध नहीं है — वहाँ सूचना दी गई है। बाकी पत्र १ से ३४८ तक सब क्रम से पूरे हैं। चित्र बड़ा करने के लिए दो उँगलियों से ज़ूम करें।</p></section>
<details id="idx" open><summary>अध्याय-सूची (विषयानुक्रमणिका) · १३४ अध्याय</summary><input id="q" type="search" placeholder="अध्याय खोजें — जैसे: मदालसा, देवीमाहात्म्य, ८५"><div>{rows}</div></details>
{pages}
</main><button class="fab" id="fab">☰ अध्याय</button>
{JS}
</body></html>"""
open(f'{OUT}/index.html', 'w', encoding='utf-8').write(page)

# ग्रंथालय कार्ड — शास्त्र विभाग (deity_folders इसे देवी फ़ोल्डर में रखेगा)
P = f'{G}/granthalaya/index.html'; s = open(P, encoding='utf-8').read()
CARD = ('<a class="bk" href="markandeya-puran/"><span class="i"></span><span><b>श्रीमार्कण्डेयमहापुराण — भाषाटीका सहित</b>'
        '<small>संस्कृत मूल · पं. कन्हैयालाल मिश्र कृत भाषाटीका · श्रीवेङ्कटेश्वर प्रेस · १३४ अध्याय · मूल पोथी के पृष्ठ (देवीमाहात्म्य सहित)</small>'
        '<span class="tg">मूल पोथी</span><span class="tg">१३४ अध्याय</span></span></a>')
s = re.sub(r'<a class="bk" href="markandeya-puran/">.*?</a>', '', s, flags=re.S)
m = re.search(r'<a class="bk" href="devi-bhagavat/">.*?</a>', s, re.S)
assert m, 'devi-bhagavat कार्ड नहीं मिला'
s = s[:m.end()] + CARD + s[m.end():]
open(P, 'w', encoding='utf-8').write(s)
print('markandeya: pages', len(PAGES), '· adhyay', len(IDX), '· KB', os.path.getsize(f'{OUT}/index.html') // 1024)
