import os, re
from PIL import Image, ImageOps
os.chdir('/home/user/Ai-videos-/website')
os.makedirs('images/round', exist_ok=True)

PICS = [('wedding-havan', 'विवाह होम · Vivah Homa', (0.55, 0.5)),
        ('havan-1', 'हवन · Havan', (0.5, 0.3)),
        ('v-satyanarayan', 'सत्यनारायण कथा · Satyanarayan', (0.5, 0.5)),
        ('abhishek-milk', 'दुग्ध अभिषेक · Abhishek', (0.5, 0.4)),
        ('h-navratri-kalash', 'घटस्थापना · Navratri', (0.4, 0.4)),
        ('aarti-2', 'आरती · Aarti', (0.4, 0.35)),
        ('v-ganesh-sthapana', 'गणेश स्थापना · Ganesh Sthapana', (0.5, 0.45)),
        ('h-shiv-puja', 'शिव पूजा · Shiv Puja', (0.4, 0.3)),
        ('blessing-tilak', 'तिलक एवं आशीर्वाद · Blessings', (0.35, 0.35)),
        ('h-rath-aarti', 'रथ यात्रा आरती · Rath Yatra', (0.6, 0.5)),
        ('v-annakut', 'अन्नकूट · Annakut', (0.5, 0.5)),
        ('shankhnaad', 'शंखनाद · Shankhnaad', (0.3, 0.35))]
for f, _, c in PICS:
    im = ImageOps.fit(Image.open(f'images/photos/{f}.jpg').convert('RGB'), (480, 480), Image.LANCZOS, centering=c)
    im.save(f'images/round/{f}.jpg', quality=78, optimize=True, progressive=True)

slides = ''.join(f'<img src="images/round/{f}.jpg" alt="{cap}" data-cap="{cap}"{" class=\"on\"" if i == 0 else ""} />'
                 for i, (f, cap, _) in enumerate(PICS))
round_html = (f'<div class="h2-round"><div class="rp-ring" aria-hidden="true"></div>'
              f'<div class="rp-frame">{slides}</div><p class="rp-cap">{PICS[0][1]}</p></div>')

s = open('index.html').read()
# 1. remove big Om/chakra background
s = re.sub(r'<div class="scene-stage om-stage".*?<span class="om-glyph">ॐ</span></div>\s*', '', s, flags=re.S)
# 2. replace the first floating photo with the round slideshow
s, n = re.subn(r'<div class="h2-float f1">.*?</div>', round_html, s, count=1, flags=re.S)
open('index.html', 'w').write(s)
print('om removed:', 'om-stage' not in s, 'round added:', n)

CSS = """

/* v18 — back to the small Om mandala; round auto-changing puja photo frame */
.hero2 .h2-mandala { display: block; }
.h2-round { position: absolute; left: -30px; bottom: 30px; width: 230px; z-index: 3; text-align: center; }
.rp-frame { position: relative; width: 230px; height: 230px; border-radius: 50%; overflow: hidden;
  border: 5px solid var(--gold); box-shadow: 0 0 0 6px rgba(63,8,18,.85), 0 18px 40px rgba(0,0,0,.5); background: var(--maroon-d); }
.rp-frame img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; opacity: 0; transform: scale(1.12);
  transition: opacity 1.2s ease, transform 4.5s ease; }
.rp-frame img.on { opacity: 1; transform: scale(1); }
.rp-ring { position: absolute; left: 50%; top: 115px; width: 268px; height: 268px; margin: -134px 0 0 -134px; border-radius: 50%;
  border: 2px dashed var(--gold-l); opacity: .75; animation: omSpin2 30s linear infinite; pointer-events: none; }
@keyframes omSpin2 { to { transform: rotate(360deg); } }
.rp-cap { margin: .9rem 0 0; display: inline-block; padding: .3rem .9rem; border-radius: 20px; background: rgba(63,8,18,.85);
  border: 1px solid rgba(212,164,55,.5); color: var(--gold-l); font-family: var(--f-hi); font-size: .85rem; transition: opacity .5s; white-space: nowrap; }
.rp-cap.fade { opacity: 0; }
@media (max-width: 980px) { .h2-round { left: 0; bottom: 10px; width: 170px; } .rp-frame { width: 170px; height: 170px; }
  .rp-ring { top: 85px; width: 200px; height: 200px; margin: -100px 0 0 -100px; } .rp-cap { font-size: .72rem; } }
@media (max-width: 560px) { .h2-round { width: 140px; } .rp-frame { width: 140px; height: 140px; }
  .rp-ring { top: 70px; width: 166px; height: 166px; margin: -83px 0 0 -83px; } }
@media (prefers-reduced-motion: reduce) { .rp-ring { animation: none; } }
"""
css = open('css/style.css').read()
if 'v18 — back to the small Om' not in css:
    open('css/style.css', 'w').write(css + CSS)

JS = """

// ---------- Home hero: round puja photo frame (auto-changing) ----------
(function () {
  const imgs = $$('.rp-frame img'), cap = $('.rp-cap');
  if (imgs.length < 2) return;
  let i = 0;
  setInterval(() => {
    imgs[i].classList.remove('on');
    i = (i + 1) % imgs.length;
    imgs[i].classList.add('on');
    if (cap) { cap.classList.add('fade'); setTimeout(() => { cap.textContent = imgs[i].dataset.cap; cap.classList.remove('fade'); }, 450); }
  }, 3500);
})();
"""
js = open('js/main.js').read()
if 'round puja photo frame' not in js:
    open('js/main.js', 'w').write(js + JS)
print('ok')
