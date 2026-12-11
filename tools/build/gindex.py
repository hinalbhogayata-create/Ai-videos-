import re
f='/tmp/claude-0/s/678153769850/scratchpad/ghp/granthalaya/index.html'
s=open(f).read()
css='''body{margin:0;min-height:100vh;font-family:Mukta,sans-serif;background:radial-gradient(circle at 50% 0%,#8a1a2c,#3f0812 900px) #3f0812;color:#fff}
html{background:#3f0812}
.w{max-width:960px;margin:0 auto;padding:2rem 1.2rem 6rem}.top{display:flex;align-items:center;gap:.8rem;margin-bottom:.6rem}.top img{width:58px}
h1{font-family:"Yatra One",serif;font-weight:400;color:#f1cf73;margin:0;font-size:2rem}.top small{color:#e9d6c0}
.mang{text-align:center;color:#f1cf73;font:400 1.05rem "Yatra One",serif;letter-spacing:.04em;margin:1rem 0 .2rem;opacity:.95}
.orn{display:flex;align-items:center;gap:.7rem;color:#f1cf73;margin:1.8rem 0 .8rem;font:400 1.15rem "Yatra One",serif}
.orn:before,.orn:after{content:"";flex:1;height:1px;background:linear-gradient(90deg,transparent,#f1cf73aa,transparent)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,400px),1fr));gap:1rem}
.bk{position:relative;display:flex;gap:1rem;align-items:center;background:#fff8ec;color:#2b1a12;border-radius:16px;padding:1.1rem 1.2rem;text-decoration:none;border-left:5px solid #e8731a;box-shadow:0 8px 22px rgba(0,0,0,.25);transition:transform .2s,box-shadow .2s}
.bk:hover{transform:translateY(-3px);box-shadow:0 14px 30px rgba(0,0,0,.35)}.bk:focus-visible{outline:3px solid #f1cf73;outline-offset:3px}
.bk .i{font-size:2rem;width:58px;height:58px;border-radius:50%;display:grid;place-items:center;background:radial-gradient(#fff3d9,#f6dfb4);box-shadow:inset 0 0 0 2px #e8b45a;flex:none}
.bk b{display:block;color:#6b1020;font-size:1.25rem;line-height:1.3}.bk small{display:block;color:#6e5a4c;line-height:1.45;margin-top:.2rem}
.tg{display:inline-block;margin:.45rem .3rem 0 0;padding:.05rem .55rem;border-radius:20px;font-size:.78rem;font-weight:600;background:#fbe3c4;color:#8a3a06}
.tg.app{background:#e4f1e4;color:#225c22}
.foot{text-align:center;margin-top:2.4rem;color:#e9d6c0;font-size:.92rem}.foot b{display:block;font:400 1.2rem "Yatra One",serif;color:#f1cf73;margin-bottom:.3rem}
@media(prefers-reduced-motion:reduce){.bk{transition:none}}'''
def card(href,icon,title,sub,tags):
    t=''.join('<span class="tg%s">%s</span>'%(' app' if 'ऐप' in x else '',x) for x in tags)
    return '<a class="bk" href="%s"><span class="i">%s</span><span><b>%s</b><small>%s</small>%s</span></a>'%(href,icon,title,sub,t)
body='''<div class="w"><div class="top"><img src="../images/niyati-brand.webp" alt=""><div><h1>ग्रंथालय</h1><small>Niyati Granthalaya · पूजा पद्धति एवं ग्रंथ · केवल आचार्यों हेतु</small></div></div>
<p class="mang">॥ श्री गणेशाय नमः ॥ &nbsp; ॥ गुरु कृपा ही केवलम् ॥</p>
<div class="orn">📖 शास्त्र, पुराण एवं कथा</div><div class="grid">'''+card('shrimad-bhagavad-gita/','🕉️','श्रीमद्भगवद्गीता प्रवचन पोथी','॥ गुरु कृपा ही केवलम् ॥ · परम पूज्य डॉ. नरेंद्र कुमार पंड्या जी · 18 अध्याय · हर अध्याय में प्रसंग, प्रमुख श्लोक-अर्थ, कथा-दृष्टान्त, धार्मिक · आधुनिक · वैज्ञानिक महत्व · प्रवचन-क्रम',['ऐप','ऑफ़लाइन','18 अध्याय'])+card('shrimad-bhagavat/','📖','श्रीमद् भागवत सप्ताह अध्ययन','श्रीमद् भागवत महापुराण · 7 दिवस की सप्ताह कथा · मंगलाचरण, स्तोत्र, श्लोक, भावार्थ, कथा, उदाहरण',['7 दिवस','मूल ग्रंथ से श्लोक-मिलान'])+'''</div>
<div class="orn">🪔 नित्य कर्म एवं उपासना</div><div class="grid">'''+card('shrichakra-nityarchan/','🔱','श्रीचक्र नित्यार्चन विधि','श्री विद्या नित्य कर्म · परम पूज्य डॉ. नरेन्द्र कुमार पंड्या जी · ॥ गुरु कृपा ही केवलम् ॥',['ऐप','ऑफ़लाइन'])+card('nitya-tarpan-vidhi/','💧','नित्य तर्पण विधि','सुगम याग विधान · संकल्प-पंचांग, देव-ऋषि-पितृ तर्पण, यम-भीष्म तर्पण, अर्घ्यदान',['नित्य'])+'''</div>
<div class="orn">🔥 पूजा पद्धति</div><div class="grid">'''+card('dakshin-puja-paddhati/','📜','दक्षिण भारतीय वैदिक पूजा पद्धति','South Indian Vedic Puja Paddhati · महासंकल्प, पुरुषसूक्त, श्रीसूक्त, रुद्र (नमकम्–चमकम्), अय्यप्पा, सुब्रह्मण्य, वेङ्कटेश्वर, ललिता',['पंचांग सहित'])+'''</div>
<div class="orn">💍 संस्कार</div><div class="grid">'''+card('vivah-paddhati/','💍','वैदिक विवाह पद्धति','Vedic Vivah Paddhati · वर पूजन से आशीर्वाद तक 18 विधियाँ · हर अंग्रेज़ी शब्द के नीचे गुजराती उच्चारण',['ऐप','ऑफ़लाइन','18 विधियाँ'])+'''</div>
<div class="foot"><b>॥ सर्वे भवन्तु सुखिनः ॥</b>Niyati — Hindu Religious Work Service · आचार्य हिनलभाई भोगायता</div>
</div>'''
s=re.sub(r'(<style>)body\{margin:0;min-height:100vh.*?(</style>)',lambda m:m.group(1)+css+m.group(2),s,count=1,flags=re.S)
i=s.index('<div class="w">');j=s.rindex('</body>')
s=s[:i]+body+'\n'+s[j:]
open(f,'w').write(s)
print('ok')
