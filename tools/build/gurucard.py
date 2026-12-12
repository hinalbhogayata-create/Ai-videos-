"""Shared Guru ji blessing card (highlighted) used by Vastu Vichar, Granthalaya index and Pandit Portal."""
SHLOKA = 'गुरुर्ब्रह्मा गुरुर्विष्णुः गुरुर्देवो महेश्वरः ।<br>गुरुः साक्षात् परब्रह्म तस्मै श्री गुरवे नमः ॥'
NAME = 'परम पूज्य डॉ. नरेंद्र कुमार पंड्या जी'

def css(dark=False, img='min(170px,44vw)'):
    bg = ('radial-gradient(120% 90% at 50% 25%,rgba(255,214,120,.22),rgba(255,255,255,.05) 60%)' if dark else
          'radial-gradient(120% 95% at 50% 30%,#fffaf0 0%,#f8e7bf 50%,#e9c27a 100%)')
    nm = '#ffe08a' if dark else '#7a1508'
    tx = '#f6e3b8' if dark else '#6b2a10'
    return ('.gk{position:relative;overflow:hidden;text-align:center;padding:16px 14px 14px;margin:0 0 1rem;border-radius:24px;background:' + bg + ';'
            'border:2px solid #d9ad3c;box-shadow:inset 0 0 0 4px ' + ('rgba(0,0,0,0)' if dark else '#fffaf0') + ',inset 0 0 0 5px rgba(217,173,60,.55),0 8px 22px rgba(92,15,18,.12)}'
            '.gk:before{content:"";position:absolute;left:50%;top:' + ('92px' if not dark else '90px') + ';width:420px;height:420px;margin:-210px 0 0 -210px;'
            'background:repeating-conic-gradient(from 0deg,rgba(217,160,40,.16) 0 6deg,transparent 6deg 18deg);border-radius:50%;pointer-events:none;animation:gkr 90s linear infinite}'
            '.gk .gkp{position:relative;display:inline-block;width:' + img + '}'
            '.gk .gkp:before{content:"";position:absolute;left:8%;right:8%;top:6%;aspect-ratio:1;border-radius:50%;background:radial-gradient(circle,rgba(255,236,170,.95),rgba(255,200,90,.45) 55%,rgba(255,200,90,0) 72%);z-index:0}'
            '.gk .gkp img{position:relative;z-index:1;width:100%;height:auto;display:block}'
            '.gk p,.gk b{position:relative;margin:0}'
            '.gk .gk1{margin-top:4px;font:600 13px/1.4 "Tiro Devanagari Sanskrit",serif;color:' + tx + ';letter-spacing:.05em;opacity:.9}'
            '.gk .gkn{display:block;font:400 clamp(21px,5.4vw,28px)/1.3 "Yatra One",serif;color:' + nm + ';text-shadow:0 0 14px rgba(255,200,90,.35)}'
            '.gk .gkm{display:inline-block;margin-top:6px;padding:3px 14px;border-radius:999px;font:400 clamp(15px,4vw,18px)/1.4 "Yatra One",serif;color:' + ('#3a070c' if dark else '#fff8e7') + ';'
            'background:linear-gradient(90deg,#b8862b,#e9c46a,#b8862b);box-shadow:0 2px 6px rgba(92,15,18,.2)}'
            '.gk .gks{margin-top:8px;font:500 12.5px/1.65 "Tiro Devanagari Sanskrit",serif;color:' + tx + ';opacity:.85;font-style:italic}'
            '@keyframes gkr{to{transform:rotate(360deg)}}'
            '@media(prefers-reduced-motion:reduce){.gk:before{animation:none}}')

def html(src):
    return (f'<section class="gk" aria-label="गुरु वंदना"><span class="gkp"><img src="{src}" alt="{NAME}" width="760" height="683"></span>'
            f'<p class="gk1">॥ सद्गुरु कृपा से ॥</p><b class="gkn">{NAME}</b><p class="gkm">॥ गुरु कृपा ही केवलम् ॥</p>'
            f'<p class="gks">{SHLOKA}</p></section>')
