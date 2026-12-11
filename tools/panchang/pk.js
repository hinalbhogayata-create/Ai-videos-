
(function(){
var D2R=Math.PI/180;
function sin(x){return Math.sin(x*D2R)}function cos(x){return Math.cos(x*D2R)}
function norm(x){x%=360;return x<0?x+360:x}
function T(ms){return (ms/86400000+2440587.5-2451545)/36525}
var AY0=23.85306;
function ayan(ms){return AY0+0.0139694*T(ms)*100}
var MT=[[6.288774,0,0,1,0],[1.274027,2,0,-1,0],[0.658314,2,0,0,0],[0.213618,0,0,2,0],[-0.185116,0,1,0,0],[-0.114332,0,0,0,2],[0.058793,2,0,-2,0],[0.057066,2,-1,-1,0],[0.053322,2,0,1,0],[0.045758,2,-1,0,0],[-0.040923,0,1,-1,0],[-0.034720,1,0,0,0],[-0.030383,0,1,1,0],[0.015327,2,0,0,-2],[-0.012528,0,0,1,2],[0.010980,0,0,1,-2],[0.010675,4,0,-1,0],[0.010034,0,0,3,0],[0.008548,4,0,-2,0],[-0.007888,2,1,-1,0],[-0.006766,2,1,0,0],[-0.005163,1,0,-1,0],[0.004987,1,1,0,0],[0.004036,2,-1,1,0],[0.003994,2,0,2,0],[0.003861,4,0,0,0],[0.003665,2,0,-3,0]];
function moonLon(ms){var t=T(ms);
var Lp=218.3164477+481267.88123421*t,d=297.8501921+445267.1114034*t,m=357.5291092+35999.0502909*t,mp=134.9633964+477198.8675055*t,f=93.2720950+483202.0175233*t;
var s=0;for(var i=0;i<MT.length;i++){var k=MT[i];s+=k[0]*sin(k[1]*d+k[2]*m+k[3]*mp+k[4]*f)}
return norm(Lp+s)}
function sunLon(ms){var t=T(ms);var L0=280.46646+36000.76983*t,M=357.52911+35999.05029*t;
var C=(1.914602-0.004817*t)*sin(M)+0.019993*sin(2*M)+0.000289*sin(3*M);
return norm(L0+C-0.00569-0.00478*sin(125.04-1934.136*t))}
function helio(el,t){
var a=el[0]+el[1]*t,e=el[2]+el[3]*t,I=el[4]+el[5]*t,L=el[6]+el[7]*t,wb=el[8]+el[9]*t,O=el[10]+el[11]*t;
var w=wb-O,M=norm(L-wb);if(M>180)M-=360;M*=D2R;
var E=M+e*Math.sin(M);for(var i=0;i<12;i++){E=E+(M-(E-e*Math.sin(E)))/(1-e*Math.cos(E))}
var xp=a*(Math.cos(E)-e),yp=a*Math.sqrt(1-e*e)*Math.sin(E);
var cw=cos(w),sw=sin(w),cO=cos(O),sO=sin(O),cI=cos(I);
return [(cw*cO-sw*sO*cI)*xp+(-sw*cO-cw*sO*cI)*yp,(cw*sO+sw*cO*cI)*xp+(-sw*sO+cw*cO*cI)*yp]}
var JUP=[5.20288700,-0.00011607,0.04838624,-0.00013253,1.30439695,-0.00183714,34.39644051,3034.74612775,14.72847983,0.21252668,100.47390909,0.20469106];
var EAR=[1.00000261,0.00000562,0.01671123,-0.00004392,-0.00001531,-0.01294668,100.46457166,35999.37306329,102.93768193,0.32327364,0,0];
function jupSid(ms){var t=T(ms);var j=helio(JUP,t),e=helio(EAR,t);
var lon=Math.atan2(j[1]-e[1],j[0]-e[0])/D2R;return norm(lon-AY0)}
function offsetAt(ms){var f=new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/London',hourCycle:'h23',year:'numeric',month:'numeric',day:'numeric',hour:'numeric',minute:'numeric',second:'numeric'}).formatToParts(new Date(ms));var o={};f.forEach(function(p){o[p.type]=+p.value});return Date.UTC(o.year,o.month-1,o.day,o.hour,o.minute,o.second)-Math.floor(ms/1000)*1000}
function londonToUTC(y,m,d,h,mi){var g=Date.UTC(y,m-1,d,h,mi);var o=offsetAt(g);var r=g-o;var o2=offsetAt(r);return g-o2}
function sunTimes(y,m,d,lat,lon){
var doy=Math.round((Date.UTC(y,m-1,d)-Date.UTC(y,0,0))/864e5);
var g=2*Math.PI/365*(doy-1+(6-12)/24);
var eq=229.18*(0.000075+0.001868*Math.cos(g)-0.032077*Math.sin(g)-0.014615*Math.cos(2*g)-0.040849*Math.sin(2*g));
var dec=0.006918-0.399912*Math.cos(g)+0.070257*Math.sin(g)-0.006758*Math.cos(2*g)+0.000907*Math.sin(2*g)-0.002697*Math.cos(3*g)+0.00148*Math.sin(3*g);
var c=(cos(90.833)/(cos(lat)*Math.cos(dec)))-Math.tan(lat*D2R)*Math.tan(dec);
c=Math.max(-1,Math.min(1,c));var ha=Math.acos(c)/D2R;
var base=Date.UTC(y,m-1,d);
return {rise:base+(720-4*(lon+ha)-eq)*60000,set:base+(720-4*(lon-ha)-eq)*60000}}
function nmNear(ms,dir){var e=norm(moonLon(ms)-sunLon(ms));var t=dir<0?ms-e/12.19*864e5:ms+(360-e)/12.19*864e5;
for(var i=0;i<6;i++){var d=moonLon(t)-sunLon(t);d=((d+540)%360)-180;t-=d/12.19*864e5}return t}
function endTime(ms,fn){var i0=fn(ms),b=ms;for(var k=1;k<=70;k++){b=ms+k*3600000;if(fn(b)!==i0)break}
if(fn(b)===i0)return null;var a=b-3600000;for(var i=0;i<22;i++){var mid=(a+b)/2;if(fn(mid)===i0)a=mid;else b=mid}return b}
var NUM=['','एक','द्वि','त्रि','चतुः','पञ्च','षट्','सप्त','अष्ट','नव','दश','एकादश','द्वादश','त्रयोदश','चतुर्दश','पञ्चदश','षोडश','सप्तदश','अष्टादश','एकोनविंशति','विंशति','एकविंशति','द्वाविंशति','त्रयोविंशति','चतुर्विंशति','पञ्चविंशति','षड्विंशति','सप्तविंशति','अष्टाविंशति','एकोनत्रिंशत्','त्रिंशत्','एकत्रिंशत्','द्वात्रिंशत्','त्रयस्त्रिंशत्','चतुस्त्रिंशत्','पञ्चत्रिंशत्','षट्त्रिंशत्','सप्तत्रिंशत्','अष्टत्रिंशत्','एकोनचत्वारिंशत्','चत्वारिंशत्','एकचत्वारिंशत्','द्विचत्वारिंशत्','त्रिचत्वारिंशत्','चतुश्चत्वारिंशत्','पञ्चचत्वारिंशत्','षट्चत्वारिंशत्','सप्तचत्वारिंशत्','अष्टचत्वारिंशत्','एकोनपञ्चाशत्','पञ्चाशत्','एकपञ्चाशत्','द्विपञ्चाशत्','त्रिपञ्चाशत्','चतुःपञ्चाशत्','पञ्चपञ्चाशत्','षट्पञ्चाशत्','सप्तपञ्चाशत्','अष्टपञ्चाशत्','एकोनषष्टि','षष्टि','एकषष्टि','द्विषष्टि','त्रिषष्टि','चतुःषष्टि','पञ्चषष्टि','षट्षष्टि','सप्तषष्टि','अष्टषष्टि','एकोनसप्तति','सप्तति','एकसप्तति','द्विसप्तति','त्रिसप्तति','चतुःसप्तति','पञ्चसप्तति','षट्सप्तति','सप्तसप्तति','अष्टसप्तति','एकोनाशीति','अशीति','एकाशीति','द्व्यशीति','त्र्यशीति','चतुरशीति','पञ्चाशीति','षडशीति','सप्ताशीति','अष्टाशीति','एकोननवति','नवति','एकनवति','द्विनवति','त्रिनवति','चतुर्नवति','पञ्चनवति','षण्णवति','सप्तनवति','अष्टनवति','नवनवति'];
function adh(w){if(/ि$/.test(w))return w.slice(0,-1)+'्यधिक';if(/त्$/.test(w))return w.slice(0,-2)+'दधिक';return w+'ाधिक'}
function sakaWords(Y){var h=Math.floor(Y/100),r=Y%100;return (r?NUM[r]+'-अधिक-':'')+NUM[h]+'-शततमे'}
function vikWords(Y){var r=Y-2000;return (r>0?adh(NUM[r]):'')+'द्विसहस्रतमे'}
var SAMV=['','प्रभव','विभव','शुक्ल','प्रमोद','प्रजापति','अङ्गिरा','श्रीमुख','भाव','युवा','धाता','ईश्वर','बहुधान्य','प्रमाथी','विक्रम','वृष','चित्रभानु','स्वभानु','तारण','पार्थिव','व्यय','सर्वजित्','सर्वधारी','विरोधी','विकृति','खर','नन्दन','विजय','जय','मन्मथ','दुर्मुख','हेमलम्बी','विलम्बी','विकारी','शार्वरी','प्लव','शुभकृत्','शोभन','क्रोधी','विश्वावसु','पराभव','प्लवङ्ग','कीलक','सौम्य','साधारण','विरोधकृत्','परिधावी','प्रमादी','आनन्द','राक्षस','नल','पिङ्गल','कालयुक्त','सिद्धार्थी','रौद्र','दुर्मति','दुन्दुभि','रुधिरोद्गारी','रक्ताक्षी','क्रोधन','क्षय'];
function samv(n){n=((n%60)+60)%60;if(n===0)n=60;return SAMV[n]}
var MASA=['चैत्र','वैशाख','ज्येष्ठ','आषाढ','श्रावण','भाद्रपद','आश्विन','कार्तिक','मार्गशीर्ष','पौष','माघ','फाल्गुन'];
var RASHI=['मेष','वृषभ','मिथुन','कर्क','सिंह','कन्या','तुला','वृश्चिक','धनु','मकर','कुम्भ','मीन'];
var NAKS=['अश्विनी','भरणी','कृत्तिका','रोहिणी','मृगशिरा','आर्द्रा','पुनर्वसु','पुष्य','आश्लेषा','मघा','पूर्वाफाल्गुनी','उत्तराफाल्गुनी','हस्त','चित्रा','स्वाती','विशाखा','अनुराधा','ज्येष्ठा','मूल','पूर्वाषाढा','उत्तराषाढा','श्रवण','धनिष्ठा','शतभिषा','पूर्वाभाद्रपदा','उत्तराभाद्रपदा','रेवती'];
var YOGA=['विष्कम्भ','प्रीति','आयुष्मान्','सौभाग्य','शोभन','अतिगण्ड','सुकर्मा','धृति','शूल','गण्ड','वृद्धि','ध्रुव','व्याघात','हर्षण','वज्र','सिद्धि','व्यतीपात','वरीयान्','परिघ','शिव','सिद्ध','साध्य','शुभ','शुक्ल','ब्रह्म','ऐन्द्र','वैधृति'];
var KAR=['बव','बालव','कौलव','तैतिल','गर','वणिज','विष्टि (भद्रा)'];
function karName(n){if(n===1)return 'किंस्तुघ्न';if(n>=58)return ['शकुनि','चतुष्पद','नाग'][n-58];return KAR[(n-2)%7]}
var TITHI=['प्रतिपदा','द्वितीया','तृतीया','चतुर्थी','पञ्चमी','षष्ठी','सप्तमी','अष्टमी','नवमी','दशमी','एकादशी','द्वादशी','त्रयोदशी','चतुर्दशी','पूर्णिमा','अमावस्या'];
var TLOC=['प्रतिपदायाम्','द्वितीयायाम्','तृतीयायाम्','चतुर्थ्याम्','पञ्चम्याम्','षष्ठ्याम्','सप्तम्याम्','अष्टम्याम्','नवम्याम्','दशम्याम्','एकादश्याम्','द्वादश्याम्','त्रयोदश्याम्','चतुर्दश्याम्','पूर्णिमायाम्','अमावास्यायाम्'];
var VAAR=['(आदित्य) सूर्य','इन्दु (सोम)','भौम','सौम्य','गुरु','भृगु','स्थिर'];
var VAARN=['रविवार','सोमवार','मंगलवार','बुधवार','गुरुवार','शुक्रवार','शनिवार'];
var RITU=['वसन्त','ग्रीष्म','वर्षा','शरद्','हेमन्त','शिशिर'];
function compute(ms,civil,lat,lon){
var ay=ayan(ms),sl=sunLon(ms),ml=moonLon(ms);
var sS=norm(sl-ay),mS=norm(ml-ay),jS=jupSid(ms);
var tfn=function(x){return Math.floor(norm(moonLon(x)-sunLon(x))/12)};
var nfn=function(x){return Math.floor(norm(moonLon(x)-ayan(x))/(360/27))};
var yfn=function(x){return Math.floor(norm(moonLon(x)+sunLon(x)-2*ayan(x))/(360/27))};
var ti=tfn(ms),paksha=ti<15?0:1,tn=ti%15;
var k1=2*ti+1;
var nm0=nmNear(ms,-1),nm1=nmNear(ms,1);
var s0=Math.floor(norm(sunLon(nm0)-ayan(nm0))/30),s1=Math.floor(norm(sunLon(nm1)-ayan(nm1))/30);
var mi=(s0+1)%12,adhik=(s0===s1);
var pmi=paksha===1?(mi+1)%12:mi;
var y=civil.y,cm=civil.m;
var saka=(cm<=4&&(mi===9||mi===10||mi===11))?y-79:y-78;
var vikG=(mi>=7)?saka+135:saka+134;
var sunsign=Math.floor(sS/30);
var wd=(new Date(Date.UTC(civil.y,civil.m-1,civil.d))).getUTCDay();
var st=sunTimes(civil.y,civil.m,civil.d,lat,lon);
if(ms<st.rise)wd=(wd+6)%7;
return {sS:sS,mS:mS,jS:jS,tithiIdx:ti,paksha:paksha,tn:tn,
 tithi:TITHI[ti===29?15:tn],tithiLoc:TLOC[ti===29?15:tn],naks:NAKS[nfn(ms)],yoga:YOGA[yfn(ms)],kar1:karName(k1),kar2:karName(k1+1),
 masa:MASA[mi],adhik:adhik,pmasa:MASA[pmi],saka:saka,vikG:vikG,vik:saka+135,
 sakaName:samv(saka+12),vikName:samv(vikG+9),
 ayana:(sS>=270||sS<90)?'उत्तरायणे':'दक्षिणायने',
 ritu:RITU[Math.floor(norm(sS+30)/60)],
 moonR:RASHI[Math.floor(mS/30)],sunR:RASHI[sunsign],jupR:RASHI[Math.floor(jS/30)],
 vaar:VAAR[wd],vaarN:VAARN[wd],rise:st.rise,set:st.set,
 tEnd:endTime(ms,tfn),nEnd:endTime(ms,nfn),yEnd:endTime(ms,yfn)};
}
window.PK={compute:compute,londonToUTC:londonToUTC,sakaWords:sakaWords,vikWords:vikWords,offsetAt:offsetAt,TITHI:TITHI};
})();

