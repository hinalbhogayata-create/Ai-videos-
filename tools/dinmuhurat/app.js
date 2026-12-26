(function(){
var X=window.PKX,P=window.PK,$=function(i){return document.getElementById(i)};
// ---------- भाषा: हिंदी / English / ગુજરાતી ----------
var LG='hi';
function L(h,e,g){return LG==='en'?e:LG==='gu'?g:h}
// देवनागरी → गुजराती लिपि (नामों के लिए; अंक अंग्रेज़ी ही रहें)
function gj(s){return String(s).replace(/[\u0901-\u0963\u0970-\u097F]/g,function(c){var k=c.charCodeAt(0);if(k===0x0964||k===0x0965)return c;return String.fromCharCode(k+0x180)})}
var EN={};
function addEN(hi,en){hi.forEach(function(h,i){EN[h]=en[i]})}
addEN(['प्रतिपदा','द्वितीया','तृतीया','चतुर्थी','पञ्चमी','षष्ठी','सप्तमी','अष्टमी','नवमी','दशमी','एकादशी','द्वादशी','त्रयोदशी','चतुर्दशी','पूर्णिमा','अमावस्या'],
 ['Pratipada','Dwitiya','Tritiya','Chaturthi','Panchami','Shashthi','Saptami','Ashtami','Navami','Dashami','Ekadashi','Dwadashi','Trayodashi','Chaturdashi','Purnima','Amavasya']);
addEN(['अश्विनी','भरणी','कृत्तिका','रोहिणी','मृगशिरा','आर्द्रा','पुनर्वसु','पुष्य','आश्लेषा','मघा','पूर्वाफाल्गुनी','उत्तराफाल्गुनी','हस्त','चित्रा','स्वाती','विशाखा','अनुराधा','ज्येष्ठा','मूल','पूर्वाषाढा','उत्तराषाढा','श्रवण','धनिष्ठा','शतभिषा','पूर्वाभाद्रपदा','उत्तराभाद्रपदा','रेवती'],
 ['Ashwini','Bharani','Krittika','Rohini','Mrigashira','Ardra','Punarvasu','Pushya','Ashlesha','Magha','Purva Phalguni','Uttara Phalguni','Hasta','Chitra','Swati','Vishakha','Anuradha','Jyeshtha','Mula','Purva Ashadha','Uttara Ashadha','Shravana','Dhanishtha','Shatabhisha','Purva Bhadrapada','Uttara Bhadrapada','Revati']);
addEN(['विष्कम्भ','प्रीति','आयुष्मान्','सौभाग्य','शोभन','अतिगण्ड','सुकर्मा','धृति','शूल','गण्ड','वृद्धि','ध्रुव','व्याघात','हर्षण','वज्र','सिद्धि','व्यतीपात','वरीयान्','परिघ','शिव','सिद्ध','साध्य','शुभ','शुक्ल','ब्रह्म','ऐन्द्र','वैधृति'],
 ['Vishkambha','Priti','Ayushman','Saubhagya','Shobhana','Atiganda','Sukarma','Dhriti','Shula','Ganda','Vriddhi','Dhruva','Vyaghata','Harshana','Vajra','Siddhi','Vyatipata','Variyan','Parigha','Shiva','Siddha','Sadhya','Shubha','Shukla','Brahma','Aindra','Vaidhriti']);
addEN(['बव','बालव','कौलव','तैतिल','गर','वणिज','विष्टि (भद्रा)','किंस्तुघ्न','शकुनि','चतुष्पद','नाग'],['Bava','Balava','Kaulava','Taitila','Gara','Vanija','Vishti (Bhadra)','Kimstughna','Shakuni','Chatushpada','Naga']);
addEN(['मेष','वृषभ','मिथुन','कर्क','सिंह','कन्या','तुला','वृश्चिक','धनु','मकर','कुम्भ','मीन'],['Mesha (Aries)','Vrishabha (Taurus)','Mithuna (Gemini)','Karka (Cancer)','Simha (Leo)','Kanya (Virgo)','Tula (Libra)','Vrishchika (Scorpio)','Dhanu (Sagittarius)','Makara (Capricorn)','Kumbha (Aquarius)','Meena (Pisces)']);
addEN(['चैत्र','वैशाख','ज्येष्ठ','आषाढ','श्रावण','भाद्रपद','आश्विन','कार्तिक','मार्गशीर्ष','पौष','माघ','फाल्गुन'],['Chaitra','Vaishakha','Jyeshtha','Ashadha','Shravana','Bhadrapada','Ashwin','Kartika','Margashirsha','Pausha','Magha','Phalguna']);
addEN(['उद्वेग','चर','लाभ','अमृत','काल','शुभ','रोग'],['Udveg','Char','Labh','Amrit','Kaal','Shubh','Rog']);
// चौघड़िया "शुभ" और योग "शुभ" दोनों का English एक ही: Shubh(a) — ठीक
function N(s){if(s==null)return '';if(LG==='en')return EN[s]||s;if(LG==='gu')return gj(s);return s}
// ---------- स्थान ----------
var REG={uk:{tz:'Europe/London',n:['UK','UK','UK'],c:[['लंदन','London','લંડન',51.5072,-0.1276],['लेस्टर','Leicester','લેસ્ટર',52.6369,-1.1398],['बर्मिंघम','Birmingham','બર્મિંગહામ',52.4862,-1.8904],['मैनचेस्टर','Manchester','માન્ચેસ્ટર',53.4808,-2.2426],['लीड्स','Leeds','લીડ્સ',53.8008,-1.5491],['एडिनबरा','Edinburgh','એડિનબરા',55.9533,-3.1883],['ग्लासगो','Glasgow','ગ્લાસગો',55.8642,-4.2518],['कार्डिफ़','Cardiff','કાર્ડિફ',51.4816,-3.1791]]},
 in:{tz:'Asia/Kolkata',n:['भारत','India','ભારત'],c:[['उज्जैन','Ujjain','ઉજ્જૈન',23.1765,75.7885],['अहमदाबाद','Ahmedabad','અમદાવાદ',23.0225,72.5714],['राजकोट','Rajkot','રાજકોટ',22.3039,70.8022],['वडोदरा','Vadodara','વડોદરા',22.3072,73.1812],['सूरत','Surat','સુરત',21.1702,72.8311],['जामनगर','Jamnagar','જામનગર',22.4707,70.0577],['मुंबई','Mumbai','મુંબઈ',19.076,72.8777],['दिल्ली','Delhi','દિલ્હી',28.6139,77.209]]}};
var LI={hi:0,en:1,gu:2};
var K='dinMuh',S={r:'uk',c:0,l:'hi'};try{var o=JSON.parse(localStorage.getItem(K)||'{}');if(REG[o.r]){S.r=o.r;S.c=Math.min(+o.c||0,REG[o.r].c.length-1)}if(LI[o.l]!=null)S.l=o.l}catch(e){}
var qs=new URLSearchParams(location.search).get('l');if(LI[qs]!=null)S.l=qs;
LG=S.l;
function save(){try{localStorage.setItem(K,JSON.stringify(S))}catch(e){}}
function parts(ms,tz){var o={};new Intl.DateTimeFormat('en-GB',{timeZone:tz,hourCycle:'h23',year:'numeric',month:'numeric',day:'numeric',hour:'numeric',minute:'numeric'}).formatToParts(new Date(ms)).forEach(function(p){o[p.type]=+p.value});return o}
var TZ,DAY0;
function tm(ms){var o=parts(ms,TZ),h=o.hour,mi=o.minute,h12=h%12||12,mm=(mi<10?'0':'')+mi;
 var dd=Math.round((Date.UTC(o.year,o.month-1,o.day)-DAY0)/864e5),sp=dd>0?'<sup>+1</sup>':'';
 if(LG==='en')return '<span class="t">'+h12+':'+mm+' '+(h<12?'am':'pm')+sp+'</span>';
 var ap=h<4?L('रात','','રાત'):h<12?L('सुबह','','સવારે'):h<16?L('दोपहर','','બપોરે'):h<20?L('शाम','','સાંજે'):L('रात','','રાત');
 return '<span class="t">'+ap+' '+h12+':'+mm+sp+'</span>'}
function rng(a,b){return tm(a)+' – '+tm(b)}
function norm(x){x%=360;return x<0?x+360:x}
function scan(a,b,fn){var out=[],step=600000,t=a,cur=fn(a),st=cur?a:null;
 for(t=a+step;t<=b+step;t+=step){var tt=Math.min(t,b),v=fn(tt);if(v!==cur){var lo=tt-step,hi=tt;for(var i=0;i<18;i++){var m=(lo+hi)/2;if(fn(m)===cur)lo=m;else hi=m}
  if(cur)out.push([st,hi]);else st=hi;cur=v}if(tt>=b)break}
 if(cur)out.push([st,b]);return out}
var CH=['उद्वेग','चर','लाभ','अमृत','काल','शुभ','रोग'],CHQ=[0,1,2,2,0,2,0],DS=[0,3,6,2,5,1,4];
function CHW(n){return {'अमृत':L('पूजा, जप, गृह-कार्य, सभी शुभ कार्य','Puja, japa, home matters, all auspicious work','પૂજા, જપ, ગૃહ-કાર્ય, બધાં શુભ કાર્ય'),
 'शुभ':L('विवाह-मांगलिक, शिक्षा, धार्मिक कार्य','Weddings and auspicious rites, education, religious work','વિવાહ-માંગલિક, શિક્ષણ, ધાર્મિક કાર્ય'),
 'लाभ':L('व्यापार, खरीदारी, नया काम, नौकरी','Business, shopping, new work, job','વેપાર, ખરીદી, નવું કામ, નોકરી'),
 'चर':L('यात्रा, वाहन, घूमना-फिरना','Travel, vehicles, outings','યાત્રા, વાહન, હરવું-ફરવું')}[n]}
var RAHU=[8,2,7,5,6,4,3],YAMA=[5,4,3,2,1,7,6],GULI=[7,6,5,4,3,2,1],DURM={0:[14],1:[9,12],2:[4],3:[8],4:[6,12],5:[4,9],6:[1,2]};
function NG(i){return [
 [L('क्षिप्र (लघु)','Kshipra (light)','ક્ષિપ્ર (લઘુ)'),L('व्यापार, दवाई आरम्भ, शिक्षा, आभूषण, यात्रा','Business, starting medicine, education, jewellery, travel','વેપાર, દવા શરૂ કરવી, શિક્ષણ, આભૂષણ, યાત્રા'),2],
 [L('उग्र (क्रूर)','Ugra (fierce)','ઉગ્ર (ક્રૂર)'),L('शुभ-मांगलिक कार्य टालें; साहसिक/कठोर कार्य ही करें','Avoid auspicious rites; only bold or hard tasks','શુભ-માંગલિક કાર્ય ટાળો; સાહસિક/કઠોર કાર્ય જ કરો'),0],
 [L('मिश्र','Mishra (mixed)','મિશ્ર'),L('दैनिक कार्य, अग्निहोत्र; बड़े शुभ कार्य टालें','Daily work, agnihotra; avoid big auspicious events','દૈનિક કાર્ય, અગ્નિહોત્ર; મોટાં શુભ કાર્ય ટાળો'),1],
 [L('स्थिर (ध्रुव)','Sthira (fixed)','સ્થિર (ધ્રુવ)'),L('गृह प्रवेश, नींव, बीज बोना, स्थायी कार्य, अभिषेक','House-warming, foundation, sowing, lasting work, abhishek','ગૃહપ્રવેશ, પાયો, બીજ વાવવું, સ્થાયી કાર્ય, અભિષેક'),2],
 [L('मृदु (मैत्र)','Mridu (gentle)','મૃદુ (મૈત્ર)'),L('वस्त्र-आभूषण, संगीत-कला, मित्रता, मांगलिक कार्य','Clothes and jewellery, music and arts, friendship, auspicious rites','વસ્ત્ર-આભૂષણ, સંગીત-કલા, મિત્રતા, માંગલિક કાર્ય'),2],
 [L('तीक्ष्ण (दारुण)','Tikshna (sharp)','તીક્ષ્ણ (દારુણ)'),L('शुभ-मांगलिक कार्य टालें; शान्ति-अनुष्ठान ठीक','Avoid auspicious rites; shanti rituals are fine','શુભ-માંગલિક કાર્ય ટાળો; શાંતિ-અનુષ્ઠાન યોગ્ય'),0],
 [L('चर (चल)','Chara (moving)','ચર (ચલ)'),L('यात्रा, वाहन खरीदना, बगीचा, परिवर्तन के कार्य','Travel, buying a vehicle, garden, work involving change','યાત્રા, વાહન ખરીદવું, બગીચો, પરિવર્તનનાં કાર્ય'),2]][i]}
var NGI=[0,1,2,3,4,5,6,0,5,1,1,3,0,4,6,2,4,5,5,1,3,6,6,6,1,3,4];
function VN(i){return L(['रविवार','सोमवार','मंगलवार','बुधवार','गुरुवार','शुक्रवार','शनिवार'][i],['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'][i],['રવિવાર','સોમવાર','મંગળવાર','બુધવાર','ગુરુવાર','શુક્રવાર','શનિવાર'][i])}
function VW(i){return L(['सरकारी कार्य, औषधि, पिता/गुरु सम्बन्धी कार्य ठीक','शुभ वार; सभी मांगलिक कार्यों हेतु अच्छा','क्रूर वार; भूमि, साहस, शल्य कार्य ठीक; मांगलिक कार्य टालें','शुभ वार; व्यापार, शिक्षा, लेखन हेतु अच्छा','अति शुभ; विवाह, विद्या, धार्मिक कार्य','शुभ वार; विवाह, वस्त्र-आभूषण, कला','क्रूर वार; स्थायी कार्य, लोहा/मशीन; मांगलिक कार्य टालें'][i],
 ['Government work, medicine, matters of father or guru','Auspicious day; good for all auspicious rites','Harsh day; land, courage, surgery are fine; avoid auspicious rites','Auspicious day; good for business, education, writing','Very auspicious; marriage, learning, religious work','Auspicious day; marriage, clothes and jewellery, arts','Harsh day; lasting work, iron and machines; avoid auspicious rites'][i],
 ['સરકારી કાર્ય, ઔષધિ, પિતા/ગુરુ સંબંધી કાર્ય યોગ્ય','શુભ વાર; બધાં માંગલિક કાર્ય માટે સારો','ક્રૂર વાર; જમીન, સાહસ, શસ્ત્રક્રિયા યોગ્ય; માંગલિક કાર્ય ટાળો','શુભ વાર; વેપાર, શિક્ષણ, લેખન માટે સારો','અતિ શુભ; વિવાહ, વિદ્યા, ધાર્મિક કાર્ય','શુભ વાર; વિવાહ, વસ્ત્ર-આભૂષણ, કલા','ક્રૂર વાર; સ્થાયી કાર્ય, લોખંડ/મશીન; માંગલિક કાર્ય ટાળો'][i])}
function pk(i){return i<15?L('शुक्ल','Shukla','શુક્લ'):L('कृष्ण','Krishna','કૃષ્ણ')}
function tname(i){return N(i===29?'अमावस्या':P.TITHI[i%15])+' ('+pk(i)+')'}
function BADN(k){return {rahu:L('राहुकाल','Rahu Kaal','રાહુકાળ'),yama:L('यमगण्ड','Yamaganda','યમગંડ'),guli:L('गुलिक काल','Gulika Kaal','ગુલિક કાળ'),durm:L('दुर्मुहूर्त','Durmuhurta','દુર્મુહૂર્ત'),durmn:L('दुर्मुहूर्त (रात्रि)','Durmuhurta (night)','દુર્મુહૂર્ત (રાત્રિ)'),bhadra:L('भद्रा (विष्टि करण)','Bhadra (Vishti karana)','ભદ્રા (વિષ્ટિ કરણ)')}[k]}
function sub(segs,bad){bad.forEach(function(b){var o=[];segs.forEach(function(s){if(b[1]<=s[0]||b[0]>=s[1]){o.push(s);return}if(b[0]>s[0])o.push([s[0],b[0],s[2]]);if(b[1]<s[1])o.push([b[1],s[1],s[2]])});segs=o});return segs}
function ymd(d){return d.getUTCFullYear()+'-'+('0'+(d.getUTCMonth()+1)).slice(-2)+'-'+('0'+d.getUTCDate()).slice(-2)}
var LAST={};
function run(){
 var R=REG[S.r],C=R.c[S.c],lat=C[3],lon=C[4];TZ=R.tz;
 var v=$('dmD').value.split('-'),y=+v[0],m=+v[1],d=+v[2];if(!y)return;
 DAY0=Date.UTC(y,m-1,d);var nx=new Date(DAY0+864e5),pv=new Date(DAY0-864e5);
 var st=X.sunTimes(y,m,d,lat,lon),rise=st.rise,set=st.set,nr=X.sunTimes(nx.getUTCFullYear(),nx.getUTCMonth()+1,nx.getUTCDate(),lat,lon).rise,
  ps=X.sunTimes(pv.getUTCFullYear(),pv.getUTCMonth()+1,pv.getUTCDate(),lat,lon).set;
 var wd=new Date(DAY0).getUTCDay(),c=P.compute(rise+60000,{y:y,m:m,d:d},lat,lon);
 var ti=c.tithiIdx,ni=X.NAKS.indexOf(c.naks),yi=X.YOGA.indexOf(c.yoga);
 var dl=(set-rise)/8,mu=(set-rise)/15,nm=(nr-set)/15,pnm=(rise-ps)/15;
 var part=function(k){return [rise+(k-1)*dl,rise+k*dl]};
 var bad=[[BADN('rahu')].concat(part(RAHU[wd])),[BADN('yama')].concat(part(YAMA[wd])),[BADN('guli')].concat(part(GULI[wd]))];
 DURM[wd].forEach(function(k){bad.push([BADN('durm'),rise+(k-1)*mu,rise+k*mu])});
 if(wd===2)bad.push([BADN('durmn'),set+6*nm,set+7*nm]);
 var kf=function(t){var k=Math.floor(norm(X.moonLon(t)-X.sunLon(t))/6);return /विष्टि/.test(X.karName(k+1))};
 scan(rise,nr,kf).forEach(function(s){bad.push([BADN('bhadra'),s[0],s[1]])});
 var pf=function(t){return norm(X.moonLon(t)-X.ayan(t))>=293.3333};var pan=scan(rise,nr,pf);
 bad.sort(function(a,b){return a[1]-b[1]});bad=bad.reduce(function(o,x){var l=o[o.length-1];if(l&&l[0]===x[0]&&x[1]-l[2]<120000){l[2]=Math.max(l[2],x[2])}else o.push(x.slice());return o},[]);
 var ch=[],i,s=DS[wd],ns=(s+5)%7;for(i=0;i<8;i++)ch.push([CH[(s+i)%7],rise+i*dl,rise+(i+1)*dl,0]);
 var ndl=(nr-set)/8;for(i=0;i<8;i++)ch.push([CH[(((ns-2*i)%7)+7)%7],set+i*ndl,set+(i+1)*ndl,1]);
 var abh=[rise+7*mu,rise+8*mu];
 var h='',dt=$('dmD').value.split('-').reverse().join('-'),place=C[LI[LG]]+', '+R.n[LI[LG]];
 var tEnd=c.tEnd,nEnd=c.nEnd;
 h+='<section class="dc pc"><h2>🕉️ '+VN(wd)+' · '+dt+' <small>'+place+'</small></h2><div class="pg">'+
  '<div><i>'+L('सूर्योदय','Sunrise','સૂર્યોદય')+'</i>'+tm(rise)+'</div><div><i>'+L('सूर्यास्त','Sunset','સૂર્યાસ્ત')+'</i>'+tm(set)+'</div>'+
  '<div class="w2"><i>'+L('तिथि','Tithi','તિથિ')+'</i><b>'+tname(ti)+'</b>'+(tEnd&&tEnd<nr?' <small>'+L(tm(tEnd)+' तक, फिर '+tname((ti+1)%30),'till '+tm(tEnd)+', then '+tname((ti+1)%30),tm(tEnd)+' સુધી, પછી '+tname((ti+1)%30))+'</small>':'')+'</div>'+
  '<div class="w2"><i>'+L('नक्षत्र','Nakshatra','નક્ષત્ર')+'</i><b>'+N(c.naks)+'</b>'+(nEnd&&nEnd<nr?' <small>'+L(tm(nEnd)+' तक, फिर '+N(X.NAKS[(ni+1)%27]),'till '+tm(nEnd)+', then '+N(X.NAKS[(ni+1)%27]),tm(nEnd)+' સુધી, પછી '+N(X.NAKS[(ni+1)%27]))+'</small>':'')+'</div>'+
  '<div><i>'+L('योग','Yoga','યોગ')+'</i><b>'+N(c.yoga)+'</b></div><div><i>'+L('करण','Karana','કરણ')+'</i><b>'+N(c.kar1)+'</b></div><div><i>'+L('चन्द्र राशि','Moon sign','ચંદ્ર રાશિ')+'</i><b>'+N(c.moonR)+'</b></div><div><i>'+L('मास','Month','માસ')+'</i><b>'+N(c.pmasa)+'</b></div></div></section>';
 var abOK=wd!==3;
 function tl(a0,b0){var pts=[a0,b0];bad.forEach(function(x){pts.push(x[1],x[2])});ch.forEach(function(x){pts.push(x[1],x[2])});if(abOK)pts.push(abh[0],abh[1]);
  pts=pts.filter(function(t){return t>=a0&&t<=b0}).sort(function(p,q){return p-q});var u=[];pts.forEach(function(t){if(!u.length||t-u[u.length-1]>30000)u.push(t)});
  var rows=[];for(var k=0;k+1<u.length;k++){var m=(u[k]+u[k+1])/2,bn=[];bad.forEach(function(x){if(x[1]<=m&&x[2]>m&&bn.indexOf(x[0])<0)bn.push(x[0])});
   var cc=ch.filter(function(x){return x[1]<=m&&x[2]>m})[0],cn=cc?cc[0]:'',q=cc?CHQ[CH.indexOf(cn)]:0,cls,lab;
   if(bn.length){cls='b';lab=bn.join(' + ')}else if(abOK&&abh[0]<=m&&abh[1]>m){cls='a';lab='⭐ '+L('अभिजित मुहूर्त','Abhijit Muhurta','અભિજિત મુહૂર્ત')}else if(q===2){cls='g';lab=cn}else if(q===1){cls='c';lab=cn}else{cls='x';lab=cn}
   var Lr=rows[rows.length-1];
   if(Lr&&Lr.cls===cls&&(cls==='g'||cls==='x'||cls==='b'||Lr.lab===lab)){Lr.b=u[k+1];lab.split(' + ').forEach(function(z){if(Lr.ls.indexOf(z)<0)Lr.ls.push(z)})}else rows.push({a:u[k],b:u[k+1],cls:cls,lab:lab,ls:lab.split(' + ')})}
  return rows.filter(function(r){return r.b-r.a>=60000})}
 var CG=L('चौघड़िया','choghadiya','ચોઘડિયું');
 var TX={g:['✅',L('शुभ समय','Auspicious time','શુભ સમય'),CG],a:['⭐',L('सर्वश्रेष्ठ','Best','સર્વશ્રેષ્ઠ'),''],c:['🟡',L('चर — यात्रा हेतु ठीक','Char — fine for travel','ચર — યાત્રા માટે યોગ્ય'),CG],x:['⚪',L('सामान्य — शुभ कार्य टालें','Ordinary — avoid auspicious work','સામાન્ય — શુભ કાર્ય ટાળો'),CG],b:['⛔',L('अशुभ — शुभ कार्य न करें','Inauspicious — no auspicious work','અશુભ — શુભ કાર્ય ન કરો'),'']};
 function chn(ls){return ls.map(N).join(', ')}
 function rowH(r){var T=TX[r.cls],nm=r.cls==='g'||r.cls==='x'||r.cls==='c'?chn(r.ls)+' '+T[2]:r.cls==='b'?r.ls.join(' + '):r.lab;
  return '<li class="r'+r.cls+'"><span class="rt">'+tm(r.a)+'<i>–</i>'+tm(r.b)+'</span><span class="rl"><b>'+(r.cls==='a'?nm:T[0]+' '+T[1])+'</b><small>'+(r.cls==='a'?L('दिन का सर्वश्रेष्ठ मुहूर्त — लगभग हर शुभ कार्य','The best muhurta of the day — for almost any auspicious work','દિવસનું સર્વશ્રેષ્ઠ મુહૂર્ત — લગભગ દરેક શુભ કાર્ય'):r.cls==='g'?nm+' — '+r.ls.map(CHW).filter(Boolean)[0]:nm)+'</small></span></li>'}
 var chip=function(c,n,a0,b0){return '<span class="ck '+c+'"><b>'+n+'</b><span>'+tm(a0)+' – '+tm(b0)+'</span></span>'};
 var sm=chip('kb','🌅 '+L('ब्रह्म मुहूर्त','Brahma Muhurta','બ્રહ્મ મુહૂર્ત'),rise-2*pnm,rise-pnm)+(abOK?chip('ka','⭐ '+L('अभिजित','Abhijit','અભિજિત'),abh[0],abh[1]):'<span class="ck kx"><b>⭐ '+L('अभिजित','Abhijit','અભિજિત')+'</b><span>'+L('बुधवार को वर्जित','Not on Wednesday','બુધવારે વર્જિત')+'</span></span>');
 bad.forEach(function(x){sm+=chip('kn','⛔ '+x[0],x[1],x[2])});
 sm+=chip('kp','🪔 '+L('प्रदोष','Pradosh','પ્રદોષ'),set,set+3*nm);
 pan.forEach(function(x){sm+=chip('kn','⚠️ '+L('पंचक','Panchak','પંચક'),x[0],x[1])});
 // ---- अनुशंसित (recommended) मुहूर्त: प्रातः · मध्याह्न · सायं-शयन ----
 (function(){var o=parts(rise,TZ),off=Date.UTC(o.year,o.month-1,o.day,o.hour,o.minute)-Math.floor(rise/60000)*60000,noon=(rise+set)/2,bed=DAY0+22*36e5-off;
  var all=tl(rise,set).concat(tl(set,nr)).filter(function(r){return r.cls==='g'||r.cls==='a'});
  var PER=[['🌅',L('प्रातः (सुबह)','Morning','પ્રાતઃ (સવાર)'),rise,noon,L('सूर्योदय से मध्याह्न तक — सबसे उत्तम','Sunrise to midday — the best','સૂર્યોદયથી મધ્યાહ્ન સુધી — સૌથી ઉત્તમ')],
   ['☀️',L('मध्याह्न (दोपहर)','Midday / afternoon','મધ્યાહ્ન (બપોર)'),noon,set,L('मध्याह्न से सूर्यास्त तक','Midday to sunset','મધ્યાહ્નથી સૂર્યાસ્ત સુધી')],
   ['🌙',L('सायं · शयन से पहले','Evening · before bed','સાંજ · શયન પહેલાં'),set,Math.max(bed,set+36e5),L('सूर्यास्त से रात 10 बजे तक','Sunset to 10 pm','સૂર્યાસ્તથી રાત્રે 10 વાગ્યા સુધી')]];
  var cols=PER.map(function(P,pi){var li=[];all.forEach(function(r){var md=(r.a+r.b)/2,k=md<noon?0:md<set?1:(r.a<PER[2][3]?2:-1);if(k!==pi)return;var a=r.a,b=pi===2?Math.min(r.b,PER[2][3]):r.b;if(b-a>=20*60000||r.cls==='a')li.push({a:a,b:b,r:r})});
   li.sort(function(x,y){return (y.r.cls==='a')-(x.r.cls==='a')||(y.b-y.a)-(x.b-x.a)});li=li.slice(0,2).sort(function(x,y){return x.a-y.a});
   var body=li.length?li.map(function(x){var nm=x.r.cls==='a'?'⭐ '+L('अभिजित','Abhijit','અભિજિત'):chn(x.r.ls);var w=x.r.cls==='a'?'':CHW(x.r.ls[0])||'';
     return '<div class="rci"><span class="t2">'+tm(x.a)+' – '+tm(x.b)+'</span><b>'+nm+'</b>'+(w?'<small>'+w+'</small>':'')+'</div>'}).join('')
    :'<div class="rci rno">'+L('इस समय में कोई साफ़ शुभ मुहूर्त नहीं','No clear auspicious time in this part','આ સમયમાં કોઈ સ્પષ્ટ શુભ મુહૂર્ત નથી')+'</div>';
   return '<div class="rcc'+(pi===0?' rc1':'')+'"><h3>'+P[0]+' '+P[1]+(pi===0&&li.length?' <em>'+L('अनुशंसित','Recommended','ભલામણ')+'</em>':'')+'</h3><p>'+P[4]+'</p>'+body+'</div>'});
  h+='<section class="dc rec"><h2>⭐ '+L('अनुशंसित मुहूर्त','Recommended muhurat','ભલામણ કરેલ મુહૂર્ત')+' <small>'+L('राहुकाल, यमगण्ड, गुलिक, दुर्मुहूर्त व भद्रा हटाकर — शुभ कार्य हेतु सबसे अच्छे समय','Rahu Kaal, Yamaganda, Gulika, Durmuhurta and Bhadra removed — the best times for auspicious work','રાહુકાળ, યમગંડ, ગુલિક, દુર્મુહૂર્ત અને ભદ્રા કાઢીને — શુભ કાર્ય માટે સૌથી સારા સમય')+'</small></h2><div class="rcg">'+cols.join('')+'</div></section>'})();
 h+='<section class="dc sm"><h2>📌 '+L('आज के सभी मुहूर्त — एक नज़र में','All muhurtas of the day — at a glance','આજનાં બધાં મુહૂર્ત — એક નજરે')+'</h2><div class="cks">'+sm+'</div>'+(pan.length?'<p class="nt">'+L('पंचक में दक्षिण दिशा की यात्रा, लकड़ी-संग्रह, छत डालना, चारपाई बनाना टालें।','During Panchak avoid travel to the south, collecting wood, laying a roof and making a bed.','પંચકમાં દક્ષિણ દિશાની યાત્રા, લાકડાં ભેગાં કરવાં, છત નાખવી, ખાટલો બનાવવો ટાળો.')+'</p>':'')+'</section>';
 var dayR=tl(rise,set),ngtR=tl(set,nr),gs=dayR.filter(function(r){return r.cls==='g'||r.cls==='a'});
 h+='<section class="dc tlx"><h2>☀️ '+L('दिन का समय-क्रम','Daytime timeline','દિવસનો સમય-ક્રમ')+' <small>'+L('सूर्योदय '+tm(rise)+' से सूर्यास्त '+tm(set)+' तक · ✅ = यहाँ से यहाँ तक सब शुभ','Sunrise '+tm(rise)+' to sunset '+tm(set)+' · ✅ = auspicious throughout','સૂર્યોદય '+tm(rise)+' થી સૂર્યાસ્ત '+tm(set)+' સુધી · ✅ = અહીંથી અહીં સુધી બધું શુભ')+'</small></h2><ul class="rw">'+dayR.map(rowH).join('')+'</ul>'+
  (gs.length?'':'<p class="nt">'+L('आज दिन में कोई साफ़ शुभ समय नहीं बचा — आवश्यक हो तो आचार्य से परामर्श करें।','No clear auspicious time is left today — consult the Acharya if needed.','આજે દિવસમાં કોઈ સ્પષ્ટ શુભ સમય બાકી નથી — જરૂર હોય તો આચાર્યની સલાહ લો.')+'</p>')+
  '<p class="nt">'+L('✅ शुभ = अमृत, शुभ, लाभ चौघड़िया जिनमें से राहुकाल, यमगण्ड, गुलिक, दुर्मुहूर्त और भद्रा का समय हटा दिया गया है।','✅ Auspicious = Amrit, Shubh and Labh choghadiya, with Rahu Kaal, Yamaganda, Gulika, Durmuhurta and Bhadra removed.','✅ શુભ = અમૃત, શુભ, લાભ ચોઘડિયાં, જેમાંથી રાહુકાળ, યમગંડ, ગુલિક, દુર્મુહૂર્ત અને ભદ્રાનો સમય કાઢી નાખ્યો છે.')+'</p></section>';
 h+='<details class="dc chd"><summary>🌙 '+L('रात का समय-क्रम (सूर्यास्त से अगले सूर्योदय तक)','Night timeline (sunset to next sunrise)','રાતનો સમય-ક્રમ (સૂર્યાસ્તથી બીજા સૂર્યોદય સુધી)')+'</summary><ul class="rw" style="margin-top:10px">'+ngtR.map(rowH).join('')+'</ul></details>';
 var g=NG(NGI[ni]),tn=ti%15,notes=[];
 notes.push('<li class="z'+g[2]+'"><b>'+L('नक्षत्र','Nakshatra','નક્ષત્ર')+' '+N(c.naks)+' — '+g[0]+'</b><small>'+g[1]+'</small></li>');
 notes.push('<li class="z'+(wd===2||wd===6?0:2)+'"><b>'+VN(wd)+'</b><small>'+VW(wd)+'</small></li>');
 if(ti===29)notes.push('<li class="z0"><b>'+N('अमावस्या')+'</b><small>'+L('नये शुभ कार्य टालें; पितृ-तर्पण, दान, शान्ति कर्म उत्तम','Avoid new auspicious work; pitru-tarpan, charity and shanti rites are best','નવાં શુભ કાર્ય ટાળો; પિતૃ-તર્પણ, દાન, શાંતિ કર્મ ઉત્તમ')+'</small></li>');
 else if(tn===3||tn===8||tn===13)notes.push('<li class="z0"><b>'+L('रिक्ता तिथि','Rikta tithi','રિક્તા તિથિ')+' ('+N(P.TITHI[tn])+')</b><small>'+L('नये शुभ कार्य का आरम्भ टालें','Avoid starting new auspicious work','નવાં શુભ કાર્યની શરૂઆત ટાળો')+'</small></li>');
 else if(tn===10)notes.push('<li class="z1"><b>'+N('एकादशी')+'</b><small>'+L('व्रत, विष्णु पूजा; अन्न-संबंधी बड़े आयोजन टालें','Fasting, Vishnu puja; avoid big food-related events','વ્રત, વિષ્ણુ પૂજા; અન્ન-સંબંધી મોટાં આયોજન ટાળો')+'</small></li>');
 else if(ti===14)notes.push('<li class="z2"><b>'+N('पूर्णिमा')+'</b><small>'+L('सत्यनारायण कथा, व्रत, दान, पूजा हेतु उत्तम','Excellent for Satyanarayan katha, fasting, charity and puja','સત્યનારાયણ કથા, વ્રત, દાન, પૂજા માટે ઉત્તમ')+'</small></li>');
 else notes.push('<li class="z2"><b>'+L('तिथि','Tithi','તિથિ')+' '+N(P.TITHI[tn])+'</b><small>'+L('सामान्य शुभ कार्यों हेतु ठीक','Fine for ordinary auspicious work','સામાન્ય શુભ કાર્યો માટે યોગ્ય')+'</small></li>');
 if(yi===16||yi===26)notes.push('<li class="z0"><b>'+N(c.yoga)+' '+L('योग','yoga','યોગ')+'</b><small>'+L('शुभ-मांगलिक कार्य टालें','Avoid auspicious rites','શુભ-માંગલિક કાર્ય ટાળો')+'</small></li>');
 h+='<details class="dc chd dn"><summary>📋 '+L('आज का दिन किन कामों के लिए','What the day is good for','આજનો દિવસ કયાં કામો માટે')+'</summary><ul class="nl" style="margin-top:10px">'+notes.join('')+'</ul></details>';
 var row=function(x){var q=CHQ[CH.indexOf(x[0])];return '<li class="c'+q+'"><b>'+N(x[0])+'</b>'+rng(x[1],x[2])+'</li>'};
 h+='<details class="dc chd"><summary>🕰️ '+L('पूरा चौघड़िया — दिन और रात','Full choghadiya — day and night','આખું ચોઘડિયું — દિવસ અને રાત')+'</summary><div class="cg"><div><h3>☀️ '+L('दिन','Day','દિવસ')+'</h3><ul>'+ch.slice(0,8).map(row).join('')+'</ul></div><div><h3>🌙 '+L('रात','Night','રાત')+'</h3><ul>'+ch.slice(8).map(row).join('')+'</ul></div></div>'+
  '<p class="nt">'+L('हरा = शुभ (अमृत, शुभ, लाभ) · पीला = चर (यात्रा हेतु) · लाल = अशुभ (रोग, काल, उद्वेग)','Green = auspicious (Amrit, Shubh, Labh) · Yellow = Char (for travel) · Red = inauspicious (Rog, Kaal, Udveg)','લીલું = શુભ (અમૃત, શુભ, લાભ) · પીળું = ચર (યાત્રા માટે) · લાલ = અશુભ (રોગ, કાળ, ઉદ્વેગ)')+'</p></details>';
 $('dmOut').innerHTML=h;
 LAST={dt:dt,place:place,wd:wd};
}
// ---------- स्थिर पाठ (भाषा के अनुसार) ----------
function ui(){
 document.documentElement.lang=LG==='gu'?'gu':LG==='en'?'en':'hi';
 var hd=document.querySelector('.dh');if(hd){hd.querySelector('h1').textContent=L('दिवस मुहूर्त','Din Muhurat','દિવસ મુહૂર્ત');hd.querySelector('p').textContent=L('दिनांक चुनें — उस दिन के शुभ समय, राहुकाल, चौघड़िया और पूरा मुहूर्त-विचार','Pick a date — that day\u2019s auspicious times, Rahu Kaal, choghadiya and full muhurta','તારીખ પસંદ કરો — તે દિવસના શુભ સમય, રાહુકાળ, ચોઘડિયું અને આખો મુહૂર્ત-વિચાર')}
 $('dmT').textContent=L('आज','Today','આજ');$('dmP').setAttribute('aria-label',L('पिछला दिन','Previous day','પાછલો દિવસ'));$('dmN').setAttribute('aria-label',L('अगला दिन','Next day','આગલો દિવસ'));
 var rb=document.querySelector('#dmR [data-r=in]');if(rb)rb.textContent='🇮🇳 '+REG.in.n[LI[LG]];
 var fn=document.querySelector('.dm .fn');if(fn)fn.innerHTML=L('गणना स्थानीय सूर्योदय-सूर्यास्त और खगोलीय सूत्रों (लाहिरी अयनांश) से फ़ोन पर ही होती है — बिना नेट के भी।<br>विवाह, गृह प्रवेश जैसे बड़े संस्कारों हेतु आचार्य से विस्तृत मुहूर्त अवश्य दिखवाएँ।',
  'Worked out on your phone from local sunrise-sunset and astronomical formulae (Lahiri ayanamsha) — works offline too.<br>For big ceremonies such as weddings or house-warming, please get a detailed muhurta from the Acharya.',
  'ગણતરી સ્થાનિક સૂર્યોદય-સૂર્યાસ્ત અને ખગોળીય સૂત્રો (લાહિરી અયનાંશ) થી ફોન પર જ થાય છે — નેટ વગર પણ.<br>વિવાહ, ગૃહપ્રવેશ જેવા મોટા સંસ્કારો માટે આચાર્ય પાસે વિસ્તૃત મુહૂર્ત અવશ્ય જોવડાવો.');
 document.querySelectorAll('#dmLg button').forEach(function(b){b.classList.toggle('on',b.dataset.l===LG)});
 var pb=$('dmPdf');if(pb)pb.textContent='📄 '+L('PDF बनाएँ / WhatsApp पर भेजें','Make PDF / send on WhatsApp','PDF બનાવો / WhatsApp પર મોકલો');
 document.title=L('दिवस मुहूर्त','Din Muhurat','દિવસ મુહૂર્ત')+' · Niyati';
}
function fillC(){$('dmC').innerHTML=REG[S.r].c.map(function(x,i){return '<option value="'+i+'"'+(i===S.c?' selected':'')+'>'+x[LI[LG]]+'</option>'}).join('');
 document.querySelectorAll('#dmR button').forEach(function(b){b.classList.toggle('on',b.dataset.r===S.r)})}
function today(){var o=parts(Date.now(),REG[S.r].tz);return ymd(new Date(Date.UTC(o.year,o.month-1,o.day)))}
function shift(n){var v=$('dmD').value.split('-');$('dmD').value=ymd(new Date(Date.UTC(+v[0],v[1]-1,+v[2])+n*864e5));run()}
document.querySelectorAll('#dmR button').forEach(function(b){b.onclick=function(){S.r=b.dataset.r;S.c=0;save();fillC();run()}});
document.querySelectorAll('#dmLg button').forEach(function(b){b.onclick=function(){S.l=LG=b.dataset.l;save();ui();fillC();run();var m=$('dmMsg');if(m)m.innerHTML=''}});
$('dmC').onchange=function(){S.c=+this.value;save();run()};
$('dmD').onchange=run;$('dmP').onclick=function(){shift(-1)};$('dmN').onclick=function(){shift(1)};$('dmT').onclick=function(){$('dmD').value=today();run()};
// ---------- PDF + WhatsApp ----------
var pb=$('dmPdf');if(pb)pb.onclick=function(){
 if(!window.NPDF){$('dmMsg').textContent=L('PDF अभी तैयार नहीं — पेज दोबारा खोलें।','PDF not ready — please reload the page.','PDF હજી તૈયાર નથી — પેજ ફરી ખોલો.');return}
 var c=$('dmOut').cloneNode(true);
 c.querySelectorAll('details').forEach(function(d){var s=document.createElement('section');s.className=d.className;var sm=d.querySelector('summary');var h2=document.createElement('h2');h2.innerHTML=sm?sm.innerHTML:'';s.appendChild(h2);if(sm)sm.remove();while(d.firstChild)s.appendChild(d.firstChild);d.replaceWith(s)});
 c.querySelectorAll('.dn').forEach(function(e){e.classList.remove('dn')});
 var css=[].map.call(document.querySelectorAll('style'),function(s){return /\.dc\{|\.rw li|\.cks/.test(s.textContent)?s.textContent:''}).join('');
 var blocks=['<style>'+css+'.dc{break-inside:avoid;page-break-inside:avoid;box-shadow:none}.npg .dc{margin:0 0 10px}.npg .dc h2{color:#fff!important;font-size:17px!important;margin:0 0 8px!important}.npg .dc h2 small{color:#ffe8c0!important;display:inline;font-size:12.5px;margin-left:6px}</style>'].concat([].map.call(c.children,function(x){return x.outerHTML}));
 blocks[1]=blocks[0]+blocks[1];blocks.shift();
 var ttl=L('दिवस मुहूर्त','Din Muhurat — daily muhurta','દિવસ મુહૂર્ત');
 NPDF.make({title:ttl,sub:VN(LAST.wd)+' · '+LAST.dt+' · '+LAST.place,blocks:blocks,en:LG==='en',
  filename:'Din-Muhurat-'+LAST.dt+'-'+REG[S.r].c[S.c][1].replace(/\W+/g,'')+(LG==='hi'?'':'-'+LG)+'.pdf',msg:$('dmMsg')}).catch(function(){});
};
ui();fillC();var qd=new URLSearchParams(location.search).get('d');$('dmD').value=/^\d{4}-\d\d-\d\d$/.test(qd||'')?qd:today();run();
})();
