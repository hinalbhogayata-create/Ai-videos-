import re, json, sys, os
S = '/tmp/claude-0/s/678153769850/scratchpad/vivah/'
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
c = open(S + 'content.html').read()
parts = re.split(r'(?=<h2 id="s\d+">)', c)
intro = re.sub(r'<table class="toc">.*?</table>', '', parts[0], flags=re.S)
toc = re.findall(r'<tr><td>(\d+)\.</td><td><a href="#s\d+">(.*?)</a></td><td><a href="#s\d+">(.*?)</a></td></tr>', parts[0])
secs = parts[1:]
if len(secs) == 19:  # closing "शुभं भवतु" belongs to the last vidhi
    secs[17] += secs[18]; secs = secs[:18]
assert len(secs) == len(toc) == 18, (len(secs), len(toc))
views = []
for n, s in enumerate(secs, 1):
    s = re.sub(r'<h2 id="s\d+">', '<h2>', s, count=1)
    views.append('<section class="view rd" id="v%d" hidden><div class="pg">%s</div></section>' % (n, s))
tiles = ''.join('<a class="tile" href="#v%s"><span class="n">%s</span><span class="hi">%s</span><span class="en">%s</span></a>' % (n, n, hi, en) for n, en, hi in toc)
titles = {('v%s' % n): hi for n, en, hi in toc}

html = '''<!DOCTYPE html>
<html lang="hi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>वैदिक विवाह पद्धति · Niyati ग्रंथालय</title>
<link rel="icon" href="icon-192.png" type="image/png">
<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#5c0f12">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="विवाह पद्धति">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<link rel="apple-touch-icon" href="icon-192.png">
<link href="https://fonts.googleapis.com/css2?family=Hind+Vadodara:wght@400;500;600;700&family=Noto+Serif+Devanagari:wght@400;600;700&family=Yatra+One&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light;--bg:#f4e6cc;--paper:#fffaf2;--ink:#2b1a12;--mute:#6e5a4c;--maroon:#7a1f1f;--deep:#5c0f12;--gold:#b07a1c;--gu:#9a3a0a;--line:#e8d4b4;--fs:1}
*{box-sizing:border-box;min-width:0}
[hidden]{display:none!important}
html{scroll-padding-top:76px}
body{margin:0;background:var(--bg);color:var(--ink);font:calc(18px*var(--fs))/1.7 "Noto Serif Devanagari","Hind Vadodara",serif;overflow-x:clip;padding-bottom:env(safe-area-inset-bottom)}
.bar{position:sticky;top:0;z-index:20;display:flex;align-items:center;gap:6px;padding:calc(8px + env(safe-area-inset-top)) 10px 8px;background:linear-gradient(#6e1418,#5c0f12);color:#f6deb0;box-shadow:0 3px 12px rgba(40,0,0,.35)}
.bar .t{flex:1;text-align:center;font:400 20px/1.2 "Yatra One",serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.btn{min-width:44px;height:40px;border:1px solid rgba(246,222,176,.45);background:rgba(255,255,255,.06);color:#f6deb0;border-radius:10px;font:600 15px "Hind Vadodara",sans-serif;cursor:pointer}
.btn:focus-visible,.tile:focus-visible,.nav a:focus-visible{outline:3px solid #e8a33c;outline-offset:2px}
.home{max-width:900px;margin:0 auto;padding:16px 14px 90px}
.cover{display:block;width:min(420px,78%);margin:6px auto 14px;border-radius:12px;box-shadow:0 12px 30px rgba(60,10,0,.35)}
.intro{background:var(--paper);border:1px solid var(--line);border-radius:14px;padding:12px 14px;margin-bottom:16px}
.intro p{margin:.15em 0}.c{text-align:center}.orn{text-align:center;color:var(--gold)}
.resume{display:block;text-align:center;margin:0 0 14px;padding:12px;border-radius:12px;background:var(--maroon);color:#fff3dc;text-decoration:none;font:600 16px "Hind Vadodara",sans-serif}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,250px),1fr));gap:10px}
.tile{display:grid;grid-template-columns:44px 1fr;grid-template-rows:auto auto;column-gap:10px;align-items:center;padding:12px;border-radius:14px;background:var(--paper);border:1px solid var(--line);border-left:5px solid var(--gold);text-decoration:none;color:var(--ink);box-shadow:0 4px 12px rgba(80,30,0,.08);transition:transform .15s}
.tile:active{transform:scale(.98)}
.tile .n{grid-row:1/3;width:40px;height:40px;border-radius:50%;display:grid;place-items:center;background:var(--maroon);color:#f6deb0;font:700 16px "Hind Vadodara",sans-serif}
.tile .hi{font:600 18px/1.3 "Noto Serif Devanagari",serif;color:var(--maroon)}
.tile .en{font:500 14px/1.3 "Hind Vadodara",sans-serif;color:var(--mute)}
.rd{max-width:860px;margin:0 auto;padding:12px 10px 100px}
.pg{background:var(--paper);border:1px solid var(--line);border-radius:14px;padding:clamp(14px,4vw,36px)}
.pg p{margin:.35em 0;overflow-wrap:anywhere}
h2{font-family:"Yatra One",serif;font-weight:400;color:var(--maroon);text-align:center;font-size:calc(30px*var(--fs));margin:.2em 0 .5em}
.wl{display:flex;flex-wrap:wrap;gap:6px 12px;margin:.5em 0 .9em}
.w{display:inline-flex;flex-direction:column;line-height:1.3}
.w .en{font:600 calc(18px*var(--fs))/1.3 "Hind Vadodara",system-ui,sans-serif;color:var(--ink)}
.w .gu{font:500 calc(15px*var(--fs))/1.4 "Hind Vadodara",sans-serif;color:var(--gu)}
.box{white-space:pre-line;overflow-wrap:anywhere;margin:1em 0;padding:16px 18px;border-left:5px solid var(--gold);background:#fff1d6;border-radius:10px;color:var(--maroon);font-size:calc(19px*var(--fs));line-height:1.85}
.nav{position:fixed;left:0;right:0;bottom:0;z-index:20;display:flex;gap:8px;align-items:center;padding:8px 10px calc(8px + env(safe-area-inset-bottom));background:rgba(92,15,18,.97);color:#f6deb0}
.nav a{flex:1 1 0;min-width:0;text-align:center;padding:10px 6px;border-radius:10px;border:1px solid rgba(246,222,176,.45);color:#f6deb0;text-decoration:none;font:600 15px "Hind Vadodara",sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.nav a[aria-disabled=true]{opacity:.35;pointer-events:none}
.nav .pos{flex:none;font:600 14px "Hind Vadodara",sans-serif;padding:0 4px}
.install{display:none;margin:14px auto 0;padding:10px 16px;border-radius:24px;border:1px solid var(--maroon);background:none;color:var(--maroon);font:600 15px "Hind Vadodara",sans-serif}
.nbar{display:none!important}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
</style>
</head>
<body>
<header class="bar"><button class="btn" id="home" aria-label="मुखपृष्ठ">⌂</button><div class="t" id="ttl">वैदिक विवाह पद्धति</div><button class="btn" id="minus" aria-label="अक्षर छोटे">अ−</button><button class="btn" id="plus" aria-label="अक्षर बड़े">अ+</button></header>
<section class="view home" id="v0">
<img class="cover" src="cover.jpg" alt="Vedic Vivah Paddhati — Acharya Hinalbhai Bhogayata">
<a class="resume" id="resume" href="#v1" hidden></a>
<div class="grid">__TILES__</div>
<div class="intro">__INTRO__</div>
<p class="c"><button class="install" id="inst">📲 फ़ोन में ऐप की तरह जोड़ें</button></p>
<p class="c" style="font-size:14px;color:var(--mute)"><a href="../" style="color:var(--maroon)">📚 ग्रंथालय</a> · <a href="../../portal.html" style="color:var(--maroon)">Pandit Portal</a></p>
</section>
__VIEWS__
<nav class="nav" id="nav" hidden><a id="prev" href="#">← पिछली</a><span class="pos" id="pos"></span><a id="next" href="#">अगली →</a></nav>
<script>
{
const T=__TITLES__, N=18;
const $=id=>document.getElementById(id);
let fs=1;try{fs=parseFloat(localStorage.getItem('vv-fs'))||1}catch(e){}
const setFs=v=>{fs=Math.min(1.6,Math.max(.8,v));document.documentElement.style.setProperty('--fs',fs);try{localStorage.setItem('vv-fs',fs)}catch(e){}};
setFs(fs);
$('minus').onclick=()=>setFs(fs-.1);$('plus').onclick=()=>setFs(fs+.1);
$('home').onclick=()=>{location.hash='v0'};
function show(){
  const m=location.hash.match(/^#v(\\d+)$/);let n=m?+m[1]:0;if(n<0||n>N)n=0;
  document.querySelectorAll('.view').forEach(v=>v.hidden=v.id!=='v'+n);
  $('ttl').textContent=n?T['v'+n]:'वैदिक विवाह पद्धति';
  $('nav').hidden=!n;
  if(n){$('pos').textContent=n+' / '+N;
    $('prev').href='#v'+(n-1);$('prev').setAttribute('aria-disabled',n===1);
    $('next').href='#v'+(n+1);$('next').setAttribute('aria-disabled',n===N);
    $('prev').textContent=n>1?'← '+T['v'+(n-1)]:'← पिछली';$('next').textContent=n<N?T['v'+(n+1)]+' →':'अगली →';
    try{localStorage.setItem('vv-last',n)}catch(e){}}
  else{let l=0;try{l=+localStorage.getItem('vv-last')||0}catch(e){}
    const r=$('resume');if(l){r.hidden=false;r.href='#v'+l;r.textContent='▶ जहाँ छोड़ा था वहीं से — '+l+'. '+T['v'+l]}}
  window.scrollTo(0,0);
}
window.addEventListener('hashchange',show);show();
document.addEventListener('keydown',e=>{const m=location.hash.match(/^#v(\\d+)$/);const n=m?+m[1]:0;if(!n)return;
  if(e.key==='ArrowRight'&&n<N)location.hash='v'+(n+1);if(e.key==='ArrowLeft'&&n>1)location.hash='v'+(n-1);});
let dp=null;window.addEventListener('beforeinstallprompt',e=>{e.preventDefault();dp=e;$('inst').style.display='inline-block'});
$('inst').onclick=async()=>{if(dp){dp.prompt();dp=null;$('inst').style.display='none'}};
if('serviceWorker' in navigator&&location.protocol==='https:')navigator.serviceWorker.register('sw.js').catch(()=>{});
}
</script>
</body>
</html>
'''
html = html.replace('__TILES__', tiles).replace('__INTRO__', intro).replace('__VIEWS__', '\n'.join(views)).replace('__TITLES__', json.dumps(titles, ensure_ascii=False))
open(OUT + '/index.html', 'w').write(html)
man = {"name": "वैदिक विवाह पद्धति", "short_name": "विवाह पद्धति", "start_url": "./", "scope": "./", "display": "standalone",
       "background_color": "#f4e6cc", "theme_color": "#5c0f12", "lang": "hi",
       "icons": [{"src": "icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable"}]}
open(OUT + '/manifest.webmanifest', 'w').write(json.dumps(man, ensure_ascii=False, indent=1))
print('ok', len(html))
