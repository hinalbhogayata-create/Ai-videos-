"""Replace the line-art hero scenes with real ritual photos (faint, Ken-Burns, cross-fade)."""
import os, re
from PIL import Image

os.chdir('/home/user/Ai-videos-/website')
os.makedirs('images/hero', exist_ok=True)

SCENES = [  # file, focal point (x% y%), caption
    ('havan-2',          '55% 35%', 'यज्ञ एवं हवन · Havan'),
    ('wedding-havan',    '55% 50%', 'विवाह संस्कार · Vivah Homa'),
    ('v-satyanarayan',   '50% 50%', 'सत्यनारायण कथा · Satyanarayan Katha'),
    ('h-nataraja-2',     '50% 40%', 'अभिषेक · Abhishek'),
    ('v-ganesh-sthapana','50% 45%', 'गणेश स्थापना · Ganesh Sthapana'),
    ('aarti-1',          '35% 40%', 'आरती · Aarti'),
    ('v-navagraha-2',    '50% 50%', 'नवग्रह एवं देव पूजन · Navagraha Puja'),
    ('h-rath-aarti',     '55% 45%', 'रथ यात्रा · Jagannath Rath Yatra'),
]

# web-optimised copies for the background (1600px wide, lighter)
for f, _, _ in SCENES:
    im = Image.open(f'images/photos/{f}.jpg').convert('RGB')
    im.thumbnail((1600, 1600), Image.LANCZOS)
    im.save(f'images/hero/{f}.jpg', quality=72, optimize=True, progressive=True)

layers = ''.join(
    f'<div class="scene{" on" if i == 0 else ""}" data-cap="{cap}" '
    f'style="background-image:url(images/hero/{f}.jpg);background-position:{pos}"></div>'
    for i, (f, pos, cap) in enumerate(SCENES))
stage = (f'<div class="scene-stage real" aria-hidden="true">{layers}'
         f'<p class="scene-cap">{SCENES[0][2]}</p></div>')

s = open('index.html').read()
s, n = re.subn(r'<div class="scene-stage".*?<p class="scene-cap">.*?</p></div>', stage, s, count=1, flags=re.S)
print('replaced stage:', n)
open('index.html', 'w').write(s)

CSS = """

/* v14 — real-photo hero background (replaces line-art scenes) */
.hero2::before { display: none; }
.scene-stage.real { overflow: hidden; }
.scene-stage.real .scene { position: absolute; inset: -4%; background-size: cover; opacity: 0;
  transition: opacity 2.2s ease; transform: scale(1.05); will-change: transform, opacity;
  filter: saturate(.85) contrast(1.05); }
.scene-stage.real .scene.on { opacity: .26; animation: kenBurns 10s ease-out forwards; }
.scene-stage.real .scene:nth-child(odd).on  { animation-name: kenBurnsA; }
.scene-stage.real .scene:nth-child(even).on { animation-name: kenBurnsB; }
@keyframes kenBurnsA { from { transform: scale(1.05) translate(0, 0); } to { transform: scale(1.18) translate(-2%, -1.5%); } }
@keyframes kenBurnsB { from { transform: scale(1.18) translate(-2%, 1%); } to { transform: scale(1.05) translate(1%, 0); } }
/* keep the text side darker so it stays readable */
.scene-stage.real::after { content: ""; position: absolute; inset: 0;
  background: linear-gradient(90deg, rgba(42,5,12,.88) 0%, rgba(63,8,18,.62) 45%, rgba(107,16,32,.30) 75%, rgba(107,16,32,.45) 100%),
              linear-gradient(0deg, rgba(42,5,12,.55), transparent 35%); }
.scene-stage.real .scene-cap { z-index: 3; bottom: 92px; color: rgba(241,207,115,.7); }
@media (max-width: 980px) {
  .scene-stage.real::after { background: linear-gradient(180deg, rgba(42,5,12,.72), rgba(63,8,18,.70) 60%, rgba(42,5,12,.8)); }
  .scene-stage.real .scene.on { opacity: .30; }
}
@media (prefers-reduced-motion: reduce) { .scene-stage.real .scene.on { animation: none; } }
"""
css = open('css/style.css').read()
if 'v14 — real-photo hero background' not in css:
    open('css/style.css', 'w').write(css + CSS)
print('ok')
