"""Build website/portal.html: the private Pandit Portal (digital dashboard). Link list is AES-GCM encrypted.

Usage:  PORTAL_PASSWORD='...' python3 portal_build.py links.json
The links file and the password are NOT stored in this repository.
Key derivation: PBKDF2-HMAC-SHA256, 310000 iterations, 16-byte salt -> AES-256-GCM (12-byte IV).
links.json: list of groups {group, links:[{icon,title,desc,url}], main?:true, lib?:true}
"""
import base64, json, os, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

ITER = 310000
pw = os.environ['PORTAL_PASSWORD'].encode()
data = json.dumps(json.load(open(sys.argv[1])), ensure_ascii=False).encode()
salt, iv = os.urandom(16), os.urandom(12)
key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=ITER).derive(pw)
ct = AESGCM(key).encrypt(iv, data, None)
blob = {k: base64.b64encode(v).decode() for k, v in (('salt', salt), ('iv', iv), ('ct', ct))}
blob['iter'] = ITER

HTML = r"""<!DOCTYPE html>
<html lang="hi">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<meta name="robots" content="noindex, nofollow" />
<meta name="theme-color" content="#1c0509" />
<title>Pandit Portal · Niyati</title>
<link rel="icon" href="images/favicon.png" type="image/png" />
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Poppins:wght@300;400;500;600&family=Tiro+Devanagari+Hindi&family=Yatra+One&display=swap" rel="stylesheet" />
<style>
:root{--m:#6b1020;--md:#3f0812;--g:#d4a437;--gl:#f1cf73;--c:#fff8ec;--mu:#6e5a4c;--glass:rgba(255,255,255,.07);--line:rgba(241,207,115,.22)}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Poppins,sans-serif;min-height:100vh;color:#fff;background:#1c0509;overflow-x:hidden}
a{color:inherit;text-decoration:none}
/* animated background */
.bg{position:fixed;inset:0;z-index:-1;overflow:hidden;background:radial-gradient(circle at 50% -10%,#5a0d1c,#1c0509 60%)}
.bg i{position:absolute;border-radius:50%;filter:blur(70px);opacity:.45;animation:float 18s ease-in-out infinite}
.bg i:nth-child(1){width:420px;height:420px;background:#e8731a;left:-120px;top:10%}
.bg i:nth-child(2){width:360px;height:360px;background:#b0105c;right:-100px;top:35%;animation-delay:-6s}
.bg i:nth-child(3){width:300px;height:300px;background:#d4a437;left:35%;bottom:-120px;animation-delay:-12s}
.bg::after{content:"";position:absolute;inset:0;background:url(images/mandala.svg) center/900px no-repeat;opacity:.05;animation:spin 200s linear infinite}
@keyframes float{50%{transform:translate(40px,-30px) scale(1.1)}}
@keyframes spin{to{transform:rotate(360deg)}}
.btn{display:inline-flex;align-items:center;gap:.4rem;padding:.5rem 1rem;border-radius:40px;border:1px solid var(--line);background:var(--glass);backdrop-filter:blur(10px);color:var(--gl);font:inherit;font-size:.85rem;cursor:pointer;transition:background .2s,transform .2s}
.btn:hover{background:rgba(241,207,115,.16);transform:translateY(-2px)}
/* lock */
.lock{min-height:100vh;display:grid;place-items:center;padding:2rem}
.box{width:min(410px,100%);background:rgba(255,248,236,.96);color:#2b1a12;border-radius:26px;padding:2.4rem 2rem 1.8rem;text-align:center;box-shadow:0 30px 80px rgba(0,0,0,.55),0 0 0 1px rgba(241,207,115,.4);animation:rise .6s cubic-bezier(.2,.8,.2,1)}
@keyframes rise{from{opacity:0;transform:translateY(24px) scale(.97)}}
.box img{width:92px;height:92px}
.box h1{font-family:'Cormorant Garamond',serif;color:var(--m);font-size:2rem;margin:.5rem 0 .1rem}
.box .hi{font-family:'Tiro Devanagari Hindi',serif;color:#c4570b}
.box .sub{color:var(--mu);font-size:.85rem;margin:.5rem 0 1.3rem}
.box input[type=password]{width:100%;padding:.85rem 1rem;border:1px solid #e3cfb5;border-radius:12px;font:inherit;font-size:1rem;background:#fff}
.box input:focus{outline:2px solid var(--g)}
.box label{display:flex;gap:.5rem;align-items:center;justify-content:center;margin:.9rem 0;font-size:.85rem;color:var(--mu)}
.go{width:100%;padding:.85rem;border:0;border-radius:40px;background:linear-gradient(135deg,#f59e0b,#e8731a,#c4570b);color:#fff;font:inherit;font-weight:600;font-size:1rem;cursor:pointer}
.err{color:#b3261e;font-size:.88rem;min-height:1.3em;margin-top:.7rem}
.box .links{display:flex;justify-content:center;gap:1.2rem;margin-top:.8rem;font-size:.85rem;color:var(--m)}
/* dashboard */
#portal{display:none;max-width:1100px;margin:0 auto;padding:1.2rem 1.2rem 4rem}
.top{display:flex;align-items:center;gap:.8rem;margin-bottom:1.3rem}
.top img{width:52px;height:52px}
.top h2{font-family:'Cormorant Garamond',serif;font-size:1.7rem;color:var(--gl);line-height:1}
.top small{color:#e9d6c0;font-size:.75rem}
.top .acts{margin-left:auto;display:flex;gap:.5rem}
.hero{display:grid;grid-template-columns:1.2fr 1fr;gap:1rem;margin-bottom:1.2rem}
.glass{background:var(--glass);border:1px solid var(--line);border-radius:22px;backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px)}
.greet{padding:1.4rem 1.5rem;position:relative;overflow:hidden}
.greet .g1{font-family:'Tiro Devanagari Hindi',serif;color:var(--gl);font-size:1.05rem}
.greet .g2{font-family:'Yatra One',serif;font-size:2rem;line-height:1.2;margin:.2rem 0 .5rem}
.clock{font-size:2.6rem;font-weight:300;letter-spacing:.04em;font-variant-numeric:tabular-nums}
.clock small{font-size:.9rem;color:#e9d6c0;margin-left:.4rem}
.date{color:#e9d6c0;font-size:.9rem}
.india{margin-top:.4rem;font-size:.82rem;color:var(--gl)}
.pan{padding:1.2rem 1.3rem}
.pan h3{font-family:'Tiro Devanagari Hindi',serif;font-weight:400;color:var(--gl);font-size:1.05rem;margin-bottom:.7rem;display:flex;justify-content:space-between}
.pan h3 small{font-family:Poppins,sans-serif;font-size:.72rem;color:#e9d6c0}
.pgrid{display:grid;grid-template-columns:1fr 1fr;gap:.55rem}
.pgrid div{background:rgba(0,0,0,.18);border-radius:12px;padding:.55rem .7rem}
.pgrid small{display:block;font-size:.7rem;color:#e9d6c0}
.pgrid b{font-family:'Tiro Devanagari Hindi',serif;font-weight:400;font-size:1.02rem;color:#fff}
.search{display:flex;align-items:center;gap:.6rem;padding:.75rem 1.1rem;margin-bottom:1.2rem}
.search input{flex:1;background:transparent;border:0;color:#fff;font:inherit;font-size:1rem;outline:none}
.search input::placeholder{color:rgba(255,255,255,.55)}
.main{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem;margin-bottom:1.5rem}
.tile{position:relative;overflow:hidden;padding:1.6rem 1.2rem 1.4rem;text-align:center;border-radius:22px;transition:transform .3s,box-shadow .3s;animation:rise .6s cubic-bezier(.2,.8,.2,1) both}
.tile:nth-child(2){animation-delay:.08s}.tile:nth-child(3){animation-delay:.16s}
.tile::before{content:"";position:absolute;inset:-1px;border-radius:inherit;padding:1px;background:linear-gradient(135deg,var(--gl),transparent 40%,transparent 60%,#e8731a);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;opacity:.7}
.tile:hover{transform:translateY(-6px);box-shadow:0 18px 40px rgba(0,0,0,.4),0 0 40px rgba(232,115,26,.25)}
.tile .ic{width:84px;height:84px;margin:0 auto .8rem;border-radius:24px;display:grid;place-items:center;font-size:2.6rem;background:linear-gradient(135deg,rgba(241,207,115,.25),rgba(232,115,26,.25));box-shadow:inset 0 0 0 1px var(--line)}
.tile b{display:block;font-family:'Tiro Devanagari Hindi',serif;font-weight:400;font-size:1.5rem}
.tile span{font-size:.78rem;color:#e9d6c0}
.sec{margin:1.6rem 0 .8rem;display:flex;align-items:center;gap:.6rem;font-family:'Tiro Devanagari Hindi',serif;color:var(--gl);font-size:1.1rem}
.sec::after{content:"";flex:1;height:1px;background:var(--line)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:.8rem}
.lnk{display:flex;gap:.8rem;align-items:center;padding:.8rem 1rem;border-radius:16px;transition:transform .2s,background .2s}
.lnk:hover{transform:translateY(-3px);background:rgba(241,207,115,.12)}
.lnk .i{width:42px;height:42px;border-radius:12px;display:grid;place-items:center;font-size:1.35rem;background:rgba(0,0,0,.22);flex-shrink:0}
.lnk b{display:block;font-size:.95rem;font-weight:500}
.lnk small{font-size:.72rem;color:#e9d6c0;word-break:break-word}
.hide{display:none!important}
.empty{color:#e9d6c0;text-align:center;padding:1rem}
.foot{text-align:center;margin-top:2.5rem;color:#e9d6c0;font-size:.75rem}
@media(max-width:860px){.hero{grid-template-columns:1fr}.main{grid-template-columns:1fr 1fr}}
@media(max-width:520px){.main{grid-template-columns:1fr}.tile{display:flex;align-items:center;gap:1rem;text-align:left;padding:1rem 1.1rem}.tile .ic{margin:0;width:62px;height:62px;font-size:2rem;flex-shrink:0}
 .top .acts .t{display:none}.clock{font-size:2.1rem}.greet .g2{font-size:1.6rem}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
</head>
<body>
<div class="bg"><i></i><i></i><i></i></div>
<div class="lock" id="lock">
  <form class="box" id="f">
    <img src="images/niyati-brand.webp" alt="Niyati" />
    <h1>Pandit Portal</h1>
    <p class="hi">पंडित पोर्टल · केवल पुरोहितों के उपयोग हेतु</p>
    <p class="sub">Enter your password to open.</p>
    <input type="password" id="pw" placeholder="Password" autocomplete="current-password" required />
    <label><input type="checkbox" id="rem" /> Remember on this device</label>
    <button class="go" type="submit">🔓 Open Portal</button>
    <p class="err" id="err"></p>
    <div class="links"><a href="index.html">🏠 Home</a></div>
  </form>
</div>
<div id="portal">
  <div class="top">
    <img src="images/niyati-brand.webp" alt="" />
    <div><h2>Pandit Portal</h2><small>पंडित पोर्टल · Niyati</small></div>
    <div class="acts"><a class="btn" href="index.html">🏠 <span class="t">Website</span></a><button class="btn" id="out">🔒 <span class="t">Lock</span></button></div>
  </div>
  <div class="hero">
    <div class="glass greet">
      <p class="g1" id="g1"></p>
      <p class="g2">आचार्य जी 🙏</p>
      <div class="clock" id="clock">--:--<small>UK</small></div>
      <p class="date" id="date"></p>
      <p class="india" id="india"></p>
    </div>
    <div class="glass pan">
      <h3>📿 आज का पंचांग <small id="panLoc">Edinburgh</small></h3>
      <div class="pgrid" id="pgrid"><div><small>…</small><b>गणना हो रही है</b></div></div>
    </div>
  </div>
  <label class="glass search">🔍 <input id="q" placeholder="खोजें · Search (Kundli, Namkaran, Google, Instagram…)" autocomplete="off" /></label>
  <div id="list"></div>
  <p class="empty hide" id="empty">कुछ नहीं मिला · Nothing found</p>
  <p class="foot">Powered by Niyati · Hindu Religious Work Service</p>
</div>
<script>
const BLOB = __BLOB__;
const b64 = s => Uint8Array.from(atob(s), c => c.charCodeAt(0));
async function decrypt(pw) {
  const base = await crypto.subtle.importKey('raw', new TextEncoder().encode(pw), 'PBKDF2', false, ['deriveKey']);
  const key = await crypto.subtle.deriveKey({ name: 'PBKDF2', salt: b64(BLOB.salt), iterations: BLOB.iter, hash: 'SHA-256' },
    base, { name: 'AES-GCM', length: 256 }, false, ['decrypt']);
  const pt = await crypto.subtle.decrypt({ name: 'AES-GCM', iv: b64(BLOB.iv) }, key, b64(BLOB.ct));
  return JSON.parse(new TextDecoder().decode(pt));
}
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const local = u => u.replace(/^https:\/\/www\.niyatiweddings\.co\.uk\//, '');
const isLocal = u => u.startsWith('https://www.niyatiweddings.co.uk/');
function show(groups) {
  const main = groups.filter(g => g.main).flatMap(g => g.links);
  const lib = groups.filter(g => g.lib).flatMap(g => g.links);
  if (lib.length) main.push({ ...lib[0], icon: '📚', title: 'ग्रंथालय', desc: 'Granthalaya · पूजा पद्धति' });
  const books = lib.slice(1), other = groups.filter(g => !g.main && !g.lib);
  const tile = l => `<a class="glass tile item" href="${esc(isLocal(l.url) ? local(l.url) : l.url)}" data-s="${esc((l.title + ' ' + l.desc).toLowerCase())}"><span class="ic">${esc(l.icon)}</span><span><b>${esc(l.title)}</b><span>${esc(l.desc)}</span></span></a>`;
  const card = l => `<a class="glass lnk item" href="${esc(isLocal(l.url) ? local(l.url) : l.url)}"${isLocal(l.url) ? '' : ' target="_blank" rel="noopener"'} data-s="${esc((l.title + ' ' + l.desc).toLowerCase())}"><span class="i">${esc(l.icon)}</span><span><b>${esc(l.title)}</b><small>${esc(l.desc)}</small></span></a>`;
  document.getElementById('list').innerHTML =
    `<div class="main">${main.map(tile).join('')}</div>` +
    (books.length ? `<div class="blk"><p class="sec">📜 ग्रंथालय की पद्धतियाँ</p><div class="grid">${books.map(card).join('')}</div></div>` : '') +
    other.map(g => `<div class="blk"><p class="sec">${esc(g.group)}</p><div class="grid">${g.links.map(card).join('')}</div></div>`).join('');
  document.getElementById('lock').style.display = 'none';
  document.getElementById('portal').style.display = 'block';
  startDash();
}
// search
document.getElementById('q').addEventListener('input', e => {
  const q = e.target.value.trim().toLowerCase(); let n = 0;
  document.querySelectorAll('.item').forEach(it => { const ok = !q || it.dataset.s.includes(q); it.classList.toggle('hide', !ok); if (ok) n++; });
  document.querySelectorAll('.blk').forEach(b => b.classList.toggle('hide', !b.querySelector('.item:not(.hide)')));
  document.getElementById('empty').classList.toggle('hide', n > 0);
});
// clock + greeting + panchang
function startDash() {
  const fmt = (tz, o) => new Intl.DateTimeFormat('en-GB', { timeZone: tz, ...o }).format(new Date());
  function tick() {
    document.getElementById('clock').innerHTML = fmt('Europe/London', { hour: '2-digit', minute: '2-digit', second: '2-digit' }) + '<small>UK</small>';
    document.getElementById('india').textContent = '🇮🇳 India ' + fmt('Asia/Kolkata', { hour: '2-digit', minute: '2-digit' });
    const h = +fmt('Europe/London', { hour: 'numeric', hour12: false });
    document.getElementById('g1').textContent = h < 12 ? '🌅 शुभ प्रभात' : h < 17 ? '☀️ शुभ दोपहर' : h < 21 ? '🪔 शुभ संध्या' : '🌙 शुभ रात्रि';
  }
  document.getElementById('date').textContent = new Intl.DateTimeFormat('hi-IN', { timeZone: 'Europe/London', weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' }).format(new Date());
  tick(); setInterval(tick, 1000);
  const s = document.createElement('script'); s.src = 'namkaran/lib/astro.js'; s.onload = panchang; document.head.appendChild(s);
}
function panchang() {
  const A = window.Astro; if (!A) return;
  const LAT = 55.9533, LON = -3.1883, TZ = 'Europe/London';
  const NAK = ['अश्विनी','भरणी','कृत्तिका','रोहिणी','मृगशिरा','आर्द्रा','पुनर्वसु','पुष्य','आश्लेषा','मघा','पूर्वा फाल्गुनी','उत्तरा फाल्गुनी','हस्त','चित्रा','स्वाती','विशाखा','अनुराधा','ज्येष्ठा','मूल','पूर्वाषाढ़ा','उत्तराषाढ़ा','श्रवण','धनिष्ठा','शतभिषा','पूर्वा भाद्रपद','उत्तरा भाद्रपद','रेवती'];
  const TI = ['प्रतिपदा','द्वितीया','तृतीया','चतुर्थी','पंचमी','षष्ठी','सप्तमी','अष्टमी','नवमी','दशमी','एकादशी','द्वादशी','त्रयोदशी','चतुर्दशी'];
  const YO = ['विष्कम्भ','प्रीति','आयुष्मान','सौभाग्य','शोभन','अतिगण्ड','सुकर्मा','धृति','शूल','गण्ड','वृद्धि','ध्रुव','व्याघात','हर्षण','वज्र','सिद्धि','व्यतीपात','वरीयान','परिघ','शिव','सिद्ध','साध्य','शुभ','शुक्ल','ब्रह्म','इन्द्र','वैधृति'];
  const now = Date.now(), jd = now / 864e5 + 2440587.5, p = A.siderealPositionsAt(jd);
  const e = ((p.Moon - p.Sun) % 360 + 360) % 360, ti = Math.floor(e / 12);
  const tname = ti === 14 ? 'पूर्णिमा' : ti === 29 ? 'अमावस्या' : TI[ti % 15];
  const d = new Date(), parts = new Intl.DateTimeFormat('en-CA', { timeZone: TZ, year: 'numeric', month: '2-digit', day: '2-digit' }).format(d).split('-').map(Number);
  const ss = A.sunriseSunset(parts[0], parts[1], parts[2], LAT, LON, A.tzOffsetMinutes(now, TZ));
  const hm = o => o ? String(o.h).padStart(2, '0') + ':' + String(o.m).padStart(2, '0') : '—';
  const cells = [['तिथि', (ti < 15 ? 'शुक्ल ' : 'कृष्ण ') + tname], ['नक्षत्र', NAK[Math.floor(p.Moon / (40 / 3))]],
    ['योग', YO[Math.floor(((p.Moon + p.Sun) % 360) / (40 / 3))]], ['पक्ष', ti < 15 ? 'शुक्ल पक्ष' : 'कृष्ण पक्ष'],
    ['सूर्योदय', ss ? hm(ss.rise) : '—'], ['सूर्यास्त', ss ? hm(ss.set) : '—']];
  document.getElementById('pgrid').innerHTML = cells.map(c => `<div><small>${c[0]}</small><b>${c[1]}</b></div>`).join('');
}
async function tryOpen(pw, remember) {
  try {
    const data = await decrypt(pw);
    if (remember) localStorage.setItem('niyatiPortal', pw);
    try {  // same password unlocks the Kundli app, Namkaran and Granthalaya (Acharya session)
      const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode('niyati-jyotish-karyalaya:' + pw.trim()));
      const h = [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
      if (h === '726641d49087d4c9ff612dbc80a9325ad3691e6d1ea4f00e681c08435c7a8b97') localStorage.setItem('niyati-acharya', h);
    } catch (e) {}
    show(data); return true;
  } catch (e) { return false; }
}
document.getElementById('f').addEventListener('submit', async e => {
  e.preventDefault();
  const err = document.getElementById('err'); err.textContent = 'Checking…';
  const ok = await tryOpen(document.getElementById('pw').value, document.getElementById('rem').checked);
  err.textContent = ok ? '' : 'Wrong password · पासवर्ड ग़लत है';
});
document.getElementById('out').addEventListener('click', () => { localStorage.removeItem('niyatiPortal'); localStorage.removeItem('niyati-acharya'); location.reload(); });
const saved = localStorage.getItem('niyatiPortal');
if (saved) tryOpen(saved, true).then(ok => { if (!ok) localStorage.removeItem('niyatiPortal'); });
</script>
</body>
</html>
"""
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'website', 'portal.html')
open(out, 'w').write(HTML.replace('__BLOB__', json.dumps(blob)))
print('wrote', out)
