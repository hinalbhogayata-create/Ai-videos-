import shutil,re,sys
G='/tmp/claude-0/s/678153769850/scratchpad/ghp/granthalaya'
IMG='/tmp/claude-0/s/678153769850/scratchpad/cut/guruji-cutout.webp'
BAN='''<section class="gvb" aria-label="गुरु वंदना"><div class="gvf"><img src="guruji-cutout.webp" alt="परम पूज्य डॉ. नरेंद्र कुमार पंड्या जी" width="760" height="683"></div><p class="gvs">॥ सद्गुरु कृपा से ॥<b>परम पूज्य डॉ. नरेंद्र कुमार पंड्या जी</b></p><p class="gvk">॥ गुरु कृपा ही केवलम् ॥</p></section>'''
CSS='''<style id="gvcss">.gvb{position:relative;overflow:hidden;text-align:center;padding:22px 14px 20px;margin:0 auto;background:radial-gradient(120% 95% at 50% 30%,#fffaf0 0%,#f6e3b8 48%,#d9a85a 82%,#8a4a1c 100%);color:#5c0a0a}
.gvf{position:relative;display:inline-block;isolation:isolate}
.gvf:before{content:"";position:absolute;z-index:-1;left:50%;top:44%;width:115%;aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;background:radial-gradient(circle,rgba(255,238,170,.95) 0%,rgba(255,196,90,.5) 40%,rgba(255,160,40,0) 68%);animation:gvglow 4s ease-in-out infinite}
.gvf img{display:block;width:min(320px,76vw);height:auto;filter:drop-shadow(0 8px 14px rgba(90,30,0,.25))}
.gvs{margin:10px 0 0;font:600 clamp(15px,3.4vw,19px)/1.5 "Noto Serif Devanagari","Tiro Devanagari Sanskrit",serif;color:#6b2a10}
.gvs b{display:block;font:400 clamp(24px,5.4vw,36px)/1.3 "Yatra One","Tiro Devanagari Sanskrit",serif;color:#6e0d0d;text-shadow:0 1px 0 #ffeab5}
.gvk{margin:6px 0 0;font:400 clamp(20px,4.6vw,30px)/1.3 "Yatra One","Tiro Devanagari Sanskrit",serif;color:#7a1508}
@keyframes gvglow{50%{opacity:.7;transform:translate(-50%,-50%) scale(1.05)}}
@media(prefers-reduced-motion:reduce){.gvf:before{animation:none}}</style>'''
FONT='<link href="https://fonts.googleapis.com/css2?family=Yatra+One&family=Noto+Serif+Devanagari:wght@600&display=swap" rel="stylesheet">'
def put(slug,fn):
    f='%s/%s/index.html'%(G,slug); s=open(f).read()
    shutil.copy(IMG,'%s/%s/'%(G,slug))
    if 'gvcss' not in s and fn is not None: s=s.replace('</head>',FONT+CSS+'</head>',1)
    s=fn(s) if fn else s
    open(f,'w').write(s); print('ok',slug)
def once(s,old,new):
    assert s.count(old)==1,(old[:60],s.count(old)); return s.replace(old,new)
# Vivah: banner at top of home view
put('vivah-paddhati',lambda s: s if 'class="gvb"' in s else once(s,'<section class="view home" id="v0">','<section class="view home" id="v0">'+BAN.replace('class="gvb"','class="gvb" style="border-radius:16px;margin-bottom:16px"')))
# Nitya tarpan: banner before page header
def nt(s):
    if 'class="gvb"' in s: return s
    i=s.index('<header',s.index('</script>',s.index('<div id="nLock">')))
    return s[:i]+BAN+'\n'+s[i:]
put('nitya-tarpan-vidhi',nt)
# Dakshin puja: banner right after hero header
def dk(s):
    if 'class="gvb"' in s: return s
    i=s.index('<header class="hero">'); j=s.index('</header>',i)+9
    return s[:j]+'\n'+BAN+s[j:]
put('dakshin-puja-paddhati',dk)
# Shrichakra: replace embedded photo with cutout
def sc(s):
    s=re.sub(r'<img alt="परम पूज्य डॉ. नरेन्द्र कुमार पंड्या जी" src="data:image/jpeg;base64,[^"]+">','<img alt="परम पूज्य डॉ. नरेन्द्र कुमार पंड्या जी" src="guruji-cutout.webp" width="760" height="683">',s)
    assert 'guruji-cutout.webp' in s
    if 'gvsc' not in s:
        s=s.replace('</head>','<style id="gvsc">.gph{aspect-ratio:auto!important;border:0!important;background:none!important;overflow:visible!important;position:relative;isolation:isolate;width:min(72vw,280px)!important}.gph:before{content:"";position:absolute;z-index:-1;left:50%;top:45%;width:120%;aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;background:radial-gradient(circle,rgba(255,214,120,.55) 0%,rgba(245,170,60,.25) 42%,rgba(245,170,60,0) 68%)}.gph img{height:auto!important;object-fit:contain!important;filter:drop-shadow(0 8px 14px rgba(0,0,0,.35))}</style></head>',1)
    return s
put('shrichakra-nityarchan',sc)
