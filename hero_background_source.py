"""Hero background: mosaic of small real puja-photo tiles that change one at a time."""
import glob, os, re
from PIL import Image, ImageOps

os.chdir('/home/user/Ai-videos-/website')

# 1. remove the illustrated scenes
for f in glob.glob('images/hero/art-*.jpg'):
    os.remove(f)

# 2. small square thumbnails of real puja photos (skip the one AI image)
SKIP = {'shraddh'}
names = []
for p in sorted(glob.glob('images/photos/*.jpg')):
    n = os.path.splitext(os.path.basename(p))[0]
    if n in SKIP:
        continue
    im = Image.open(p).convert('RGB')
    im = ImageOps.fit(im, (320, 320), Image.LANCZOS, centering=(0.5, 0.35))
    im.save(f'images/hero/t-{n}.jpg', quality=70, optimize=True, progressive=True)
    names.append(n)
print('tiles', len(names))

# 3. replace the stage markup
stage = ('<div class="scene-stage mosaic" aria-hidden="true" data-tiles="'
         + ','.join(names) + '"><div class="mosaic-grid"></div></div>')
s = open('index.html').read()
s, n = re.subn(r'<div class="scene-stage[^"]*".*?</p></div>', stage, s, count=1, flags=re.S)
open('index.html', 'w').write(s)
print('stage replaced', n)

# 4. CSS
CSS = """

/* v16 — hero background: mosaic of small real puja photos */
.scene-stage.mosaic { overflow: hidden; }
.mosaic-grid { position: absolute; inset: -20px; display: grid; gap: 10px; padding: 10px;
  grid-template-columns: repeat(var(--cols, 9), 1fr); grid-auto-rows: var(--cell, 150px); transform: rotate(-4deg) scale(1.08); }
.m-cell { position: relative; border-radius: 12px; overflow: hidden; background: rgba(255,255,255,.04); border: 1px solid rgba(212,164,55,.25); }
.m-cell i { position: absolute; inset: 0; background-size: cover; background-position: center; opacity: 0; transition: opacity 1.6s ease, transform 6s ease; transform: scale(1.08); }
.m-cell i.on { opacity: 1; transform: scale(1); }
.scene-stage.mosaic .mosaic-grid { opacity: .30; filter: saturate(.85); }
.scene-stage.mosaic::after { content: ""; position: absolute; inset: 0;
  background: linear-gradient(90deg, rgba(42,5,12,.92) 0%, rgba(63,8,18,.70) 45%, rgba(107,16,32,.35) 78%, rgba(107,16,32,.5) 100%),
              linear-gradient(0deg, rgba(42,5,12,.6), transparent 35%); }
@media (max-width: 980px) {
  .mosaic-grid { gap: 7px; }
  .scene-stage.mosaic .mosaic-grid { opacity: .38; }
  .scene-stage.mosaic::after { background: linear-gradient(180deg, rgba(42,5,12,.62), rgba(63,8,18,.62) 60%, rgba(42,5,12,.78)); }
}
"""
css = open('css/style.css').read()
if 'v16 — hero background: mosaic' not in css:
    open('css/style.css', 'w').write(css + CSS)

# 5. JS: build the grid to fit, then swap one random tile at a time
JS = """

// ---------- Home hero: mosaic of small real puja photos ----------
(function () {
  const stage = $('.scene-stage.mosaic');
  if (!stage) return;
  const tiles = stage.dataset.tiles.split(',').map(n => `images/hero/t-${n}.jpg`);
  const grid = stage.querySelector('.mosaic-grid');
  function build() {
    const w = stage.clientWidth, h = stage.clientHeight;
    const cell = w < 600 ? 92 : 140;
    const cols = Math.ceil((w + 60) / (cell + 10)) + 1, rows = Math.ceil((h + 60) / (cell + 10)) + 1;
    grid.style.setProperty('--cols', cols); grid.style.setProperty('--cell', cell + 'px');
    grid.innerHTML = '';
    const order = [...tiles].sort(() => Math.random() - .5);
    for (let k = 0; k < cols * rows; k++) {
      const c = document.createElement('div'); c.className = 'm-cell';
      const a = document.createElement('i'); a.className = 'on';
      a.style.backgroundImage = `url(${order[k % order.length]})`;
      c.append(a, document.createElement('i'));
      grid.appendChild(c);
    }
  }
  build();
  let rt; addEventListener('resize', () => { clearTimeout(rt); rt = setTimeout(build, 300); });
  if (reduceMotion) return;
  let n = 0;
  setInterval(() => {
    const cells = grid.children; if (!cells.length) return;
    const c = cells[Math.floor(Math.random() * cells.length)];
    const [a, b] = c.querySelectorAll('i');
    const cur = a.classList.contains('on') ? a : b, nxt = cur === a ? b : a;
    nxt.style.backgroundImage = `url(${tiles[n++ % tiles.length]})`;
    nxt.classList.add('on'); cur.classList.remove('on');
  }, 900);
})();
"""
js = open('js/main.js').read()
# disable the old scene rotator (it no longer finds .scene elements, but keep code tidy)
if 'mosaic of small real puja photos' not in js:
    open('js/main.js', 'w').write(js + JS)
print('ok')
