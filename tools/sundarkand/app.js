(function(){
var LANG=localStorage.getItem('skLang')||'hi';if(!/^(hi|en|gu)$/.test(LANG))LANG='hi';
var C=['#5d4037','#8e1d29','#e65100','#6a1b9a','#c2185b','#b71c1c','#2e7d32','#1565c0','#00838f'];
var UI={
 title:['श्री सुन्दरकाण्ड कथा','Shri Sundarkand Katha','શ્રી સુંદરકાંડ કથા'],
 sub:['श्रीरामचरितमानस · किष्किन्धा पूर्व-कथा सहित · चौपाई, भावार्थ, कथा, वाल्मीकि-प्रमाण','Shri Ramcharitmanas · with the Kishkindha back-story · chaupai, meaning, katha, Valmiki pramana','શ્રીરામચરિતમાનસ · કિષ્કિંધા પૂર્વ-કથા સહિત · ચોપાઈ, ભાવાર્થ, કથા, વાલ્મીકિ-પ્રમાણ'],
 search:['खोजें','Search','શોધો'],
 ph:['प्रसंग, चौपाई या शब्द खोजें — जैसे: मुद्रिका, लंकिनी, सत्संग','Search a prasang, chaupai or word — e.g. ring, Lankini, satsang','પ્રસંગ, ચોપાઈ કે શબ્દ શોધો — જેમ કે: મુદ્રિકા, લંકિની'],
 home:['सुन्दरकाण्ड','Sundarkand','સુંદરકાંડ'],
 part:['भाग','Part','ભાગ'],
 pr:['प्रसंग','prasang','પ્રસંગ'],
 katha:['📖 प्रसंग-कथा','📖 The story','📖 પ્રસંગ-કથા'],
 mool:['📜 मूल पाठ और भावार्थ','📜 Original text and meaning','📜 મૂળ પાઠ અને ભાવાર્થ'],
 bh:['भावार्थ','Meaning (bhavarth)','ભાવાર્થ'],
 pram:['🕉️ शास्त्र-प्रमाण','🕉️ Scriptural pramana','🕉️ શાસ્ત્ર-પ્રમાણ'],
 arth:['अर्थ','Meaning','અર્થ'],
 arthT:['अर्थ — श्री विनायकी टीका','Meaning — Shri Vinayaki Tika (original Hindi)','અર્થ — શ્રી વિનાયકી ટીકા (મૂળ હિન્દી)'],
 pramH:['प्रमाण','Pramana','પ્રમાણ'],
 othP:['📚 अन्य प्रमाण','📚 Other pramanas','📚 અન્ય પ્રમાણ'],
 note:['🎙️ नोट (वक्ता हेतु)','🎙️ Note for the speaker','🎙️ નોંધ (વક્તા માટે)'],
 shiksha:['🌱 शिक्षा','🌱 Lessons','🌱 શીખ'],
 sloka:['🙏 मंगलाचरण श्लोक','🙏 Mangalacharan shlokas','🙏 મંગલાચરણ શ્લોક'],
 copy:['कॉपी','Copy','કૉપિ'],copied:['✓ कॉपी हुआ','✓ Copied','✓ કૉપિ થયું'],
 prev:['← पिछला प्रसंग','← Previous','← પાછલો પ્રસંગ'],next:['अगला प्रसंग →','Next →','આગળનો પ્રસંગ →'],
 pdf:['📄 PDF / WhatsApp','📄 PDF / WhatsApp','📄 PDF / WhatsApp'],
 kk:['किष्किन्धाकाण्ड','Kishkindha Kand','કિષ્કિંધાકાંડ'],sk:['सुन्दरकाण्ड','Sundarkand','સુંદરકાંડ'],
 doha:['दोहा','Doha','દોહા'],chau:['चौपाई','Chaupai','ચોપાઈ'],chhand:['छन्द','Chhand','છંદ'],dohas:['दोहा / सोरठा','Doha / Soratha','દોહા / સોરઠા'],
 res:['खोज परिणाम','Search results','શોધ પરિણામ'],none:['कुछ नहीं मिला — दूसरा शब्द आज़माएँ।','Nothing found — try another word.','કંઈ મળ્યું નહીં — બીજો શબ્દ અજમાવો.'],
 versesIn:['मूल चौपाइयाँ देवनागरी में; भावार्थ और कथा चुनी हुई भाषा में।','Original chaupais are in Devanagari; meaning and story are in English.','મૂળ ચોપાઈઓ ગુજરાતી લિપિમાં; ભાવાર્થ અને કથા ગુજરાતીમાં.'],
 intro:['<b>इस पोथी में:</b> किष्किन्धाकाण्ड की पूर्व-कथा (हनुमान जी को ही क्यों चुना गया) से आरम्भ, फिर सुन्दरकाण्ड के सभी 60 दोहे — हर प्रसंग में <b>मूल चौपाई-दोहा</b>, सरल <b>भावार्थ</b>, विस्तृत <b>प्रसंग-कथा</b>, <b>वाल्मीकि रामायण के संस्कृत प्रमाण</b> (सर्ग.श्लोक सहित), <b>वक्ता हेतु नोट</b> और <b>शिक्षा</b>।<br><br><b>टीका:</b> हर चौपाई के ठीक नीचे उसका अर्थ <b>श्री विनायकी टीका</b> (पं. विनायक राव ‘कवि नायक’, जबलपुर, 1913 ई.) से मूल रूप में दिया गया है, और उसी चौपाई से जुड़ा वाल्मीकि रामायण का श्लोक (प्रमाण) भी उसी के नीचे है। पुरानी छपी प्रति से ली गई है — केवल छपाई की भूलें सुधारी हैं, पुरानी भाषा-शैली (सक्ता, तौ आदि) वैसी ही है; जहाँ मूल अक्षर पढ़े नहीं जा सके वहाँ “…” लगाया है, अपनी ओर से कुछ नहीं जोड़ा।<br><small>टीका के नीचे “सार” (बिंदुओं में) और “कथा-सार” इस पोथी के लिए सरल भाषा में लिखे गए हैं — ये छिपे रहते हैं, छूकर खोलें। मूल पाठ: श्रीरामचरितमानस (गोस्वामी तुलसीदास)। संस्कृत प्रमाण: वाल्मीकि रामायण।</small>',
  '<b>In this book:</b> it begins with the Kishkindha back-story (why Hanuman ji was chosen), then all 60 dohas of the Sundarkand. Every prasang has the <b>original chaupai-doha</b>, a simple <b>meaning</b>, the detailed <b>story</b>, <b>Sanskrit pramanas from the Valmiki Ramayana</b> (with sarga.shloka), a <b>note for the speaker</b> and <b>lessons</b>.<br><br><b>Tika:</b> each chaupai is followed directly by its meaning from the <b>Shri Vinayaki Tika</b> and, where one exists, the matching Valmiki Ramayana shloka (pramana); the tika (Pt. Vinayak Rao ‘Kavi Nayak’, Jabalpur, 1913) is in its original Hindi, taken from the old printed edition — only print errors corrected; where letters could not be read, “…” is shown and nothing has been added.<br><small>Below the tika, the English summary points and the story were written for this book. Original text: Shri Ramcharitmanas (Goswami Tulsidas). Sanskrit pramanas: Valmiki Ramayana.</small>',
  '<b>આ પોથીમાં:</b> કિષ્કિંધાકાંડની પૂર્વ-કથા (હનુમાનજીને જ કેમ પસંદ કર્યા) થી શરૂઆત, પછી સુંદરકાંડના બધા 60 દોહા — દરેક પ્રસંગમાં <b>મૂળ ચોપાઈ-દોહા</b>, સરળ <b>ભાવાર્થ</b>, વિસ્તૃત <b>પ્રસંગ-કથા</b>, <b>વાલ્મીકિ રામાયણના સંસ્કૃત પ્રમાણ</b> (સર્ગ.શ્લોક સાથે), <b>વક્તા માટે નોંધ</b> અને <b>શીખ</b>.<br><br><b>ટીકા:</b> દરેક ચોપાઈની નીચે તેનો અર્થ <b>શ્રી વિનાયકી ટીકા</b> (પં. વિનાયક રાવ ‘કવિ નાયક’, જબલપુર, 1913 ઈ.) માંથી મૂળ હિન્દીમાં (ગુજરાતી લિપિમાં) આપ્યો છે, અને તે જ ચોપાઈ સાથે જોડાયેલો વાલ્મીકિ રામાયણનો શ્લોક (પ્રમાણ) પણ તેની નીચે છે — ફક્ત છાપની ભૂલો સુધારી છે; જ્યાં અક્ષર વાંચી ન શકાયા ત્યાં “…” મૂક્યું છે, પોતાના તરફથી કંઈ ઉમેર્યું નથી.<br><small>ટીકા નીચે “સાર” (મુદ્દા) અને “કથા-સાર” આ પોથી માટે સરળ ભાષામાં લખાયા છે. મૂળ પાઠ: શ્રીરામચરિતમાનસ (ગોસ્વામી તુલસીદાસ). સંસ્કૃત પ્રમાણ: વાલ્મીકિ રામાયણ.</small>'],
 tika:['📜 श्री विनायकी टीका','📜 Shri Vinayaki Tika (original Hindi)','📜 શ્રી વિનાયકી ટીકા (મૂળ હિન્દી)'],
 tcr:['— पं. विनायक राव ‘कवि नायक’, जबलपुर · सं. 1970 (1913 ई.) · मूल टीका, केवल छपाई की भूलें सुधारी','— Pt. Vinayak Rao ‘Kavi Nayak’, Jabalpur, 1913 · original commentary in Hindi, only print errors corrected','— પં. વિનાયક રાવ ‘કવિ નાયક’, જબલપુર · સં. 1970 (1913 ઈ.) · મૂળ ટીકા (હિન્દી), ફક્ત છાપની ભૂલો સુધારી'],
 sar:['सार — संक्षेप में (बिंदु)','Summary in English (points)','સાર — સંક્ષેપમાં (મુદ્દા)'],
 kathaS:['📖 कथा-सार (सरल भाषा में)','📖 The story (simple retelling)','📖 કથા-સાર (સરળ ભાષામાં)'],
 ft:['॥ सियावर रामचन्द्र की जय · पवनसुत हनुमान की जय ॥<br>नियति — हिन्दू धार्मिक कार्य सेवा · आचार्य श्री हिनलभाई भोगायता · WhatsApp 07459088180','॥ Siyavar Ramchandra ki Jai · Pavansut Hanuman ki Jai ॥<br>Niyati — Hindu Religious Work Services · Acharya Shri Hinalbhai Bhogayata · WhatsApp 07459088180','॥ સિયાવર રામચંદ્ર કી જય · પવનસુત હનુમાન કી જય ॥<br>નિયતિ — હિન્દુ ધાર્મિક કાર્ય સેવા · આચાર્ય શ્રી હિનલભાઈ ભોગાયતા · WhatsApp 07459088180']
};
var LI={hi:0,en:1,gu:2}[LANG];
function U(k){return UI[k][LI]}
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function toGu(s){return String(s).replace(/[\u0900-\u097f]/g,function(ch){var c=ch.charCodeAt(0);if(c===0x093c)return '';if(c===0x0964||c===0x0965)return ch;return String.fromCharCode(c+0x180)})}
function VS(s){return LANG==='gu'?toGu(s):s}  // मूल पाठ की लिपि
function num(n){if(LANG==='hi')return String(n).replace(/\d/g,function(d){return '०१२३४५६७८९'[d]});if(LANG==='gu')return String(n).replace(/\d/g,function(d){return '૦૧૨૩૪૫૬૭૮૯'[d]});return String(n)}
function TRp(p){return LANG==='hi'?null:(SK.TR[LANG]||{})[p.id]||null}
function F(p,k){var t=TRp(p);return t&&t[k]!=null&&t[k]!==''?t[k]:p[k]}
function FB(p,n){var t=TRp(p);return t&&t.b&&t.b[n]?t.b[n]:(p.b||{})[n]}
function FA(p,i){var t=TRp(p);return t&&t.pa&&t.pa[i]?t.pa[i]:p.p[i].a}
function FS(p,i){var t=TRp(p);if(t&&t.ps&&t.ps[i])return t.ps[i];if(LANG==='en')return p.p[i].se||p.p[i].s;return VS(p.p[i].s)}
function FD(i){var f=SK.F[i];if(LANG!=='hi'&&SK.FT[LANG]&&SK.FT[LANG][i])return SK.FT[LANG][i];return f}
var OPEN=LANG!=='hi'?' open':'';
function pts(t){return (String(t).match(/[^।.!?]+[।.!?]*/g)||[]).map(function(x){return x.trim()}).filter(function(x){return x.length>2})}
function sarHtml(t){return '<details class="sr"'+OPEN+'><summary>'+U('sar')+'</summary><ul>'+pts(t).map(function(x){return '<li>'+esc(x)+'</li>'}).join('')+'</ul></details>'}
function tikaHtml(a){if(!a||!a.length)return '';return '<div class="tk"><span class="lbl">'+U('tika')+'</span>'+a.map(function(t){var m=t.match(/^(सूचना|दूसरा अर्थ|तीसरा अर्थ|सारांश|सरलार्थ|भावार्थ) — /);return m?'<p class="tn"><b>'+esc(VS(m[1]))+' —</b> '+esc(VS(t.slice(m[0].length)))+'</p>':'<p>'+esc(VS(t))+'</p>'}).join('')+'<div class="cr">'+U('tcr')+'</div></div>'}
function rf(t){return '<small class="rf">— '+esc(t)+'</small>'}
function cref(u,k){var kd=U(u[0]),n=u[1]-1;return kd+' · '+(n>0?(LANG==='en'?'after doha '+num(n):LANG==='gu'?'દોહા '+num(n)+' પછી':'दोहा '+num(n)+' के बाद'):(LANG==='en'?'opening':LANG==='gu'?'આરંભ':'आरम्भ'))+' · '+U('chau')+' '+num(k)}
var CI=0;function two(l,cls){cls=(cls?cls+' ':'')+'q'+(CI++%3);var t=VS(l).replace(/ ॥/g,'\u00a0॥'),k=t.indexOf('।');if(k>0&&k<t.length-3&&t.indexOf('।',k+1)<0){return '<p class="cw'+(cls?' '+cls:'')+'"><span>'+esc(t.slice(0,k+1).trim())+'</span><span>'+esc(t.slice(k+1).trim())+'</span></p>'}return '<p'+(cls?' class="'+cls+'"':'')+'>'+esc(t)+'</p>'}
function unit(u){return SK.U[u[0]][u[1]-1]}
function ulabel(u){var x=unit(u),d=x.d.length?x.d[x.d.length-1]:'',m=d.match(/॥\s*([0-9०-९]+(?:\s*\([^)]*\))?)\s*॥\s*$/);return U(u[0])+' · '+U('doha')+' '+num(m?m[1].replace(/[०-९]/g,function(c){return '०१२३४५६७८९'.indexOf(c)}):u[1])}
// ---- भाषा पट्टी ----
document.querySelectorAll('.lng button').forEach(function(b){b.classList.toggle('on',b.dataset.lang===LANG);b.onclick=function(){localStorage.setItem('skLang',b.dataset.lang);location.reload()}});
document.getElementById('skT').textContent=U('title');document.getElementById('skS').textContent=U('sub');
document.getElementById('skq').placeholder=U('ph');document.getElementById('skb').textContent=U('search');
document.getElementById('skft').innerHTML=U('ft');document.documentElement.lang=LANG==='gu'?'gu':LANG==='en'?'en':'hi';
var V=document.getElementById('skv');
function cnt(f){return SK.P.filter(function(p){return p.f===f}).length}
function home(){
 var h='<div class="intro">'+U('intro')+'</div><div class="ggrid">';
 SK.F.forEach(function(f,i){var t=FD(i);h+='<button class="fold" style="--c:'+C[i%C.length]+'" data-f="'+i+'"><span class="tab">'+(i===0?(LANG==='en'?'Prelude':LANG==='gu'?'પૂર્વ-કથા':'पूर्व-कथा'):U('part')+' '+num(i))+'</span><b>'+esc(t[0])+'</b><small>'+esc(t[1])+'</small><span class="cnt">'+num(cnt(i))+' '+U('pr')+'</span></button>'});
 V.innerHTML=h+'</div>';scrollTo(0,0)}
function crumb(f,p){var h='<div class="crumb"><a data-go="">'+U('home')+'</a>';if(f!=null)h+=' › <a data-go="f'+f+'">'+esc(FD(f)[0])+'</a>';if(p)h+=' › '+esc(F(p,'t'));return h+'</div>'}
function folder(f){var c=C[f%C.length],t=FD(f);
 var h=crumb(f)+'<div class="fh" style="--c:'+c+'"><h2>'+esc(t[0])+'</h2><p>'+esc(t[1])+'</p></div><div class="pl">';
 SK.P.forEach(function(p,i){if(p.f!==f)return;var ds=p.u.map(function(u){return u[1]});var sub=p.u.length?(U(p.u[0][0])+' · '+U('doha')+' '+num(ds[0])+(ds.length>1?'–'+num(ds[ds.length-1]):'')):(p.ma&&p.ma.length?U('sloka').replace(/^\S+\s/,''):'');
  h+='<button class="pi" style="--c:'+c+'" data-p="'+p.id+'"><span class="no">'+num(SK.P.filter(function(q,j){return q.f===f&&j<=i}).length)+'</span><span><b>'+esc(F(p,'t'))+'</b><small>'+esc(sub)+'</small></span></button>'});
 V.innerHTML=h+'</div>';scrollTo(0,0)}
function tnote(t){var m=t.match(/^(सूचना|दूसरा अर्थ|तीसरा अर्थ|सारांश|सरलार्थ|भावार्थ) — /);return m?'<p class="tn"><b>'+esc(VS(m[1]))+' —</b> '+esc(VS(t.slice(m[0].length)))+'</p>':'<p>'+esc(VS(t))+'</p>'}
function prHtml(p,j){var x=p.p[j];return '<div class="pr"><p class="q">'+esc(VS(x.t))+'</p><div class="src">— '+esc(FS(p,j))+'</div><p class="a"><span class="lbl">'+U('arth')+'</span>'+esc(FA(p,j))+'</p></div>'}
function itms(x){var r=[];x.c.forEach(function(l,k){r.push(['c',k,[l]])});for(var k=0;k<x.h.length;k+=2)r.push(['h',k/2,x.h.slice(k,k+2)]);if(x.d.length)r.push(['d',0,x.d]);return r}
function unitHtml(p,u){var x=unit(u),it=itms(x),bl=(SK.AL[u[0]]||{})[String(u[1])]||it.map(function(_,i){return [i,i,'',[]]}),ty='',h='<div class="un">',hasT=false;
 var TY={c:U('chau'),h:U('chhand'),d:U('dohas')};
 bl.forEach(function(b,bi){var m='<div class="mul">'+(bi===0?'<div class="lb"><span>'+esc(ulabel(u))+'</span><button class="cp" type="button">'+U('copy')+'</button></div>':'');
  for(var k=b[0];k<=b[1];k++){var t=it[k];if(t[0]!==ty){ty=t[0];m+='<div class="ty">'+TY[ty]+'</div>'}
   if(t[0]==='c')m+=two(t[2][0])+rf(cref(u,t[1]+1));else if(t[0]==='h')m+=t[2].map(function(l){return '<p>'+esc(VS(l))+'</p>'}).join('')+rf(U(u[0])+' · '+U('chhand'));else m+=t[2].map(function(l){return two(l,'dh')}).join('')+rf(ulabel(u))}
  h+=m+'</div>';
  if(b[2]||b[3].length){hasT=true;h+='<div class="tk"><span class="lbl">'+U('arthT')+'</span>'+(b[2]?'<p>'+esc(VS(b[2]))+'</p>':'')+b[3].map(tnote).join('')+'</div>'}
  p.p.forEach(function(y,j){if(y.at&&y.at[0]===u[0]&&y.at[1]===u[1]&&y.at[2]===bi)h+='<div class="pw"><span class="lbl">'+U('pramH')+'</span>'+prHtml(p,j)+'</div>'})});
 if(hasT)h+='<div class="cr tcr">'+U('tcr')+'</div>';
 h+='</div>';var b=FB(p,String(u[1]));if(b)h+=sarHtml(b);return h}
function mangHtml(p){var L=SK.mang,ma=F(p,'ma')||[],h='',g=[[],[],[]],k=0;L.forEach(function(l){g[k].push(l);if(/॥\s*[0-9०-९]+\s*॥|।।\s*[0-9]+\s*।।/.test(l)&&k<2)k++});
 g.forEach(function(s,i){h+='<div class="mul"><div class="lb"><span>'+U('sloka').replace(/^\S+\s/,'')+' '+num(i+1)+'</span><button class="cp" type="button">'+U('copy')+'</button></div>'+s.map(function(l){return '<p>'+esc(VS(l.replace(/।।/g,'॥')))+'</p>'}).join('')+'</div>'+tikaHtml(SK.VK.mang[i]?[SK.VK.mang[i]]:null);if(ma[i])h+=sarHtml(ma[i])});return h}
function prasang(id){var i=SK.P.findIndex(function(p){return p.id===id});if(i<0)return home();var p=SK.P[i],c=C[p.f%C.length];
 var h=crumb(p.f,p)+'<div class="pg"><h2 class="pt">'+esc(F(p,'t'))+'</h2><div class="meta">'+esc(FD(p.f)[0])+(LANG!=='hi'?' · '+U('versesIn'):'')+'</div><div class="acts"><button type="button" id="pdfb">'+U('pdf')+'</button></div><div id="pmsg"></div>';
 if(p.ma&&p.ma.length)h+='<h3 class="sec">'+U('sloka')+'</h3>'+mangHtml(p);
 if(p.u.length)h+='<h3 class="sec">'+U('mool')+'</h3>'+p.u.map(function(u){return unitHtml(p,u)}).join('');
 var kk=F(p,'k')||[];if(kk.length)h+='<details class="sr"'+OPEN+'><summary>'+U('kathaS')+'</summary>'+kk.map(function(t){return '<p class="kp">'+esc(t)+'</p>'}).join('')+'</details>';
 var rest=p.p.map(function(x,j){return x.at?'':prHtml(p,j)}).join(''),anyAt=p.p.some(function(x){return x.at});if(rest)h+='<h3 class="sec">'+(anyAt?U('othP'):U('pram'))+'</h3>'+rest;
 if(F(p,'n'))h+='<details class="sr"'+OPEN+'><summary>'+U('note')+'</summary><div class="nt">'+esc(F(p,'n'))+'</div></details>';
 var s=F(p,'s')||[];if(s.length)h+='<h3 class="sec">'+U('shiksha')+'</h3><ul class="sh">'+s.map(function(t){return '<li>'+esc(t)+'</li>'}).join('')+'</ul>';
 var pv=SK.P[i-1],nx=SK.P[i+1];h+='<div class="nav2"><button type="button" '+(pv?'data-p="'+pv.id+'"':'disabled')+'>'+U('prev')+'</button><button type="button" '+(nx?'data-p="'+nx.id+'"':'disabled')+'>'+U('next')+'</button></div></div>';
 V.innerHTML=h;scrollTo(0,0);document.getElementById('pdfb').onclick=function(){pdf(p)}}
// ---- PDF (सादे inline style — html2canvas color-mix नहीं समझता) ----
function pdf(p){var B=[],m=document.getElementById('pmsg'),q='font-family:"Tiro Devanagari Sanskrit",serif;font-size:17px;line-height:1.75;color:#4a1a0c;margin:0;white-space:pre-line';
 var H2=function(t){return '<h2 style="color:#7a1d12;font-size:19px;margin:14px 0 6px">'+esc(t.replace(/^\S+\s/,''))+'</h2>'};
 if(p.ma&&p.ma.length){var w=document.createElement('div');w.innerHTML=mangHtml(p);B.push(H2(U('sloka'))+boxes(w))}
 p.u.forEach(function(u,j){var w=document.createElement('div');w.innerHTML=unitHtml(p,u);B.push((j===0?H2(U('mool')):'')+boxes(w))});
 B.push(H2(U('kathaS'))+(F(p,'k')||[]).map(function(t){return '<p style="font-size:15.5px;line-height:1.7;margin:0 0 8px">'+esc(t)+'</p>'}).join(''));
 var unp=p.p.filter(function(x){return !x.at});if(unp.length)B.push(H2(p.p.some(function(x){return x.at})?U('othP'):U('pram'))+p.p.map(function(x,j){if(x.at)return '';return '<div style="border:1px solid #e5d3c3;border-radius:10px;padding:8px 12px;margin:0 0 8px"><p style="'+q+'">'+esc(VS(x.t))+'</p><div style="font-size:13px;color:#8a5a1a;font-weight:600;margin:3px 0">— '+esc(FS(p,j))+'</div><div style="font-size:14px;color:#4b3f38">'+esc(FA(p,j))+'</div></div>'}).join(''));
 if(F(p,'n'))B.push(H2(U('note'))+'<div style="background:#eef5ff;border-radius:10px;padding:8px 12px;font-size:14.5px;color:#13325b">'+esc(F(p,'n'))+'</div>');
 var s=F(p,'s')||[];if(s.length)B.push(H2(U('shiksha'))+'<ul style="margin:0;padding-left:22px">'+s.map(function(t){return '<li style="margin:3px 0;font-size:14.5px">'+esc(t)+'</li>'}).join('')+'</ul>');
 B.push('<p style="text-align:center;color:#7a1d12;font-size:14px;margin-top:12px">'+U('ft').split('<br>')[0]+'</p>');
 var fn=(LANG==='hi'?'सुन्दरकाण्ड - ':LANG==='gu'?'સુંદરકાંડ - ':'Sundarkand - ')+F(p,'t').replace(/[\\/:*?"<>|—"]/g,' ').replace(/\s+/g,' ').trim().slice(0,60)+'.pdf';
 NPDF.make({title:F(p,'t'),sub:U('title')+' · '+FD(p.f)[0],blocks:B,filename:fn,msg:m}).catch(function(){})}
function boxes(w){var o='';w.querySelectorAll('.mul,.tk,.sr,.pr,.tcr').forEach(function(el){if(el.classList.contains('tcr')){o+='<div style="font-size:11px;color:#8a7a70;margin:0 0 8px">'+esc(el.textContent)+'</div>'}else if(el.classList.contains('pr')){o+='<div style="border:1px solid #e5d3c3;border-left:4px solid #2e6b3a;border-radius:8px;padding:6px 12px;margin:0 0 8px;background:#f7fbf5"><div style="font-size:12px;font-weight:700;color:#2e6b3a">'+esc(U('pramH'))+'</div><p style="font-family:\'Tiro Devanagari Sanskrit\',serif;font-size:15.5px;line-height:1.7;margin:2px 0;color:#4a1a0c;white-space:pre-line">'+esc(el.querySelector('.q').textContent)+'</p><div style="font-size:12.5px;color:#8a5a1a;font-weight:600">'+esc(el.querySelector('.src').textContent)+'</div><div style="font-size:14px;color:#4b3f38">'+esc(el.querySelector('.a').textContent)+'</div></div>'}else if(el.classList.contains('tk')){o+='<div style="border-left:4px solid #7a1d12;background:#fffdf7;padding:6px 12px;margin:0 0 8px"><div style="font-size:12.5px;font-weight:700;color:#7a1d12;margin-bottom:3px">'+esc(el.querySelector('.lbl').textContent)+'</div>'+[].map.call(el.querySelectorAll('p'),function(x){return '<p style="font-size:14.5px;line-height:1.7;margin:0 0 5px;color:'+(x.classList.contains('tn')?'#6b4a2e':'#2b1a12')+'">'+esc(x.textContent)+'</p>'}).join('')+'</div>'}else if(el.classList.contains('sr')){o+='<div style="border-left:4px solid #e65100;padding:4px 12px;margin:0 0 8px"><div style="font-size:12.5px;font-weight:700;color:#e65100">'+esc(el.querySelector('summary').textContent)+'</div><ul style="margin:2px 0;padding-left:20px">'+[].map.call(el.querySelectorAll('li'),function(x){return '<li style="font-size:14px;line-height:1.6">'+esc(x.textContent)+'</li>'}).join('')+'</ul></div>'}else if(el.classList.contains('mul')){var lbe=el.querySelector('.lb span'),lb=lbe?lbe.textContent:'';o+='<div style="background:#fff8ee;border:1px solid #f0d9b5;border-radius:10px;padding:8px 12px;margin:8px 0 4px">'+(lb?'<div style="font-size:12.5px;font-weight:700;color:#a06a10;margin-bottom:4px">'+esc(lb)+'</div>':'')+[].map.call(el.querySelectorAll('p'),function(x){return '<p style="font-family:\'Tiro Devanagari Sanskrit\',serif;font-size:16.5px;line-height:1.75;margin:0;color:'+(x.classList.contains('dh')?'#7a1d12;font-weight:700':'#4a1a0c')+';margin-bottom:'+(x.querySelector('span')?'6px':'0')+'">'+(x.querySelector('span')?[].map.call(x.querySelectorAll('span'),function(y){return esc(y.textContent)}).join('<br>'):esc(x.textContent))+'</p>'}).join('')+'</div>'}});return o}
// ---- खोज ----
function norm(s){return String(s||'').toLowerCase().replace(/[।॥,.;:!?'"()\-—]/g,' ').replace(/\s+/g,' ')}
function hay(p){var a=[p.t,F(p,'t')].concat(p.k||[],F(p,'k')||[],p.s||[],F(p,'s')||[],[p.n,F(p,'n')]);for(var k in (p.b||{}))a.push(p.b[k],FB(p,k));p.u.forEach(function(u){var x=unit(u);a=a.concat(x.c,x.h,x.d,((SK.AL[u[0]]||{})[String(u[1])]||[]).map(function(b){return b[2]+' '+b[3].join(' ')}))});p.p.forEach(function(x,j){a.push(x.t,x.a,FA(p,j))});return a.filter(Boolean)}
function search(q){var w=norm(q).trim();if(!w)return home();var ws=w.split(' '),res=[];
 SK.P.forEach(function(p){var H=hay(p),sc=0,snip='';H.forEach(function(t,i){var n=norm(t),g=norm(LANG==='gu'?toGu(t):t),ok=ws.every(function(x){return n.indexOf(x)>=0||g.indexOf(x)>=0});if(ok){sc+=i<2?10:1;if(!snip&&i>1)snip=t}});if(sc)res.push([sc,p,snip])});
 res.sort(function(a,b){return b[0]-a[0]});
 var h=crumb()+'<h3 class="sec">'+U('res')+' — “'+esc(q)+'”</h3>';
 if(!res.length)h+='<p>'+U('none')+'</p>';
 res.slice(0,40).forEach(function(r){var s=r[2]||'';var k=norm(s).indexOf(ws[0]);s=s.length>160?s.slice(Math.max(0,k-60),Math.max(0,k-60)+160)+'…':s;h+='<div class="hit" data-p="'+r[1].id+'"><b>'+esc(F(r[1],'t'))+'</b><small>'+esc(FD(r[1].f)[0])+(s?' · '+esc(VS(s)):'')+'</small></div>'});
 V.innerHTML=h;scrollTo(0,0)}
// ---- मार्ग ----
function route(){var h=decodeURIComponent(location.hash.slice(1));if(!h)return home();if(h[0]==='f')return folder(+h.slice(1));if(h.indexOf('q=')===0)return search(h.slice(2));if(h.indexOf('p-')===0)return prasang(h.slice(2));home()}
addEventListener('hashchange',route);
document.addEventListener('click',function(e){var t=e.target.closest('[data-f],[data-p],[data-go],.cp');if(!t||!V.contains(t))return;
 if(t.classList.contains('cp')){var un=t.closest('.un'),box=un||t.closest('.mul'),txt=[].map.call(box.querySelectorAll(un?'.mul p':'p'),function(x){var sp=x.querySelectorAll('span');return sp.length?[].map.call(sp,function(y){return y.textContent}).join('\n'):x.textContent}).join('\n');(navigator.clipboard?navigator.clipboard.writeText(txt):Promise.reject()).then(function(){t.textContent=U('copied');setTimeout(function(){t.textContent=U('copy')},1500)}).catch(function(){});return}
 if(t.dataset.f!=null)location.hash='f'+t.dataset.f;else if(t.dataset.p)location.hash='p-'+t.dataset.p;else location.hash=t.dataset.go||''});
document.getElementById('skf').addEventListener('submit',function(e){e.preventDefault();var q=document.getElementById('skq').value.trim();location.hash=q?'q='+encodeURIComponent(q):''});
route();
})();
