# श्रीधरी टीका को ताले वाले भागवत पेज (granthalaya/shrimad-bhagavat) में जोड़ना — बार-बार चलाने पर सुरक्षित
import sys, os, json, re
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from sd_data import SD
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
      'return \'<div class="sdt"><span class="tg">📜 श्रीधरी टीका (भावार्थदीपिका) — मूल संस्कृत</span><p class="sk">\'+e(x.s)+\'</p><span class="tg">टीका का अर्थ</span><p class="ha">\'+e(x.a)+\'</p><span class="cr">— श्रीधर स्वामी · काशी संस्करण से · अपठित अंश “…”</span></div>\'}</script>')
s = re.sub(r'<style id="sdCss">.*?</style>', '', s, flags=re.S)
s = re.sub(r'<script id="sdData">.*?</script>', '', s, flags=re.S)
s = s.replace('</head>', CSS + JS + '</head>', 1)
if 'function blk0(b){' not in s:
    assert s.count('function blk(b){') == 1
    s = s.replace('function blk(b){', "function blk(b){return blk0(b)+((b.k==='sh'||b.k==='ad')&&b.r&&window.sdBox?sdBox(b.r):'')}\nfunction blk0(b){", 1)
open(P, 'w', encoding='utf-8').write(s)
print('SD injected', len(SD))
