import os, re, glob, math
os.chdir('/home/user/Ai-videos-/website')

# remove mosaic tiles
for f in glob.glob('images/hero/t-*.jpg'):
    os.remove(f)

# inner chakra: 24-spoke wheel (dharma chakra) as inline SVG
spokes = ''.join(f'<line x1="200" y1="200" x2="{200+150*math.cos(math.radians(i*15)):.1f}" y2="{200+150*math.sin(math.radians(i*15)):.1f}"/>' for i in range(24))
beads = ''.join(f'<circle cx="{200+165*math.cos(math.radians(i*15+7.5)):.1f}" cy="{200+165*math.sin(math.radians(i*15+7.5)):.1f}" r="5"/>' for i in range(24))
chakra = (f'<svg class="om-chakra" viewBox="0 0 400 400" aria-hidden="true">'
          f'<g fill="none" stroke="currentColor" stroke-width="2"><circle cx="200" cy="200" r="178"/><circle cx="200" cy="200" r="152"/>'
          f'<circle cx="200" cy="200" r="62"/>{spokes}</g><g fill="currentColor">{beads}</g></svg>')
stage = ('<div class="scene-stage om-stage" aria-hidden="true">'
         '<img src="images/mandala.svg" class="om-mandala" alt="" />'
         f'{chakra}<span class="om-glyph">ॐ</span></div>')

s = open('index.html').read()
s, n = re.subn(r'<div class="scene-stage[^"]*".*?</div></div>', stage, s, count=1, flags=re.S)
open('index.html', 'w').write(s)
print('replaced', n)

js = open('js/main.js').read()
i = js.find('\n// ---------- Home hero: mosaic of small real puja photos')
if i != -1:
    js = js[:i] + '\n'
open('js/main.js', 'w').write(js)

CSS = """

/* v17 — hero background: Om with turning chakra (replaces photo mosaic) */
.hero2 .h2-mandala { display: none; }
.om-stage { position: absolute; inset: 0; z-index: 0; pointer-events: none; overflow: hidden; }
.om-stage > * { position: absolute; left: 36%; top: 50%; transform: translate(-50%, -50%); }
.om-mandala { width: 860px; opacity: .10; animation: omSpin 140s linear infinite; }
.om-chakra { width: 520px; color: var(--gold-l); opacity: .16; animation: omSpinR 70s linear infinite; }
.om-glyph { font-family: 'Tiro Devanagari Hindi', serif; font-size: 230px; line-height: 1; color: var(--gold-l);
  opacity: .16; text-shadow: 0 0 60px rgba(245,158,11,.6); animation: omGlow 6s ease-in-out infinite; }
@keyframes omSpin  { to { transform: translate(-50%, -50%) rotate(360deg); } }
@keyframes omSpinR { to { transform: translate(-50%, -50%) rotate(-360deg); } }
@keyframes omGlow  { 0%,100% { opacity: .12; text-shadow: 0 0 40px rgba(245,158,11,.4); } 50% { opacity: .22; text-shadow: 0 0 90px rgba(245,158,11,.8); } }
@media (max-width: 980px) {
  .om-stage > * { left: 50%; top: 46%; }
  .om-mandala { width: 620px; } .om-chakra { width: 380px; } .om-glyph { font-size: 170px; }
}
@media (prefers-reduced-motion: reduce) { .om-stage > * { animation: none; } }
"""
css = open('css/style.css').read()
if 'v17 — hero background: Om' not in css:
    open('css/style.css', 'w').write(css + CSS)
print('ok')
