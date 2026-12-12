#!/usr/bin/env python3
"""Pandit Portal layout refresh (portal.html, gh-pages). Idempotent; only changes layout/CSS — the encrypted link list is untouched.
Order after unlock: header → Guru ji blessing strip → greeting/acharya → apps grid → search → sankalp panchang (fold) → folders.
Usage: portal2.py <gh-pages worktree>"""
import sys, re, os, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gurucard
G = sys.argv[1]
f = f'{G}/portal.html'
s = open(f, encoding='utf-8').read()
if not os.path.exists(f'{G}/granthalaya/guruji-cutout.webp'):
    shutil.copyfile(f'{G}/granthalaya/markandeya-pujan/guruji-cutout.webp', f'{G}/granthalaya/guruji-cutout.webp')

CSS = r'''<!--p2--><style>.greet .pach{align-items:flex-end!important}.greet .pach img{width:min(150px,36vw)!important;height:auto!important;aspect-ratio:420/589;object-fit:contain!important;object-position:center bottom;background:radial-gradient(58% 42% at 50% 30%,rgba(255,206,110,.6),rgba(255,206,110,0) 72%);-webkit-mask-image:linear-gradient(#000 80%,transparent 99%);mask-image:linear-gradient(#000 80%,transparent 99%);filter:drop-shadow(0 6px 14px rgba(0,0,0,.4))!important;margin-bottom:-1.4rem}
#portal[style*="block"]{display:flex!important;flex-direction:column}
#portal .hero{display:contents}
#portal .top{order:0}#portal .gk{order:1}#portal .greet{order:2;margin-bottom:1rem}
#list{display:contents}
#portal .main{order:3}#portal .search input{min-width:0;width:100%}#portal .search{order:4}#portal .pskp{order:5;margin-bottom:1.2rem}
#list>.sec,#list>.folders,#list>.fpanel{order:6}#portal .empty{order:7}#portal .foot{order:8}
.gvbp{display:flex;align-items:center;justify-content:center;gap:12px;width:fit-content;max-width:100%;margin:0 auto 1rem;padding:7px 16px 7px 8px;border-radius:999px;background:linear-gradient(90deg,rgba(241,207,115,.10),rgba(241,207,115,.22),rgba(241,207,115,.10));border:1px solid var(--line)}
.gvbp .gi{width:50px;height:50px;flex:none;border-radius:50%;overflow:hidden;background:radial-gradient(circle at 50% 40%,#fff6dc,#e7b86a);box-shadow:0 0 0 2px var(--gl),0 0 14px rgba(241,207,115,.4)}
.gvbp .gi img{width:100%;height:100%;object-fit:cover;object-position:50% 8%;display:block}
.gvbp small{display:block;font:600 .78rem/1.3 'Tiro Devanagari Hindi',serif;color:var(--gl);letter-spacing:.03em}
.gvbp b{display:block;font:400 1rem/1.3 'Yatra One',serif;color:#fff3dc}
.greet{border-color:rgba(241,207,115,.4)!important;background:linear-gradient(140deg,rgba(255,255,255,.10),rgba(255,255,255,.04))!important}
.pach{align-items:flex-end!important}.pach img{border-radius:0!important;width:108px!important;height:136px!important;object-fit:cover;object-position:50% 0;filter:drop-shadow(0 6px 12px rgba(0,0,0,.45))!important;background:radial-gradient(60% 55% at 50% 40%,rgba(255,200,110,.45),rgba(255,200,110,0) 70%)}.pach>div{padding-bottom:.4rem}.pach .an{font-size:1.2rem!important}.pach .an:before{content:"रचयिता";display:block;font:600 .7rem/1.4 Poppins,sans-serif;letter-spacing:.14em;color:#c9a97a;opacity:.85;margin-bottom:.1rem}
#portal .main::before{content:"📱 आचार्यों के ऐप";grid-column:1/-1;font-family:'Tiro Devanagari Hindi',serif;color:var(--gl);font-size:1.1rem;margin-bottom:-.2rem}
#portal .main{grid-template-columns:repeat(auto-fill,minmax(150px,1fr))!important;gap:.8rem!important}
#portal .tile{display:block!important;text-align:center!important;padding:1.1rem .5rem 1rem!important}
#portal .tile .ic{width:64px!important;height:64px!important;margin:0 auto .55rem!important;border-radius:50%!important;font-size:2rem!important;box-shadow:0 0 0 2px var(--gl),0 8px 18px rgba(0,0,0,.35)!important}
#portal .tile b{font-size:1.2rem!important;line-height:1.25}
#portal .tile span{display:block;font-size:.72rem!important;margin-top:.15rem}
#portal .tile:nth-child(6n+1) .ic{background:linear-gradient(145deg,#ffb74d,#e65100)!important}
#portal .tile:nth-child(6n+2) .ic{background:linear-gradient(145deg,#ef5350,#8e1b16)!important}
#portal .tile:nth-child(6n+3) .ic{background:linear-gradient(145deg,#ba68c8,#6a1b9a)!important}
#portal .tile:nth-child(6n+4) .ic{background:linear-gradient(145deg,#4db6ac,#00695c)!important}
#portal .tile:nth-child(6n+5) .ic{background:linear-gradient(145deg,#81c784,#2e7d32)!important}
#portal .tile:nth-child(6n+6) .ic{background:linear-gradient(145deg,#7986cb,#283593)!important}
@media(max-width:520px){#portal .main{grid-template-columns:repeat(3,1fr)!important;gap:.6rem!important}#portal .tile{padding:.85rem .25rem .8rem!important}#portal .tile .ic{width:56px!important;height:56px!important;font-size:1.7rem!important}#portal .tile b{font-size:1.02rem!important}#portal .tile span{font-size:.64rem!important}}
.pskp>h3{display:flex;align-items:center;justify-content:center;gap:.5rem;cursor:pointer;margin:0!important;padding:.2rem 0;-webkit-tap-highlight-color:transparent;touch-action:manipulation}
.pskp>h3:after{content:"›";display:grid;place-items:center;width:28px;height:28px;border-radius:50%;background:rgba(241,207,115,.16);font-family:Poppins,sans-serif;font-size:1.3rem;transition:transform .3s}
.pskp.op>h3:after{transform:rotate(90deg)}
.pskp>h3:focus-visible{outline:2px solid var(--gl);outline-offset:4px;border-radius:8px}
.pskp:not(.op)>:not(h3):not(style){display:none!important}
.pskp.op>h3{margin-bottom:.6rem!important}
.folder{border-color:rgba(241,207,115,.35)!important}
.folder .fi{border-radius:50%!important;box-shadow:0 0 0 2px rgba(241,207,115,.6)}
</style><!--/p2-->'''

GV = '<!--p2g--><style>' + gurucard.css(dark=True, img='min(160px,42vw)') + '</style>' + gurucard.html('/granthalaya/guruji-cutout.webp') + '<!--/p2g-->'

JS = ('<!--p2j--><script>(function(){var P=document.getElementById("portal");if(P)[".search","#list","#empty",".foot"].forEach(function(q){var e=document.querySelector(q);if(e&&e.parentNode!==P)P.appendChild(e)});'
      'var h=document.querySelector(".pskp>h3");if(!h)return;var p=h.parentNode,K="portal-pskp";'
      'h.setAttribute("role","button");h.tabIndex=0;function set(o){p.classList.toggle("op",o);h.setAttribute("aria-expanded",o?"true":"false")}'
      'set(localStorage.getItem(K)==="1");function tg(){var o=!p.classList.contains("op");set(o);try{localStorage.setItem(K,o?"1":"0")}catch(e){}}'
      'h.addEventListener("click",tg);h.addEventListener("keydown",function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();tg()}})})();</script><!--/p2j-->')

s = re.sub(r'<!--p2-->.*?<!--/p2-->', '', s, flags=re.S)
s = re.sub(r'<!--p2g-->.*?<!--/p2g-->', '', s, flags=re.S)
s = re.sub(r'<!--p2j-->.*?<!--/p2j-->', '', s, flags=re.S)
s = s.replace('</head>', CSS + '\n</head>', 1)
s = s.replace('<div class="pach"><img src="/images/acharya-portal.webp"', '<div class="pach"><img src="/images/acharya-cutout.webp"', 1)
shutil.copyfile(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'acharya-cutout.webp'), f'{G}/images/acharya-cutout.webp')
assert '<div class="hero">' in s
s = s.replace('<div class="hero">', GV + '<div class="hero">', 1)
s = s.replace('</body>', JS + '\n</body>', 1)
# the panchang heading reads as a fold button
s = s.replace('<h3>📿 सङ्कल्प पञ्चाङ्ग · UK / India</h3>', '<h3>📿 आज का सङ्कल्प पञ्चाङ्ग · UK / India</h3>', 1)
open(f, 'w', encoding='utf-8').write(s)
print('portal2 ok', len(s))
