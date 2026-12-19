"""Dakshin puja paddhati: only Mahasankalpa (no laghu/std, no svayam/samuhik).
The panchang part is word-for-word the same as the daily panchangam box at the top
(same window.PK.compute + same wording), then gotra/name, kamana, puja — one continuous paragraph.
Idempotent (marker /*mskp*/)."""
import sys,re
G=sys.argv[1];f=G+'/granthalaya/dakshin-puja-paddhati/index.html'
s=open(f).read()
if '/*mskp*/' in s: print('already'); sys.exit()
def r(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:70]); s=s.replace(a,b)
# UI: remove sankalpa-type and yajman toggles + note
r('<h4 class="fh full">२. संकल्प का प्रकार</h4>\n','<h4 class="fh full">२. देवता और पूजा</h4>\n')
s=re.sub(r'<div class="full seg" role="group" aria-label="संकल्प का प्रकार" id="kseg">.*?</div>\n','',s,1)
s=re.sub(r'<div class="full seg" role="group" aria-label="यजमान" id="yseg">.*?</div>\n','',s,1)
r('<p class="note">उसी दिन उसी स्थान पर दूसरी पूजा हो तो "लघु" चुनें। मन्दिर में सबकी ओर से पूजा हो तो "सामूहिक" चुनें।</p>',
  '<p class="note">पंचांग वाला भाग ऊपर के दैनिक पंचांगम् जैसा ही है (उसी गणना से), चुने हुए स्थान और समय के अनुसार अपने-आप बदलता है।</p>')
r("if(saved.kind)kind=saved.kind;if(saved.yj)yj=saved.yj;","/*mskp*/kind='maha';yj='s';")
# sankalpa text
a=s.index('function sankalpaSegs(P){');b=s.index('\n}\n',a)+3
s=s[:a]+r"""function skpTail(P){
 const l=P.l,K=window.PK;if(!K)return null;const p=parts(P.t,l.tz);const c=K.compute(P.t,{y:p.y,m:p.m,d:p.d},l.lat,l.lon);
 const pk=c.paksha?'कृष्ण':'शुक्ल',kar=c.kar1+' परं '+c.kar2,m=(c.adhik?'अधिक ':'')+(mm==='p'?c.pmasa:c.masa);
 const sv=mm==='p'?c.sakaName+'नाम संवत्सरे,':c.sakaName+'नाम संवत्सरे, '+K.vikWords(c.vikG)+' विक्रमाब्धे '+c.vikName+'नाम संवत्सरे,';
 return {tl:c.tithiLoc,txt:K.sakaWords(c.saka)+' श्री शालिवाहन-शके अस्मिन्वर्तमाने '+sv+' '+c.ayana+' '+c.ritu+'-ऋतौ, '+m+'-मासे, '+pk+'-पक्षे, '+c.tithiLoc+' - तिथौ, '+c.vaar+' -वासरे '+c.naks+' - नक्षत्रे, '+c.yoga+' -योगे, '+kar+' – करणे – सुमुहूर्ते '+c.moonR+' -राशिस्थिते चन्द्रे, '+c.sunR+'–राशिस्थिते सूर्ये, '+c.jupR+'–राशिस्थिते देवगुरौ'};
}
function sankalpaSegs(P){
 const dt=D[deity],l=P.l,sk=skpTail(P);
 const karta=[['(अपना गोत्र)','pr'],[' गोत्रोद्भवस्य '],['(अपना नाम)','pr'],[' नामधेयस्य '],['(सपत्नीकस्य)','pr'],[' मम सहकुटुम्बस्य '],['(परिवार के नाम)','pr'],[', ']];
 const kms=KAM.filter(k=>kam.includes(k[0])).map(k=>[k[2]+', ','km']);
 const head='हरिः ॐ तत्सत्। श्रीमन्महागणाधिपतये नमः। श्रीगुरुभ्यो नमः॥ ममोपात्त समस्त दुरितक्षयद्वारा श्रीपरमेश्वरप्रीत्यर्थं, शुभे शोभने मुहूर्ते, श्रीमद्भगवतो महापुरुषस्य विष्णोराज्ञया प्रवर्तमानस्य, अद्य ब्रह्मणः द्वितीयपरार्धे, श्वेतवराहकल्पे, वैवस्वतमन्वन्तरे, अष्टाविंशतितमे कलियुगे प्रथमे पादे, ';
 const pan=sk?[[sk.txt,'au'],[', एवङ्गुण विशेषण विशिष्टायाम् अस्यां '],[sk.tl+' शुभतिथौ','au'],[', ']]
  :[[P.sam+' नाम संवत्सरे, '+(P.utt?'उत्तरायणे':'दक्षिणायने')+', '+rituL[P.ri]+', '+(P.adhika&&mm==='a'?'अधिक':'')+chandra[P.mi]+'मासे, '+P.pk+'पक्षे, '+P.tLoc+' शुभतिथौ, '+varas[P.wd][0]+'युक्तायाम्, '+naks[P.nk]+' नक्षत्रयुक्तायाम्','au'],[', एवङ्गुण विशेषण विशिष्टायाम् अस्यां शुभतिथौ, ']];
 return [[head],[l.ph,'au'],[', '],...pan,...karta,
  ['क्षेम स्थैर्य धैर्य वीर्य विजय आयुरारोग्य ऐश्वर्याणाम् अभिवृद्ध्यर्थं, धर्मार्थकाममोक्ष चतुर्विधफल पुरुषार्थ सिद्ध्यर्थं, '],...kms,
  ['समस्त दुरितोपशान्त्यर्थं, समस्त मङ्गलावाप्त्यर्थं, '],[dt.pr+', '+$('ptype').value,'us'],
  [' करिष्ये॥ आदौ निर्विघ्नपरिसमाप्त्यर्थं श्री महागणपति पूजां करिष्ये। तदङ्गत्वेन कलशपूजां शङ्खपूजां घण्टापूजां च करिष्ये॥']];
}
"""+s[b:]
r("sankalpaSegs(P).forEach(([t,c])=>{if(!t)return;","sankalpaSegs(P).forEach(([t,c])=>{if(!t)return;t=t.replace(/\\s*\\n\\s*/g,' ');")
r("$('outt').textContent=kind==='maha'?'महासंकल्प':kind==='laghu'?'लघु संकल्प':'संकल्प';","$('outt').textContent='महासंकल्प';")
open(f,'w').write(s);print('ok')
