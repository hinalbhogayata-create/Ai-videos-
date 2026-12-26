#!/usr/bin/env python3
"""Redesign the body of granthalaya/index.html (Niyati Granthalaya, password-locked).
Keeps the lock, menu, PWA/auto-update head and the shared footer; replaces the page CSS and <div class="w"> content.
Usage: gindex2.py <gh-pages worktree>"""
import sys, re, shutil, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gurucard
G = sys.argv[1]
shutil.copyfile(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'acharya-cutout.webp'), f'{G}/images/acharya-cutout.webp')
for _b in ('granthalaya-banner.webp', 'granthalaya-banner-s.webp'):
    shutil.copyfile(os.path.join(os.path.dirname(os.path.abspath(__file__)), _b), f'{G}/granthalaya/{_b}')
_ID = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gicons')
os.makedirs(f'{G}/granthalaya/icons', exist_ok=True)
for _b in os.listdir(_ID):
    shutil.copyfile(os.path.join(_ID, _b), f'{G}/granthalaya/icons/{_b}')
ICON = {'sundarkand-katha/': 'hanuman', 'shrimad-bhagavad-gita/': 'gita', 'gita-pravachan-note/': 'gita-note', 'shrimad-bhagavat/': 'bhagavat', 'shrichakra-nityarchan/': 'shrichakra',
        'shrichakra-anukramanika/': 'shrichakra-krama', 'aaj-ka-panchang/': 'panchang', 'vivah-paddhati/': 'vivah', 'saptapadi/': 'saptapadi',
        'sanskar-paddhati/': 'sanskar', 'tulsi-vivah-pujan/': 'tulsi-vivah', 'dakshin-puja-paddhati/': 'dakshin', 'markandeya-pujan/': 'markandeya',
        'nitya-tarpan-vidhi/': 'tarpan', 'kharmas-video-script/': 'kharmas', 'tulsi-vivah-video-script/': 'tulsi-script', 'school-visit-guide/': 'school-guide',
        'flyers/': 'flyers', 'gujarati-font-demo/': 'gujarati-font'}
def fimg(k):
    return f'<span class="fi im"><img src="icons/f-{k}.webp" alt="" width="256" height="256" loading="lazy"></span>'
f = f'{G}/granthalaya/index.html'
s = open(f, encoding='utf-8').read()
if not os.path.exists(f'{G}/granthalaya/guruji-cutout.webp'):
    shutil.copyfile(f'{G}/granthalaya/markandeya-pujan/guruji-cutout.webp', f'{G}/granthalaya/guruji-cutout.webp')

CSS = r'''body{margin:0;min-height:100vh;font-family:Mukta,"Noto Sans Devanagari",sans-serif;color:#2b1a12;background-color:#f8eedb;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180' viewBox='0 0 180 180'%3E%3Cg fill='none' stroke='%23b8862b' stroke-opacity='.12'%3E%3Crect x='10' y='10' width='160' height='160'/%3E%3Cpath d='M10 63h160M10 117h160M63 10v160M117 10v160'/%3E%3Ccircle cx='90' cy='90' r='14'/%3E%3C/g%3E%3C/svg%3E")}
html{background:#f8eedb}
*{box-sizing:border-box;min-width:0}
.w{max-width:1040px;margin:0 auto;padding:14px 12px 40px;display:grid;gap:16px}
.gban{margin:0 0 14px;border-radius:22px;overflow:hidden;box-shadow:0 10px 28px rgba(60,8,14,.35);border:1px solid rgba(241,207,115,.55);line-height:0}.gban img{width:100%;height:auto;display:block}
.gtop{position:relative;overflow:hidden;border-radius:26px;padding:22px 18px;display:grid;grid-template-columns:minmax(0,150px) minmax(0,1fr);gap:18px;align-items:center;color:#fbe9c6;background:radial-gradient(90% 120% at 0% 0%,rgba(255,193,7,.35),transparent 60%),radial-gradient(90% 120% at 100% 100%,rgba(0,121,107,.4),transparent 60%),linear-gradient(120deg,#7a1520,#a8321b 55%,#5c0f12);border:2px solid #d9ad3c;box-shadow:inset 0 0 0 5px rgba(0,0,0,.18),inset 0 0 0 6px rgba(241,207,115,.6),0 12px 28px rgba(92,15,18,.25)}
.gtop:before{content:"";position:absolute;inset:0;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='60' height='60'%3E%3Cpath d='M30 4l6 20 20 6-20 6-6 20-6-20-20-6 20-6z' fill='%23ffe3a3' fill-opacity='.07'/%3E%3C/svg%3E");pointer-events:none}
.gtop svg{width:100%;height:auto;display:block;position:relative;filter:drop-shadow(0 6px 14px rgba(0,0,0,.4))}
.gtt{position:relative}
.gtt .k{margin:0;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#f8d9a0;font-size:14px}
.gtt h1{margin:2px 0 0;font:400 clamp(42px,10vw,66px)/1.05 "Yatra One",serif;color:#ffe08a;text-shadow:0 2px 0 #4a0a10,0 0 18px rgba(255,193,7,.3)}
.gtt p{margin:8px 0 0;color:#fff3dc;font-size:16.5px;line-height:1.5}
.gtt .lk{display:inline-flex;align-items:center;gap:6px;margin-top:10px;padding:4px 12px;border-radius:999px;background:rgba(255,227,163,.15);border:1px solid rgba(255,227,163,.45);font-size:14px;font-weight:600;color:#ffe3a3}
@media(max-width:560px){.gtop{grid-template-columns:1fr;text-align:center}.gtop svg{max-width:170px;margin:auto}}
.gvb{position:relative;overflow:hidden;text-align:center;padding:16px 12px;border-radius:24px;background:radial-gradient(120% 95% at 50% 30%,#fffaf0 0%,#f6e3b8 48%,#d9a85a 82%,#8a4a1c 100%);color:#5c0a0a;border:2px solid #d9ad3c;box-shadow:inset 0 0 0 4px #fffaf0,inset 0 0 0 5px #d9ad3c}
.gvb img{width:min(240px,58vw);height:auto;display:block;margin:auto}
.gvs{margin:6px 0 0;font:600 clamp(14px,3.2vw,17px)/1.5 "Tiro Devanagari Sanskrit",serif;color:#6b2a10}
.gvs b{display:block;font:400 clamp(21px,4.8vw,28px)/1.3 "Yatra One",serif;color:#7a1508}
.gvk{margin:2px 0 0;font:400 clamp(17px,4vw,23px)/1.3 "Yatra One",serif;color:#7a1508}
.aban{display:flex;align-items:center;gap:16px;border-radius:24px;padding:16px;background:linear-gradient(110deg,#fff8e7,#fde7b8 55%,#f3c97a);border:2px solid #d9ad3c;box-shadow:inset 0 0 0 4px #fffaf0,inset 0 0 0 5px rgba(217,173,60,.6)}
.aban img{width:100px;height:100px;border-radius:50%;object-fit:cover;object-position:top;border:4px solid #fff;box-shadow:0 0 0 3px #d9ad3c,0 6px 14px rgba(92,15,18,.25);flex:none;background:#f6e3b8}
.aban small{display:block;color:#c43e00;font-weight:700;letter-spacing:.04em}
.aban b{display:block;font:400 clamp(22px,5vw,30px)/1.25 "Yatra One",serif;color:#7a1508}
.aban span{display:block;font-size:14.5px;color:#6b3a1a;line-height:1.45}
.sec{background:#fffdf8;border:1px solid #e3c88f;border-radius:22px;padding:16px 14px;box-shadow:inset 0 0 0 4px #fffdf8,inset 0 0 0 5px rgba(217,173,60,.4),0 6px 18px rgba(92,15,18,.07)}
.sec>h2{display:flex;align-items:center;gap:10px;margin:0 0 12px;font:400 23px/1.25 "Yatra One",serif;color:var(--sc,#7a1520);padding-bottom:8px;border-bottom:1px dashed color-mix(in srgb,var(--sc,#7a1520) 45%,transparent)}
.sec>h2 i{font-style:normal;width:38px;height:38px;flex:none;border-radius:50%;display:grid;place-items:center;font-size:20px;background:var(--sc,#7a1520);box-shadow:0 0 0 2px #f1cf73}
.sec>p.in{margin:-4px 0 12px;color:#6e5a4c}
.svc{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,150px),1fr));gap:10px}
.svc div{border-radius:16px;padding:12px;background:linear-gradient(160deg,color-mix(in srgb,var(--c) 14%,#fff),#fff);border:1px solid color-mix(in srgb,var(--c) 40%,#fff);text-align:center}
.svc em{font-style:normal;font-size:28px;display:block}
.svc b{display:block;color:var(--c);font-size:16px;line-height:1.3;margin-top:2px}.svc small{display:block;color:#6e5a4c;font-size:13px;line-height:1.35;margin-top:2px}
.fold{margin:0 0 10px;border-radius:18px;background:linear-gradient(180deg,color-mix(in srgb,var(--oc) 7%,#fff),#fff);border:1px solid color-mix(in srgb,var(--oc) 35%,#ead9b9);box-shadow:0 4px 12px rgba(92,15,18,.06);overflow:hidden}
.fold>summary{list-style:none;display:flex;align-items:center;gap:12px;padding:12px 14px;cursor:pointer;min-height:68px;-webkit-tap-highlight-color:transparent;touch-action:manipulation}
.fold>summary::-webkit-details-marker{display:none}
.fold>summary:focus-visible{outline:3px solid #d9ad3c;outline-offset:-3px;border-radius:18px}
.fold .fi{width:52px;height:52px;flex:none;border-radius:14px;display:grid;place-items:center;font-size:26px;background:linear-gradient(145deg,color-mix(in srgb,var(--oc) 75%,#fff),var(--oc));box-shadow:0 0 0 3px #f6e3b8,0 4px 10px color-mix(in srgb,var(--oc) 40%,transparent);position:relative}
.fold .fi:after{content:"";position:absolute;left:8px;top:-5px;width:20px;height:9px;border-radius:5px 5px 0 0;background:color-mix(in srgb,var(--oc) 80%,#fff);z-index:-1}
.fold .ft{flex:1}.fold .ft b{display:block;font:400 1.22rem/1.3 "Yatra One",serif;color:var(--oc)}.fold .ft small{display:block;color:#6e5a4c;font-size:.88rem;line-height:1.35;margin-top:2px}
.fold .fc{flex:none;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;font-size:24px;line-height:1;color:var(--oc);background:color-mix(in srgb,var(--oc) 12%,#fff);transition:transform .3s}
.fold[open]>summary .fc{transform:rotate(90deg)}
.fold[open]>summary{border-bottom:1px dashed color-mix(in srgb,var(--oc) 40%,transparent)}
.fold>.grid,.fold>.svc,.fold>.in{padding:12px}.fold>.in{margin:0;padding-bottom:0;color:#6e5a4c}
.fold[open]>.grid,.fold[open]>.svc{animation:gop .35s ease}
@keyframes gop{from{opacity:0;transform:translateY(-6px)}}
.fold.hid{display:none}
.svf{margin:0;border:0;box-shadow:none;background:transparent}
.svf>summary{padding:4px 2px}
.fhint{margin:4px 0 0;text-align:center;color:#8a6a4c;font-size:.88rem}
.sv{border-radius:16px;background:linear-gradient(160deg,color-mix(in srgb,var(--c) 12%,#fff),#fff);border:1px solid color-mix(in srgb,var(--c) 40%,#fff);overflow:hidden}
.sv>summary{list-style:none;display:flex;align-items:center;gap:10px;padding:10px 12px;cursor:pointer;min-height:60px;touch-action:manipulation}
.sv>summary::-webkit-details-marker{display:none}.sv>summary:focus-visible{outline:3px solid #d9ad3c;outline-offset:-3px}
.sv em{font-style:normal;font-size:26px;flex:none}.sv span{flex:1}.sv b{display:block;color:var(--c);font-size:16px;line-height:1.3}.sv small{display:block;color:#6e5a4c;font-size:13px;line-height:1.35}
.sv i{font-style:normal;flex:none;width:28px;height:28px;border-radius:50%;display:grid;place-items:center;color:#fff;background:var(--c);font-size:15px;transition:transform .3s}
.sv[open] i{transform:rotate(45deg)}
.sv ul{margin:0;padding:4px 14px 12px 34px;display:grid;gap:4px;animation:gop .3s ease}.sv li{color:#3d2a1e;line-height:1.45}.sv li::marker{color:var(--c)}
.svc{grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr))!important;align-items:start}
.tools{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,140px),1fr));gap:10px}
.tool{display:grid;justify-items:center;gap:6px;text-align:center;padding:14px 8px;border-radius:18px;text-decoration:none;color:#fff;background:linear-gradient(160deg,var(--c),color-mix(in srgb,var(--c) 70%,#000));box-shadow:0 6px 14px color-mix(in srgb,var(--c) 35%,transparent);transition:transform .15s}
.tool:active{transform:scale(.97)}.tool:focus-visible{outline:3px solid #d9ad3c;outline-offset:3px}
.tool em{font-style:normal;font-size:30px;width:56px;height:56px;border-radius:50%;display:grid;place-items:center;background:rgba(255,255,255,.18);box-shadow:0 0 0 2px rgba(255,227,163,.7)}
.tool b{font-size:16px;line-height:1.25}.tool small{font-size:12.5px;opacity:.9}
.srch{display:flex;align-items:center;gap:8px;background:#fff;border:2px solid #d9ad3c;border-radius:999px;padding:4px 14px;margin-bottom:12px}
.srch input{flex:1;border:0;outline:0;font:inherit;font-size:16px;min-height:42px;background:transparent;color:#2b1a12}
.orn{display:flex;align-items:center;gap:.7rem;color:var(--oc,#7a1520);margin:16px 0 10px;font:400 1.2rem "Yatra One",serif}
.orn:before,.orn:after{content:"";flex:1;height:1px;background:linear-gradient(90deg,transparent,color-mix(in srgb,var(--oc,#7a1520) 60%,transparent),transparent)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,400px),1fr));gap:12px}
.bk{position:relative;display:flex;gap:14px;align-items:center;background:#fff;color:#2b1a12;border-radius:18px;padding:14px;text-decoration:none;border:1px solid #ead9b9;border-left:6px solid var(--oc,#c43e00);box-shadow:0 6px 16px rgba(92,15,18,.08);transition:transform .2s,box-shadow .2s}
.bk:hover{transform:translateY(-3px);box-shadow:0 12px 26px rgba(92,15,18,.16)}.bk:focus-visible{outline:3px solid #d9ad3c;outline-offset:3px}
.bk .i{font:400 22px "Yatra One",serif;color:#fff;width:58px;height:58px;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle at 35% 30%,color-mix(in srgb,var(--oc,#c43e00) 70%,#fff),var(--oc,#c43e00));box-shadow:0 0 0 3px #f1cf73;flex:none}
.bk b{display:block;color:#5c0f12;font-size:1.2rem;line-height:1.3}.bk small{display:block;color:#6e5a4c;line-height:1.45;margin-top:.2rem}
.tg{display:inline-block;margin:.45rem .3rem 0 0;padding:.05rem .55rem;border-radius:20px;font-size:.78rem;font-weight:600;background:#fbe3c4;color:#8a3a06}
.tg.app{background:#e4f1e4;color:#225c22}
.grid.hid,.orn.hid,.bk.hid{display:none}
.how ol{margin:0;padding-left:1.3em;display:grid;gap:6px}.how li::marker{color:#c43e00;font-weight:700}
.foot{text-align:center;margin-top:6px;color:#6e5a4c;font-size:.95rem}.foot b{display:block;font:400 1.3rem "Yatra One",serif;color:#7a1520;margin-bottom:.3rem}
'''+gurucard.css(img='min(190px,48vw)')+r'''
.aban{padding:12px 16px!important;background:linear-gradient(110deg,#fffaf2,#fbefd6)!important;box-shadow:none!important;border:1px solid #e3c88f!important}
.aban img{width:84px!important;height:84px!important;border-width:3px!important}
.aban small{font-size:12px!important;font-weight:600!important;color:#a07a50!important;letter-spacing:.12em!important}
.aban b{font-size:clamp(19px,5vw,23px)!important}.aban span{font-size:13.5px!important;opacity:.85}
.aban{position:relative;overflow:hidden;align-items:center!important;padding:10px 6px 0 16px!important;min-height:150px;flex-direction:row-reverse!important;text-align:left}
.aban img{align-self:flex-end;width:118px!important;height:148px!important;object-fit:cover;object-position:50% 0;border-radius:0!important;border:0!important;box-shadow:none!important;background:radial-gradient(60% 55% at 50% 40%,rgba(255,214,140,.55),rgba(255,214,140,0) 70%)!important;filter:drop-shadow(0 4px 8px rgba(92,15,18,.22));animation:none!important}
.aban>div{padding-bottom:10px}
@media(prefers-reduced-motion:no-preference){
.gtop .pet{transform-origin:100px 100px;animation:gsp 70s linear infinite}
.gtop .fl{transform-box:fill-box;transform-origin:50% 100%;animation:gfl 1.4s ease-in-out infinite alternate}
.gk .gkp img{animation:gflo 6s ease-in-out infinite}
.aban img{animation:ghal 3.5s ease-in-out infinite}
.rv{opacity:0;transform:translateY(16px);transition:opacity .6s ease,transform .6s cubic-bezier(.2,.7,.2,1)}.rv.in{opacity:1;transform:none}}
@keyframes gsp{to{transform:rotate(360deg)}}
@keyframes gfl{to{transform:scale(.88,1.12)}}
@keyframes gflo{50%{transform:translateY(-5px)}}
@keyframes ghal{50%{box-shadow:0 0 0 3px #d9ad3c,0 0 0 10px rgba(241,207,115,.3)}}
@media(prefers-reduced-motion:reduce){.bk,.tool{transition:none}}
.fold .fi.im{width:88px;height:88px;border-radius:50%;margin:0;background:none;box-shadow:0 8px 18px color-mix(in srgb,var(--oc) 40%,transparent)}
.fold .fi.im:after{display:none}
.fi.im img,.bk .i.im img{width:100%;height:100%;display:block;border-radius:50%}
.bk .i.im{width:84px;height:84px;background:none;box-shadow:0 6px 14px rgba(92,15,18,.25)}
.bk:active .i.im,.fold>summary:active .fi.im{transform:scale(.96)}
.gban{position:relative;margin:4px 0 16px;padding:7px;border-radius:28px;line-height:normal;overflow:visible;border:0;background:linear-gradient(135deg,#f9e4a0,#c9921f 30%,#fff1c2 50%,#b8801a 70%,#f6d77c);box-shadow:0 0 0 2px #7a1520,0 0 26px rgba(241,190,70,.6),0 14px 30px rgba(92,15,18,.35)}
.gban img{border-radius:22px;box-shadow:inset 0 0 0 1px rgba(0,0,0,.2)}
.gcap{margin:6px 2px 1px;text-align:center;color:#4a0a0e;line-height:1.4}
.gcap span{display:block;font-size:clamp(13.5px,3.6vw,15.5px);font-weight:600}
.gcap b{display:inline-block;margin-top:5px;padding:3px 12px;border-radius:999px;background:#7a1520;color:#fbe9c6;font-size:clamp(12.5px,3.3vw,14px);font-weight:600}
@media(prefers-reduced-motion:no-preference){.gban{animation:gbg 4s ease-in-out infinite}}
@keyframes gbg{50%{box-shadow:0 0 0 2px #7a1520,0 0 40px rgba(241,190,70,.85),0 14px 30px rgba(92,15,18,.35)}}
.fold{margin:0 0 14px;border-radius:22px;border-width:2px;box-shadow:0 8px 20px rgba(92,15,18,.10)}
.fold>summary{min-height:96px;padding:16px;gap:16px;background:linear-gradient(115deg,color-mix(in srgb,var(--oc) 16%,#fff),#fff 70%)}
.fold .fi{width:72px;height:66px;border-radius:8px 18px 18px 18px;font-size:36px;margin-top:8px}
.fold .fi:after{left:0;top:-9px;width:34px;height:14px;border-radius:8px 8px 0 0;z-index:0;background:color-mix(in srgb,var(--oc) 65%,#fff)}
.fold .ft b{font-size:clamp(1.4rem,5.6vw,1.75rem);line-height:1.25}
.fold .ft small{font-size:clamp(.98rem,3.8vw,1.08rem);margin-top:4px}
.fold .fc{width:44px;height:44px;font-size:30px;color:#fff;background:var(--oc)}
.fold>.grid,.fold>.tools,.fold>.svc,.fold>.in{padding:14px}
.fold>.tools{padding:14px}
.svf{margin:0;border:0;box-shadow:none;background:transparent}.svf>summary{padding:6px 2px;background:transparent}
.bk{padding:16px;gap:16px;min-height:96px}
.bk .i{width:66px;height:66px;font-size:26px}
.bk b{font-size:clamp(1.25rem,5vw,1.45rem)}.bk small{font-size:clamp(1rem,3.9vw,1.08rem)}
.tg{font-size:.9rem;padding:.12rem .65rem}
.tool b{font-size:18px}.tool small{font-size:14px}.tool em{width:64px;height:64px;font-size:34px}
.fhint{font-size:1rem}'''

def pet():
    import math
    out = ''
    for i in range(24):
        a = math.radians(i * 15); x = 100 + 88 * math.sin(a); y = 100 - 88 * math.cos(a)
        out += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="5" ry="11" transform="rotate({i*15} {x:.1f} {y:.1f})" fill="{["#ff8f00","#ffd54f","#e53935"][i%3]}"/>'
    return out
EMB = ('<svg viewBox="0 0 200 200" aria-hidden="true"><circle cx="100" cy="100" r="99" fill="#3a070c"/><g class="pet">' + pet() + '</g>'
       '<circle cx="100" cy="100" r="76" fill="#fbf0d8" stroke="#f1cf73" stroke-width="3"/>'
       '<path d="M52 128c18-8 34-8 48 2 14-10 30-10 48-2V78c-18-8-34-8-48 2-14-10-30-10-48-2z" fill="#fff" stroke="#7a1520" stroke-width="3" stroke-linejoin="round"/>'
       '<path d="M100 80v50" stroke="#7a1520" stroke-width="3"/><path d="M60 90c12-4 22-4 32 1M60 102c12-4 22-4 32 1M60 114c12-4 22-4 32 1M108 91c10-5 20-5 32-1M108 103c10-5 20-5 32-1M108 115c10-5 20-5 32-1" stroke="#c9a14e" stroke-width="2" fill="none"/>'
       '<text x="100" y="66" text-anchor="middle" font-size="26" font-family="serif" fill="#c43e00">ॐ</text>'
       '<g transform="translate(100 150)"><path d="M-18 4h36c-3 8-10 12-18 12s-15-4-18-12z" fill="#c9861f"/><path class="fl" d="M0-18c5 7 7 12 0 18c-7-6-5-11 0-18z" fill="#ffb300"/></g></svg>')

def card(href, icon, title, sub, tags):
    t = ''.join('<span class="tg%s">%s</span>' % (' app' if x in ('ऐप', 'मुहूर्त') else '', x) for x in tags)
    ic = f'<span class="i im"><img src="icons/{ICON[href]}.webp" alt="" width="256" height="256" loading="lazy"></span>' if href in ICON else f'<span class="i">{icon}</span>'
    return f'<a class="bk" href="{href}">{ic}<span><b>{title}</b><small>{sub}</small>{t}</span></a>'

GROUPS = [
 ('shastra', '📖', 'शास्त्र, पुराण एवं कथा', 'गीता · भागवत · सुन्दरकाण्ड', '#7b1fa2', [
   card('shrimad-bhagavad-gita/', 'गी', 'श्रीमद्भगवद्गीता प्रवचन पोथी', '॥ गुरु कृपा ही केवलम् ॥ · परम पूज्य डॉ. नरेंद्र कुमार पंड्या जी · 18 अध्याय · प्रसंग, प्रमुख श्लोक-अर्थ, कथा-दृष्टान्त, धार्मिक · आधुनिक · वैज्ञानिक महत्व', ['ऐप', 'ऑफ़लाइन', '18 अध्याय']),
   card('gita-pravachan-note/', 'प्र', 'श्रीमद्भगवद्गीता प्रवचन-नोट (विस्तृत)', 'प्रवचन हेतु विस्तृत टिप्पणियाँ · भूमिका, अध्याय-सार, कथा-दृष्टान्त', ['लेख']),
   card('shrimad-bhagavat/', 'भा', 'श्रीमद् भागवत सप्ताह अध्ययन', 'श्रीमद् भागवत महापुराण · 7 दिवस की सप्ताह कथा · मंगलाचरण, स्तोत्र, श्लोक, भावार्थ, कथा, उदाहरण', ['ऐप', 'ऑफ़लाइन', '7 दिवस']),
   card('sundarkand-katha/', 'सुं', 'श्री सुन्दरकाण्ड कथा', 'किष्किन्धा काण्ड से प्रारम्भ · 38 प्रसंग · चौपाई, भावार्थ, कथा, वाल्मीकि रामायण के श्लोक-प्रमाण · हिन्दी · English · ગુજરાતી', ['ऐप', 'ऑफ़लाइन', '3 भाषा'])]),
 ('nitya', '🪔', 'नित्य कर्म एवं उपासना', 'श्रीचक्र अर्चन · संकल्प', '#c99700', [
   card('shrichakra-nityarchan/', 'श्री', 'श्रीचक्र नित्यार्चन विधि', 'श्री विद्या नित्य कर्म · परम पूज्य डॉ. नरेन्द्र कुमार पंड्या जी · ॥ गुरु कृपा ही केवलम् ॥', ['ऐप', 'ऑफ़लाइन']),
   card('shrichakra-anukramanika/', 'क्र', 'श्रीचक्र नित्यार्चन — चरण अनुक्रमणिका', 'नित्यार्चन के सभी चरण क्रम से · एक दृष्टि में', ['ऐप']),
   card('aaj-ka-panchang/', 'सं', 'सङ्कल्प पञ्चाङ्ग · UK / India', 'आज का संकल्प-वाक्य — समय के साथ अपने-आप बदलता है · मोबाइल होम-स्क्रीन पर लगाएँ', ['ऐप', 'ऑफ़लाइन'])]),
 ('vivah', '💍', 'विवाह एवं संस्कार', 'विवाह · सप्तपदी · षोडश संस्कार · तुलसी विवाह', '#b71c1c', [
   card('vivah-paddhati/', 'वि', 'वैदिक विवाह पद्धति', 'वर पूजन से आशीर्वाद तक 18 विधियाँ · हर अंग्रेज़ी शब्द के नीचे गुजराती उच्चारण', ['ऐप', 'ऑफ़लाइन', '18 विधियाँ']),
   card('saptapadi/', 'स', 'सप्तपदी — सात फेरे', 'पारस्कर गृह्यसूत्र मंत्र · वर-वधू के सात वचन · हिंदी / English', ['लेख']),
   card('sanskar-paddhati/', 'सं', 'संस्कार प्रयोग पद्धति', 'गर्भाधान से उपनयन-विवाह तक सभी संस्कार · नामकरण (नामाक्षर), अन्नप्राशन, कर्णवेध आदि · नियम, शुभ मुहूर्त व पूजा-विधि', ['ऐप', 'मुहूर्त', '19 संस्कार']),
   card('tulsi-vivah-pujan/', 'तु', 'तुलसी विवाह पूजन पद्धति (संस्कृत)', 'सामग्री, संकल्प, गणेश-कलश, षोडशोपचार, कन्यादान, मंगलाष्टक', ['लेख'])]),
 ('puja', '🔥', 'पूजा पद्धति एवं कर्मकाण्ड', 'दक्षिण भारतीय पूजा · मार्कण्डेय · तर्पण', '#c43e00', [
   card('nitya-tarpan-vidhi/', 'त', 'नित्य तर्पण विधि', 'सुगम याग विधान · संकल्प-पंचांग, देव-ऋषि-पितृ तर्पण, यम-भीष्म तर्पण, अर्घ्यदान', ['ऐप', 'नित्य']),
   card('dakshin-puja-paddhati/', 'द', 'दक्षिण भारतीय वैदिक पूजा पद्धति', 'महासंकल्प, पुरुषसूक्त, श्रीसूक्त, रुद्र (नमकम्–चमकम्), अय्यप्पा, सुब्रह्मण्य, वेङ्कटेश्वर, ललिता', ['ऐप', 'पंचांग सहित']),
   card('markandeya-pujan/', 'मा', 'मार्कण्डेय पूजन विधान', 'वर्षवृद्धि (जन्मदिन) · दीर्घायु व आरोग्य हेतु · षोडश देवता आवाहन, षोडशोपचार, मार्कण्डेय व षष्ठी प्रार्थना', ['ऐप', 'जन्मदिन'])]),
 ('sangrah', '🗂️', 'लेख, स्क्रिप्ट एवं फ़्लायर', 'वीडियो स्क्रिप्ट · मार्गदर्शिका · फ़्लायर', '#5d4037', [
   card('kharmas-video-script/', 'ख', 'खरमास (धनारक) — यूट्यूब वीडियो स्क्रिप्ट', 'कथा, नियम, शास्त्रीय प्रमाण · लगभग 8–10 मिनट', ['स्क्रिप्ट']),
   card('tulsi-vivah-video-script/', 'तु', 'तुलसी विवाह — वीडियो स्क्रिप्ट', 'तुलसी विवाह 2026 हेतु वीडियो स्क्रिप्ट', ['स्क्रिप्ट']),
   card('school-visit-guide/', 'S', 'Mandir School Visit Guide', 'स्कूल के बच्चों के मंदिर-भ्रमण हेतु मार्गदर्शिका · English', ['गाइड']),
   card('flyers/', '🎨', 'फ़्लायर संग्रह', 'सुप्रभात · गोपाष्टमी — PNG डाउनलोड करें', ['फ़्लायर']),
   card('gujarati-font-demo/', 'ગુ', 'Gujarati Font Demo', 'विवाह पद्धति के लिए गुजराती फ़ॉन्ट नमूना', ['नमूना'])])]
SERV = [('💍', '#b71c1c', 'वैदिक विवाह', 'सम्पूर्ण विधि · UK / India', ['सगाई / वाग्दान', 'गणेश स्थापना एवं मण्डप मुहूर्त', 'हल्दी, मेंहदी एवं ग्रह शान्ति', 'वर पूजन, कन्यादान, पाणिग्रहण', 'अग्नि परिक्रमा (फेरे)', 'हर विधि का अर्थ अंग्रेज़ी में भी']),
        ('🌺', '#c43e00', 'देव पूजा', 'गणेश, सत्यनारायण, लक्ष्मी, रुद्राभिषेक', ['गणेश पूजन', 'सत्यनारायण कथा', 'लक्ष्मी पूजन', 'रुद्राभिषेक', 'दुर्गा एवं हनुमान पूजन', 'मार्कण्डेय पूजन (जन्मदिन)']),
        ('🏠', '#00796b', 'गृह एवं व्यापार', 'गृह प्रवेश, वास्तु शान्ति, व्यापार आरम्भ', ['भूमि पूजन एवं शिलान्यास', 'गृह प्रवेश', 'वास्तु शान्ति', 'नये व्यापार / दुकान का आरम्भ', 'वाहन पूजन']),
        ('🔥', '#e65100', 'हवन एवं शान्ति', 'नवग्रह, महामृत्युञ्जय, शान्ति कर्म', ['नवग्रह शान्ति', 'महामृत्युञ्जय जप एवं हवन', 'चण्डी पाठ एवं हवन', 'ग्रह दोष शान्ति', 'आरोग्य एवं दीर्घायु हेतु अनुष्ठान']),
        ('👶', '#6a1b9a', 'षोडश संस्कार', 'नामकरण, अन्नप्राशन, मुण्डन, उपनयन', ['सीमन्तोन्नयन (गोद भराई)', 'नामकरण (नामाक्षर सहित)', 'अन्नप्राशन', 'मुण्डन एवं कर्णवेध', 'उपनयन (जनेऊ) एवं विद्यारम्भ']),
        ('📖', '#283593', 'पाठ एवं कथा', 'भागवत सप्ताह, गीता प्रवचन, सुन्दरकाण्ड', ['श्रीमद् भागवत सप्ताह', 'गीता प्रवचन', 'सुन्दरकाण्ड एवं रामायण पाठ', 'शिव महापुराण कथा', 'दुर्गा सप्तशती पाठ']),
        ('🪔', '#c99700', 'पर्व एवं उत्सव', 'दीपावली, नवरात्रि, शिवरात्रि', ['दीपावली लक्ष्मी पूजन', 'नवरात्रि एवं दुर्गा पूजा', 'महाशिवरात्रि', 'जन्माष्टमी', 'गणेश चतुर्थी']),
        ('🙏', '#5d4037', 'पितृ कार्य', 'श्राद्ध, तर्पण, नारायण बलि', ['श्राद्ध एवं पितृ पक्ष', 'तर्पण', 'नारायण बलि', 'अन्त्येष्टि एवं उत्तर क्रिया', 'पितृ दोष शान्ति']),
        ('🪐', '#1565c0', 'ज्योतिष', 'कुंडली, मुहूर्त, नामाक्षर', ['जन्म कुंडली एवं फलादेश', 'कुंडली मिलान', 'शुभ मुहूर्त', 'नामाक्षर', 'वर्षफल']),
        ('🧭', '#2e7d32', 'वास्तु परामर्श', 'नक्शा जाँच, PDF रिपोर्ट', ['घर / दुकान के नक्शे की जाँच', 'वास्तु विचार PDF रिपोर्ट', 'दिशा-दोष के शास्त्रीय उपाय', 'वास्तु शान्ति पूजा'])]
TOOLS = [('vastu/', '🧭', '#2e7d32', 'वास्तु विचार', 'नक्शा · PDF'), ('aaj-ka-panchang/', '🕉️', '#c43e00', 'सङ्कल्प पञ्चाङ्ग', 'आज का संकल्प'),
         ('/kundli/', '🪐', '#283593', 'कुंडली', 'जन्मपत्री'), ('/muhurat/', '📅', '#b71c1c', 'मुहूर्त', 'शुभ समय'), ('din-muhurat/', '🕰️', '#e65100', 'दिवस मुहूर्त', 'राहुकाल · चौघड़िया'), ('nirnay-sindhu/', '📜', '#8e1d29', 'निर्णय-सिन्धु', 'व्रत · मुहूर्त · प्रमाण'), ('/namkaran/', '👶', '#6a1b9a', 'नामकरण', 'नामाक्षर')]

body = '<div class="w">\n'
body += ('<section class="gban"><img src="granthalaya-banner.webp" srcset="granthalaya-banner-s.webp 836w, granthalaya-banner.webp 1672w" sizes="(max-width:900px) 100vw, 900px" '
         'width="1672" height="941" alt="नियति ग्रंथालय · Niyati Granthalaya · Digital Library" fetchpriority="high"><p class="gcap"><span>नियति का डिजिटल ग्रंथालय — पूजा पद्धति, संस्कार, कथा-ग्रंथ और आचार्यों के ऐप · बिना नेट के भी</span><b>🔒 केवल आमंत्रित आचार्यों हेतु · पासवर्ड से सुरक्षित</b></p></section>\n')
body += gurucard.html('guruji-cutout.webp') + '\n'
body += ('<section class="aban"><img src="../images/acharya-cutout.webp" alt="आचार्य श्री हिनलभाई भोगायता"><div><small>रचयिता · संचालक</small><b>आचार्य श्री हिनलभाई भोगायता</b>'
         '<span>M.A., B.Ed. · संस्कृत · धर्मशास्त्र · वैदिक कर्मकाण्ड</span><span>नियति — हिन्दू धार्मिक कार्य सेवा · UK / India</span></div></section>\n')
body += ('<section class="sec" style="--sc:#00796b"><details class="fold svf" data-k="apps" style="--oc:#00796b"><summary>'+fimg('apps')+'<span class="ft"><b>आचार्यों के ऐप</b>'
         f'<small>वास्तु · पञ्चाङ्ग · कुंडली · मुहूर्त · नामकरण · {len(TOOLS)} ऐप</small></span><span class="fc" aria-hidden="true">›</span></summary><div class="tools">')
body += ''.join(f'<a class="tool" href="{u}" style="--c:{c}"><em>{e}</em><b>{h}</b><small>{d}</small></a>' for u, e, c, h, d in TOOLS) + '</div></details></section>\n'
body += '<section class="sec" style="--sc:#7a1520" id="lib"><h2><i>📚</i>ग्रंथ एवं पद्धतियाँ</h2><label class="srch">🔍 <input id="gq" type="search" placeholder="ग्रंथ खोजें — जैसे विवाह, तर्पण, गीता…" aria-label="ग्रंथ खोजें"></label>'
for key, ic, name, sub, col, cards in GROUPS:
    body += (f'<details class="fold" data-k="{key}" style="--oc:{col}"><summary>{fimg(key)}<span class="ft"><b>{name}</b><small>{sub} · {len(cards)} ग्रंथ</small></span><span class="fc" aria-hidden="true">›</span></summary>'
             f'<div class="grid">' + ''.join(cards) + '</div></details>')
body += '<p class="fhint">📁 फ़ोल्डर को छूकर खोलें · फिर छूकर बन्द करें</p></section>\n'
body += ('<section class="sec" style="--sc:#c43e00"><details class="fold svf" data-k="seva" style="--oc:#c43e00"><summary>'+fimg('seva')+'<span class="ft"><b>नियति की सेवाएँ</b>'
         f'<small>Niyati — Hindu Religious Work Services · {len(SERV)} सेवाएँ</small></span><span class="fc" aria-hidden="true">›</span></summary>'
         '<p class="in">यूके और भारत में वैदिक विधि से सभी धार्मिक कार्य — किसी सेवा को छूकर उसका विवरण देखें।</p><div class="svc">')
body += ''.join(f'<details class="sv" style="--c:{c}"><summary><em>{e}</em><span><b>{h}</b><small>{d}</small></span><i aria-hidden="true">＋</i></summary><ul>' + ''.join(f'<li>{x}</li>' for x in L) + '</ul></details>' for e, c, h, d, L in SERV) + '</div></details></section>\n'
body += ('<section class="sec how" style="--sc:#283593"><h2><i>📲</i>मोबाइल पर ऐप की तरह</h2><ol>'
         '<li>जो ग्रंथ चाहिए उसे खोलें (पासवर्ड एक बार डालें)।</li>'
         '<li>iPhone Safari में Share ⬆️ → “Add to Home Screen” — ग्रंथ अपने नाम से होम स्क्रीन पर आ जाएगा।</li>'
         '<li>एक बार खोलने के बाद बिना नेट के भी चलता है; पढ़ते समय स्क्रीन बंद नहीं होती।</li></ol></section>\n')
body += '<div class="foot"><b>॥ सर्वे भवन्तु सुखिनः ॥</b>Niyati — Hindu Religious Work Services</div>\n</div>\n'
body += ('<script>(function(){var q=document.getElementById("gq");if(q)q.addEventListener("input",function(){var v=q.value.trim().toLowerCase();'
         'document.querySelectorAll("#lib .fold").forEach(function(f){var n=0;f.querySelectorAll(".bk").forEach(function(b){var h=v&&b.textContent.toLowerCase().indexOf(v)<0;b.classList.toggle("hid",h);if(!h)n++});'
         'f.classList.toggle("hid",!n);if(v){if(!f.dataset.was)f.dataset.was=f.open?"1":"0";f.open=!!n}else if(f.dataset.was){f.open=f.dataset.was==="1";delete f.dataset.was}})});'
         'var K="gfold",S={};try{S=JSON.parse(localStorage.getItem(K)||"{}")}catch(e){}'
         'document.querySelectorAll(".fold").forEach(function(f){if(S[f.dataset.k])f.open=true;f.addEventListener("toggle",function(){if(q&&q.value.trim())return;S[f.dataset.k]=f.open?1:0;try{localStorage.setItem(K,JSON.stringify(S))}catch(e){}})});'
         'if(!matchMedia("(prefers-reduced-motion: reduce)").matches&&"IntersectionObserver" in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target)}})},{rootMargin:"0px 0px -8% 0px"});'
         'document.querySelectorAll(".w>section").forEach(function(el){el.classList.add("rv");io.observe(el)})}})();</script>\n')

s, n = re.subn(r'(<style>)body\{margin:0;min-height:100vh.*?(</style>)', lambda m: m.group(1) + CSS + m.group(2), s, count=1, flags=re.S)
assert n == 1, 'page css not found'
i = s.index('<div class="w">'); j = s.index('<!--nf-->')
s = s[:i] + body + s[j:]
open(f, 'w', encoding='utf-8').write(s)
print('granthalaya index redesigned', len(s))
