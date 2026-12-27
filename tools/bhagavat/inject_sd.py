# श्रीधरी टीका को ताले वाले भागवत पेज (granthalaya/shrimad-bhagavat) में जोड़ना — बार-बार चलाने पर सुरक्षित
import sys, os, json, re
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from sd_data import SD
# अंतिम डेटा (सभी प्रतियों से मिलाकर) हो तो वही — sd_final.json
FJ = os.path.join(H, 'sd_final.json')
if os.path.exists(FJ): SD = json.load(open(FJ, encoding='utf-8'))
G = sys.argv[1]
P = f'{G}/granthalaya/shrimad-bhagavat/index.html'
s = open(P, encoding='utf-8').read()
CSS = ('<style id="sdCss">.sdt{margin:-8px 0 18px 14px;padding:12px 16px 10px;border-radius:0 12px 12px 0;background:light-dark(#f4f8ff,#16233a);'
       'border-left:5px solid #2c5aa0;white-space:normal;text-align:left}.sdt .tg{display:block;font:700 13px/1.4 "Noto Serif Devanagari",serif;color:light-dark(#1d4580,#9cc0ff);margin-bottom:6px}'
       '.sdt .sk{font:18px/1.9 "Tiro Devanagari Sanskrit",serif;color:light-dark(#3a1d12,#ffe9c9);margin:0 0 10px;text-align:left}'
       '.sdt .ha{font:17px/1.8 "Noto Serif Devanagari",serif;color:var(--ink);margin:0 0 6px;text-align:left}'
       '.sdt .cr{display:block;font-size:11.5px;color:light-dark(#6b7280,#9aa3b2)}</style>')
JS = ('<script id="sdData">window.SD=' + json.dumps(SD, ensure_ascii=False) + ';'
      'function sdBox(r){var D="०१२३४५६७८९",m=(r||"").match(/^श्रीमद्भागवत ([०-९.]+)$/);if(!m)return "";'
      'var k=m[1].replace(/[०-९]/g,function(c){return D.indexOf(c)}),x=window.SD[k];if(!x)return "";'
      'var e=function(t){return String(t).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;"}[c]})};'
      'var ed={bm:"भावप्रकाशिका-सहित संस्करण",ns40:"निर्णयसागर, बम्बई 1940",ns50:"निर्णयसागर, बम्बई 1950",pp19:"पण्डित पुस्तकालय, काशी 2019",kashi:"पण्डित पुस्तकालय, काशी (पं. रामतेज शास्त्री)"};'
      'if(x.none)return \'<div class="sdt"><span class="tg">📜 श्रीधरी टीका (भावार्थदीपिका)</span><p class="ha">इस श्लोक पर श्रीधर स्वामी ने अलग से टीका नहीं लिखी है — श्लोक का अर्थ स्पष्ट होने से पुस्तक में “भावार्थ दीपिका — नहीं है” छपा है।</p><span class="cr">— प्रमाण: श्रीमद्भागवत, श्रीधरी टीका एवं भावप्रकाशिका हिन्दी व्याख्या सहित</span></div>\';'
      'var g=(x.rng&&x.rng[0]!==x.rng[1])?\'<span class="cr">(श्लोक \'+x.rng[0]+\'–\'+x.rng[1]+\' की संयुक्त टीका)</span>\':"";if(x.bn)g+=\'<span class="cr">(श्रीधरी-संस्करणों में यह श्लोक-संख्या \'+x.bn+\' पर है)</span>\';if(x.intro)g+=\'<span class="cr">(अध्याय-आरम्भ की सार-कारिका सहित)</span>\';'
      'return \'<div class="sdt"><span class="tg">📜 श्रीधरी टीका (भावार्थदीपिका) — मूल संस्कृत</span>\'+g+\'<p class="sk">\'+e(x.s)+\'</p>\'+(x.a?\'<span class="tg">\'+(x.ah?"टीका का हिन्दी अर्थ — भावप्रकाशिका (पं. शिवप्रसाद द्विवेदी)":"टीका का भावार्थ (हिन्दी)")+\'</span><p class="ha">\'+e(x.a)+\'</p>\':"")+\'<span class="cr">— श्रीधर स्वामी · पाठ: \'+(ed[x.src]||ed.kashi)+\' · अपठित अंश “…”</span></div>\'}</script>')
s = re.sub(r'<style id="sdCss">.*?</style>', '', s, flags=re.S)
s = re.sub(r'<script id="sdData">.*?</script>', '', s, flags=re.S)
s = s.replace('</head>', CSS + JS + '</head>', 1)
if 'function blk0(b){' not in s:
    assert s.count('function blk(b){') == 1
    s = s.replace('function blk(b){', "function blk(b){return blk0(b)+((b.k==='sh'||b.k==='ad')&&b.r&&window.sdBox?sdBox(b.r):'')}\nfunction blk0(b){", 1)
BIG = ('<style id="bigShlok">.shlok{font-size:clamp(22px,6.2vw,30px)!important;line-height:1.8!important}'
       '.shlok .vl{padding:3px 0;font-weight:500}'
       'blockquote.shlok .vl:nth-of-type(3n+2){color:light-dark(#8e1d12,#ffb38a)!important}blockquote.shlok .vl:nth-of-type(3n){color:light-dark(#0d47a1,#9cc8ff)!important}blockquote.shlok .vl:nth-of-type(3n+1){color:light-dark(#1b5e20,#a5e3a0)!important}'
       'blockquote.shlok .vl.solo{color:var(--muted)!important}.shlok .tag{font-size:15px!important}.shlok cite{font-size:14px!important}.shlok .bhav{font-size:18px!important}.shlok .copy{font-size:12px!important}</style>')
s = re.sub(r'<style id="bigShlok">.*?</style>', '', s, flags=re.S)
s = s.replace('</head>', BIG + '</head>', 1)

# शब्दार्थ (पदच्छेद सहित) — shabd/b*.txt से
import glob
SH = {}
for f in sorted(glob.glob(os.path.join(H, 'shabd', 'b*.txt'))):
    for l in open(f, encoding='utf-8'):
        l = l.strip()
        if l and '|' in l:
            k, v = l.split('|', 1); SH[k] = [p.split('=', 1) for p in v.split('; ') if '=' in p]
SHJS = ('<style id="shCss">.shb{margin:-6px 0 14px 14px;padding:10px 14px;border-radius:0 12px 12px 0;background:light-dark(#fff8ec,#2a2014);border-left:5px solid #c77700;text-align:left}'
        '.shb .tg{display:block;font:700 13px/1.4 "Noto Serif Devanagari",serif;color:light-dark(#8a4b00,#ffc870);margin-bottom:6px}'
        '.shb .pw{display:inline-block;margin:0 14px 6px 0;font:17px/1.7 "Noto Serif Devanagari",serif;color:var(--ink)}'
        '.shb .pw b{font-family:"Tiro Devanagari Sanskrit",serif;color:light-dark(#8e1d12,#ffb38a);font-weight:600}'
        '.shb .cr{display:block;font-size:11.5px;color:light-dark(#6b7280,#9aa3b2)}</style>'
        '<script id="shData">window.SH=' + json.dumps(SH, ensure_ascii=False) + ';'
        'function shBox(r){var D="०१२३४५६७८९",m=(r||"").match(/^श्रीमद्भागवत ([०-९.]+)$/);if(!m)return "";'
        'var k=m[1].replace(/[०-९]/g,function(c){return D.indexOf(c)}),x=window.SH[k];if(!x)return "";'
        'var e=function(t){return String(t).replace(/[&<>]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;"}[c]})};'
        'return \'<div class="shb"><span class="tg">📖 शब्दार्थ (संस्कृत पद — हिन्दी अर्थ)</span>\'+x.map(function(p){return \'<span class="pw"><b>\'+e(p[0])+\'</b> = \'+e(p[1])+\'</span>\'}).join("")+\'<span class="cr">— पदच्छेद व अन्वय श्रीधरी टीका (भावार्थदीपिका) के अनुसार; शब्दों के अर्थ संस्कृत कोश-प्रमाण से</span></div>\'}</script>')
s = re.sub(r'<style id="shCss">.*?</style>', '', s, flags=re.S)
s = re.sub(r'<script id="shData">.*?</script>', '', s, flags=re.S)
s = s.replace('</head>', SHJS + '</head>', 1)
s = s.replace("window.sdBox?sdBox(b.r):'')}", "window.sdBox?(window.shBox?shBox(b.r):'')+sdBox(b.r):'')}")
open(P, 'w', encoding='utf-8').write(s)
print('SD injected', len(SD), 'SH', len(SH))
