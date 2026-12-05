"""Build website/portal.html: a private links portal whose content is AES-GCM encrypted.

Usage:  PORTAL_PASSWORD='...' python3 portal_build.py links.json
The links file and the password are NOT stored in this repository.
Key derivation: PBKDF2-HMAC-SHA256, 310000 iterations, 16-byte salt -> AES-256-GCM (12-byte IV).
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

HTML = """<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<meta name="robots" content="noindex, nofollow" />
<title>Pandit Portal · Niyati</title>
<link rel="icon" href="images/favicon.png" type="image/png" />
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Poppins:wght@300;400;500&family=Tiro+Devanagari+Hindi&display=swap" rel="stylesheet" />
<style>
:root{--m:#6b1020;--md:#3f0812;--g:#d4a437;--gl:#f1cf73;--c:#fff8ec;--mu:#6e5a4c}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Poppins,sans-serif;min-height:100vh;background:radial-gradient(circle at 50% 0%,#8a1a2c,var(--md) 70%);color:#fff}
a{color:inherit;text-decoration:none}
.lock{min-height:100vh;display:grid;place-items:center;padding:2rem}
.box{width:min(420px,100%);background:var(--c);color:#2b1a12;border-radius:22px;padding:2.4rem 2rem;text-align:center;box-shadow:0 30px 70px rgba(0,0,0,.45);border-top:5px solid var(--g)}
.box img{width:96px;height:96px}
h1{font-family:'Cormorant Garamond',serif;color:var(--m);font-size:2rem;margin:.6rem 0 .2rem}
.hi{font-family:'Tiro Devanagari Hindi',serif;color:#c4570b}
.box p.sub{color:var(--mu);font-size:.9rem;margin:.6rem 0 1.4rem}
input[type=password]{width:100%;padding:.85rem 1rem;border:1px solid #e3cfb5;border-radius:10px;font:inherit;font-size:1rem;background:#fffdf9}
input:focus{outline:2px solid var(--g)}
label.rem{display:flex;gap:.5rem;align-items:center;justify-content:center;margin:.9rem 0;font-size:.85rem;color:var(--mu)}
button{width:100%;padding:.85rem;border:0;border-radius:40px;background:linear-gradient(135deg,#f59e0b,#e8731a,#c4570b);color:#fff;font:inherit;font-weight:500;font-size:1rem;cursor:pointer}
.err{color:#b3261e;font-size:.88rem;min-height:1.3em;margin-top:.7rem}
.home{display:inline-block;margin-top:1.2rem;font-size:.85rem;color:var(--m)}
#portal{display:none;max-width:1100px;margin:0 auto;padding:2rem 1.2rem 4rem}
.top{display:flex;align-items:center;justify-content:space-between;gap:1rem;margin-bottom:2rem}
.top .brand{display:flex;align-items:center;gap:.8rem}
.top img{width:60px;height:60px}
.top h2{font-family:'Cormorant Garamond',serif;font-size:1.9rem;color:var(--gl)}
.top small{display:block;color:#e9d6c0;font-size:.8rem}
.out{width:auto;padding:.5rem 1.1rem;background:transparent;border:1px solid var(--g);color:var(--gl);font-size:.85rem}
.grp{margin-bottom:2.2rem}
.grp h3{font-family:'Tiro Devanagari Hindi',serif;font-weight:400;color:var(--gl);font-size:1.1rem;margin-bottom:.9rem;border-bottom:1px solid rgba(212,164,55,.35);padding-bottom:.4rem}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:1rem}
.lnk{display:flex;gap:.9rem;align-items:center;background:var(--c);color:#2b1a12;border-radius:14px;padding:1rem 1.1rem;transition:transform .2s,box-shadow .2s;border-left:4px solid var(--g)}
.lnk:hover{transform:translateY(-3px);box-shadow:0 12px 26px rgba(0,0,0,.35)}
.lnk .ic{font-size:1.7rem;width:46px;height:46px;border-radius:50%;display:grid;place-items:center;background:#fbeed8;flex-shrink:0}
.lnk b{display:block;color:var(--m);font-family:'Cormorant Garamond',serif;font-size:1.2rem}
.lnk span{font-size:.8rem;color:var(--mu)}
.grp.big .grid{grid-template-columns:repeat(auto-fill,minmax(170px,1fr))}
.grp.big .lnk{flex-direction:column;text-align:center;padding:1.3rem .8rem;border-left:0;border-top:4px solid #e8731a;background:linear-gradient(180deg,#fff8ec,#fbeed8)}
.grp.big .lnk .ic{width:62px;height:62px;font-size:2rem;background:#fff;box-shadow:0 0 0 3px #f1cf73}
#portal{max-width:860px}
.grp.main .grid{grid-template-columns:repeat(2,1fr);gap:1.4rem}
.grp.main .lnk{padding:2.4rem 1rem 2rem;border-radius:24px}
.grp.main .lnk .ic{width:96px;height:96px;font-size:3rem;margin-bottom:.4rem}
.grp.main .lnk b{font-size:1.8rem !important}
.grp.main .lnk span{font-size:.85rem}
.grp.main .lnk:nth-child(2){border-top-color:#f7a8b8;background:linear-gradient(180deg,#fff6f0,#ffe7dc)}
.grp.lib{margin-top:1.6rem}
.grp.lib h3{font-size:1.25rem}
.grp.lib .lnk{border-left-color:#e8731a}
details.more{margin-top:1rem;background:rgba(255,255,255,.06);border:1px solid rgba(212,164,55,.35);border-radius:16px;padding:.9rem 1.1rem}
details.more summary{cursor:pointer;color:var(--gl);font-size:.95rem}
details.more .grp{margin:1.2rem 0 .4rem}
@media(max-width:560px){.grp.main .grid{grid-template-columns:1fr}}
.grp.big .lnk b{font-family:'Tiro Devanagari Hindi',serif;font-weight:400;font-size:1.15rem}
</style>
</head>
<body>
<div class="lock" id="lock">
  <form class="box" id="f">
    <img src="images/niyati-brand.webp" alt="Niyati" />
    <h1>Pandit Portal</h1>
    <p class="hi">पंडित पोर्टल · केवल पुरोहितों के उपयोग हेतु</p>
    <p class="sub">Private links for Niyati. Enter your password to open.</p>
    <input type="password" id="pw" placeholder="Password" autocomplete="current-password" required />
    <label class="rem"><input type="checkbox" id="rem" /> Remember on this device</label>
    <button type="submit">🔓 Open Portal</button>
    <p class="err" id="err"></p>
    <a class="home" href="index.html">← Back to website</a>
  </form>
</div>
<div id="portal">
  <div class="top">
    <div class="brand"><img src="images/niyati-brand.webp" alt="" /><div><h2>Pandit Portal</h2><small>पंडित पोर्टल · Only for priests · Niyati</small></div></div>
    <button class="out" id="out">🔒 Lock</button>
  </div>
  <div id="list"></div>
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
function show(groups) {
  const card = (l, main) => `<a class="lnk" href="${esc(l.url)}"${main ? '' : ' target="_blank" rel="noopener"'}><span class="ic">${esc(l.icon)}</span><div><b>${esc(l.title)}</b><span>${esc(l.desc)}</span></div></a>`;
  const main = groups.filter(g => g.main), lib = groups.filter(g => g.lib), fold = groups.filter(g => !g.main && !g.lib);
  document.getElementById('list').innerHTML =
    main.map(g => `<section class="grp big main"><div class="grid">${g.links.map(l => card(l, true)).join('')}</div></section>`).join('') +
    lib.map(g => `<section class="grp lib"><h3>${esc(g.group)}</h3><div class="grid">${g.links.map(l => card(l, false)).join('')}</div></section>`).join('') +
    (fold.length ? `<details class="more"><summary>⚙️ अन्य लिंक · Other links (वेबसाइट, सोशल मीडिया, प्रचार)</summary>` +
      fold.map(g => `<section class="grp"><h3>${esc(g.group)}</h3><div class="grid">${g.links.map(l => card(l, false)).join('')}</div></section>`).join('') + `</details>` : '');
  document.getElementById('lock').style.display = 'none';
  document.getElementById('portal').style.display = 'block';
}
async function tryOpen(pw, remember) {
  try {
    const data = await decrypt(pw);
    if (remember) localStorage.setItem('niyatiPortal', pw);
    try {  // same password unlocks the Kundli app and Namkaran page (their Acharya session)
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
