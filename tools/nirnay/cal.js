// ---------- वार्षिक पर्व-पञ्चाङ्ग (सभी व्रत-पर्व, माह-वार) — स्थान के अनुसार, फ़ोन पर ही गणना ----------
// मास: अमान्त (अमावस्या से अमावस्या); मास-नाम = अमावस्या के समय सूर्य की (निरयण) राशि से; जिस चान्द्र मास में संक्रान्ति न हो वह अधिक मास।
// तिथि-निर्णय: हर पर्व का कर्मकाल (उदया / पूर्वाह्ण / मध्याह्न / अपराह्ण / प्रदोष / निशीथ / अरुणोदय / चन्द्रोदय) — जिस दिन वह काल तिथि से व्याप्त हो।
var MN=['चैत्र','वैशाख','ज्येष्ठ','आषाढ','श्रावण','भाद्रपद','आश्विन','कार्तिक','मार्गशीर्ष','पौष','माघ','फाल्गुन'];
var TN=['प्रतिपदा','द्वितीया','तृतीया','चतुर्थी','पञ्चमी','षष्ठी','सप्तमी','अष्टमी','नवमी','दशमी','एकादशी','द्वादशी','त्रयोदशी','चतुर्दशी','पूर्णिमा'];
var KN={uda:'सूर्योदय-व्यापिनी (उदया)',pur:'पूर्वाह्ण-व्यापिनी',mad:'मध्याह्न-व्यापिनी',apr:'अपराह्ण-व्यापिनी',prd:'प्रदोष-व्यापिनी',nis:'निशीथ-व्यापिनी',aru:'अरुणोदय-व्यापिनी',chd:'चन्द्रोदय-व्यापिनी'};
var RASHI=['मेष','वृष','मिथुन','कर्क','सिंह','कन्या','तुला','वृश्चिक','धनु','मकर','कुम्भ','मीन'];
var EKS=['कामदा','मोहिनी','निर्जला','देवशयनी (हरिशयनी)','पुत्रदा (पवित्रा)','परिवर्तिनी (पार्श्व)','पापांकुशा','प्रबोधिनी (देवउठनी)','मोक्षदा','पुत्रदा','जया','आमलकी'];
var EKKP=['पापमोचनी','वरूथिनी','अपरा','योगिनी','कामिका','अजा','इन्दिरा','रमा','उत्पन्ना','सफला','षटतिला','विजया']; // पूर्णिमान्त नाम; अमान्त कृष्ण m = पूर्णिमान्त m+1
// [नाम, मास(अमान्त 0=चैत्र), पक्ष(0 शुक्ल/1 कृष्ण), तिथि(1-15, अमावस्या=30), कर्मकाल, विकल्प{c:कार्ड, both, none, g:समूह}]
var FEST=[
 ['नवसंवत्सर · चैत्र नवरात्र आरम्भ · गुड़ी पड़वा',0,0,1,'uda',{g:'m'}],['गणगौर · सौभाग्य तृतीया',0,0,3,'uda',{}],['चैत्र दुर्गाष्टमी',0,0,8,'uda',{}],
 ['श्रीरामनवमी · स्वामिनारायण जयन्ती',0,0,9,'mad',{c:'ramnavami',both:'u',none:'u',g:'m'}],['महावीर जयन्ती',0,0,13,'uda',{}],['हनुमान जयन्ती (चैत्र पूर्णिमा)',0,0,15,'uda',{g:'m'}],
 ['अक्षय तृतीया · परशुराम जयन्ती',1,0,3,'pur',{g:'m'}],['आद्य शंकराचार्य जयन्ती',1,0,5,'uda',{}],['गंगा सप्तमी',1,0,7,'mad',{}],['सीता नवमी (जानकी जयन्ती)',1,0,9,'mad',{}],
 ['नृसिंह जयन्ती',1,0,14,'prd',{g:'m'}],['बुद्ध पूर्णिमा · कूर्म जयन्ती',1,0,15,'uda',{}],['शनि जयन्ती · वट सावित्री (अमावस्या)',1,1,30,'uda',{}],
 ['गंगा दशहरा',2,0,10,'uda',{g:'m'}],['वट पूर्णिमा · कबीर जयन्ती',2,0,15,'uda',{}],
 ['गुप्त नवरात्र आरम्भ (आषाढ)',3,0,1,'uda',{}],['जगन्नाथ रथयात्रा',3,0,2,'uda',{g:'m'}],['चातुर्मास आरम्भ (देवशयनी)',3,0,11,'uda',{}],['गुरु पूर्णिमा · व्यास पूजा',3,0,15,'uda',{g:'m'}],
 ['हरियाली तीज',4,0,3,'uda',{}],['नाग पंचमी',4,0,5,'uda',{g:'m'}],['रक्षाबन्धन · श्रावणी उपाकर्म',4,0,15,'apr',{c:'raksha',rk:1,g:'m'}],
 ['कजरी तीज',4,1,3,'uda',{}],['संकष्ट चतुर्थी व्रत-आरम्भ (श्रावण कृष्ण)',4,1,4,'chd',{c:'sankashti'}],['बोल चौथ (गुजरात)',4,1,4,'uda',{}],['शीतला सातम (गुजरात)',4,1,7,'uda',{}],
 ['श्रीकृष्ण जन्माष्टमी',4,1,8,'nis',{c:'janmashtami',both:'u',none:'u',g:'m'}],['नन्दोत्सव',4,1,9,'uda',{}],['पिठोरी · कुशग्रहणी अमावस्या',4,1,30,'uda',{}],
 ['हरतालिका तीज',5,0,3,'uda',{g:'m'}],['श्रीगणेश चतुर्थी',5,0,4,'mad',{c:'ganesh',both:'p',none:'p',gp:1,g:'m'}],['ऋषि पंचमी',5,0,5,'mad',{c:'rishipanchami',both:'p',none:'p'}],
 ['राधाष्टमी',5,0,8,'mad',{}],['वामन जयन्ती',5,0,12,'mad',{}],['अनन्त चतुर्दशी · गणेश विसर्जन',5,0,14,'uda',{g:'m'}],['पूर्णिमा श्राद्ध (पितृपक्ष आरम्भ)',5,0,15,'apr',{c:'mahalaya'}],
 ['मातृ नवमी श्राद्ध',5,1,9,'apr',{c:'mahalaya'}],['सर्वपितृ अमावस्या (महालय)',5,1,30,'apr',{c:'mahalaya',g:'m'}],
 ['शारदीय नवरात्र · घटस्थापना',6,0,1,'uda',{c:'navaratri',g:'m'}],['दुर्गाष्टमी (महाअष्टमी)',6,0,8,'uda',{g:'m'}],['महानवमी',6,0,9,'uda',{}],
 ['विजयादशमी · दशहरा',6,0,10,'apr',{c:'vijayadashami',g:'m'}],['शरद पूर्णिमा · कोजागरी · वाल्मीकि जयन्ती',6,0,15,'nis',{c:'kojagara',both:'u',none:'u',g:'m'}],
 ['करवा चौथ',6,1,4,'chd',{g:'m'}],['अहोई अष्टमी',6,1,8,'prd',{}],['गोवत्स द्वादशी · वाघ बारस',6,1,12,'prd',{}],['धनतेरस · धन्वन्तरि जयन्ती',6,1,13,'prd',{g:'m'}],
 ['नरक चतुर्दशी · रूप चौदस (अभ्यङ्ग-स्नान)',6,1,14,'aru',{c:'narak'}],['काली चौदस (गुजरात)',6,1,14,'nis',{}],['दीपावली · लक्ष्मी पूजन',6,1,30,'prd',{c:'deepavali',both:'u',g:'m'}],
 ['गोवर्धन पूजा · अन्नकूट · बलि प्रतिपदा · नूतन वर्ष (गुजरात)',7,0,1,'uda',{c:'balipratipada',g:'m'}],['भाई दूज · यम द्वितीया',7,0,2,'apr',{g:'m'}],['लाभ पंचमी · ज्ञान पंचमी',7,0,5,'uda',{}],
 ['छठ पूजा (सायं अर्घ्य)',7,0,6,'uda',{}],['गोपाष्टमी',7,0,8,'uda',{}],['अक्षय (आँवला) नवमी',7,0,9,'uda',{}],['तुलसी विवाह',7,0,12,'uda',{g:'m'}],
 ['वैकुण्ठ चतुर्दशी',7,0,14,'nis',{}],['कार्तिक पूर्णिमा · देव दीपावली · गुरु नानक जयन्ती',7,0,15,'uda',{g:'m'}],['कालभैरव अष्टमी',7,1,8,'mad',{}],
 ['विवाह पंचमी',8,0,5,'uda',{}],['गीता जयन्ती',8,0,11,'uda',{g:'m'}],['दत्तात्रेय जयन्ती',8,0,15,'prd',{g:'m'}],
 ['सकट चौथ (तिलकुटा चौथ)',9,1,4,'chd',{}],['मौनी अमावस्या',9,1,30,'uda',{g:'m'}],['शाकम्भरी जयन्ती (पौष पूर्णिमा)',9,0,15,'uda',{}],
 ['गुप्त नवरात्र आरम्भ (माघ)',10,0,1,'uda',{}],['गणेश जयन्ती (तिल चतुर्थी)',10,0,4,'mad',{}],['वसन्त पंचमी · सरस्वती पूजा',10,0,5,'pur',{g:'m'}],
 ['रथ सप्तमी · नर्मदा जयन्ती',10,0,7,'aru',{}],['भीष्माष्टमी',10,0,8,'mad',{}],['माघ पूर्णिमा',10,0,15,'uda',{}],['महाशिवरात्रि',10,1,14,'nis',{c:'shivaratri',none:'u',g:'m'}],
 ['होलाष्टक आरम्भ',11,0,8,'uda',{}],['होलिका दहन',11,0,15,'prd',{c:'holika',hk:1,g:'m'}],['धुलेंडी · होली (रंगोत्सव)',11,1,1,'uda',{g:'m',after:'होलिका दहन'}],
 ['रंग पंचमी',11,1,5,'uda',{}],['शीतला सप्तमी',11,1,7,'uda',{}],['शीतला अष्टमी (बसोड़ा)',11,1,8,'uda',{}]];
var GRP={m:'मुख्य पर्व',f:'अन्य पर्व-जयन्ती',e:'एकादशी',p:'पूर्णिमा · अमावस्या',r:'प्रदोष',c:'चतुर्थी',s:'शिवरात्रि',k:'संक्रान्ति',a:'अधिक मास'};
// चन्द्रोदय (चन्द्र-शर Meeus के मुख्य पदों से)
function moonRiseAlt(ms,L){var t=(ms/864e5+2440587.5-2451545)/36525,R=Math.PI/180,lam=X.moonLon(ms)*R,D=(297.8501921+445267.1114034*t)*R,Mp=(134.9633964+477198.8675055*t)*R,F=(93.2720950+483202.0175233*t)*R;
 var b=(5.128122*Math.sin(F)+0.280602*Math.sin(Mp+F)+0.277693*Math.sin(Mp-F)+0.173237*Math.sin(2*D-F)+0.055413*Math.sin(2*D-Mp+F)+0.046271*Math.sin(2*D-Mp-F))*R,e=(23.4393-0.013*t)*R;
 var sd=Math.sin(b)*Math.cos(e)+Math.cos(b)*Math.sin(e)*Math.sin(lam),dec=Math.asin(sd),ra=Math.atan2(Math.sin(lam)*Math.cos(e)-Math.tan(b)*Math.sin(e),Math.cos(lam));
 var jd=ms/864e5+2440587.5,gm=(280.46061837+360.98564736629*(jd-2451545))*R,H=gm+L.lon*R-ra,ph=L.lat*R;
 return Math.asin(Math.sin(ph)*sd+Math.cos(ph)*Math.cos(dec)*Math.cos(H))/R-0.125}
function moonRise(D,L){var a=D.S-4*36e5,z=D.S+16*36e5,st=6e5,p=moonRiseAlt(a,L);for(var t=a+st;t<=z;t+=st){var q=moonRiseAlt(t,L);if(p<0&&q>=0){var lo=t-st,hi=t;for(var i=0;i<18;i++){var m=(lo+hi)/2;if(moonRiseAlt(m,L)<0)lo=m;else hi=m}return hi}p=q}return null}
var CALC={};
function yearCal(L,y){var key=S.loc+y;if(CALC[key])return CALC[key];
 var D=daysOf(L,y),a=D[0].R-20*864e5,z=D[D.length-1].R2+20*864e5,T=[],cur=tix(a),st=a;
 for(var t=a+4*36e5;t<=z;t+=4*36e5){var v=tix(t);if(v!==cur){var b0=bound(t-4*36e5,t,function(q){return tix(q)===cur});T.push({i:cur,s:st,e:b0});st=b0;cur=v}}
 // अमान्त मास
 var nm=T.filter(function(x){return x.i===29}).map(function(x){return x.e}),M=[];
 function rs(ms){return Math.floor(N(X.sunLon(ms)-X.ayan(ms))/30)}
 for(var k=0;k<nm.length-1;k++){var r1=rs(nm[k]),r2=rs(nm[k+1]);M.push({s:nm[k],e:nm[k+1],m:(r1+1)%12,adh:r1===r2})}
 T.forEach(function(x){var mid=(x.s+x.e)/2;for(var k=0;k<M.length;k++)if(mid>=M[k].s&&mid<M[k].e){x.m=M[k].m;x.adh=M[k].adh;break}});
 var cand=function(x){return D.filter(function(d){return d.R<x.e&&d.R2>x.s})};
 function ov(w,x){var a=Math.max(w[0],x.s),b=Math.min(w[1],x.e);return b>a?(b-a)/(w[1]-w[0]):0}
 function pick(x,k,o){var C=cand(x);if(!C.length)return null;var ud=C.filter(function(d){return d.R>=x.s&&d.R<x.e});
  if(k==='uda'){if(ud.length)return {d:ud[0],f:ud.length>1?'vr':'',C:C};return {d:C[0],f:'ks',C:C}}
  var sc=C.map(function(d){var w;if(k==='chd'){var mr=moonRise(d,L);d.mr=mr;w=mr?[mr,mr+6e4]:[0,1];return {d:d,o:mr&&mr>=x.s&&mr<x.e?1:0,w:w}}
   if(k==='pur'){w=[d.R,d.R+(d.S-d.R)/3]}else w=kala(d,k);return {d:d,o:ov(w,x),w:w}}),H=sc.filter(function(q){return q.o>0});
  if(H.length===1)return {d:H[0].d,f:'',C:C,sc:sc};
  if(H.length>1){var f=H[0],l=H[H.length-1];if(o.gp)return {d:(f.o<0.999&&l.o>=0.999?l:f).d,f:'',C:C,sc:sc};
   if(o.both)return {d:(o.both==='u'?l:f).d,f:'',C:C,sc:sc};
   if(Math.abs(f.o-l.o)<0.05)return {d:f.d,f:'bo',C:C,sc:sc};return {d:(f.o>l.o?f:l).d,f:'bx',C:C,sc:sc}}
  var dd=o.none==='p'?C[0]:(ud[ud.length-1]||C[0]);return {d:dd,f:o.none?'':'nn',C:C,sc:sc}}
 var E=[];function add(nm0,g,x,k,o,extra){var p=pick(x,k,o||{});if(!p)return;
  if(o&&o.rk){var u=C0(x).filter(function(d){return d.R>=x.s&&d.R<x.e})[0];p={d:(u&&(x.e-u.R)>(u.S-u.R)/5)?u:C0(x)[0],f:'',C:C0(x)}}
  if(o&&o.hk){var P=C0(x).filter(function(d){return d.S>x.s&&d.S<x.e});if(P.length)p={d:P[P.length>1?1:0],f:'',C:C0(x)}}
  if(p.d.c.y!==y)return;E.push({n:nm0,g:g,x:x,k:k,o:o||{},p:p,ex:extra||''})}
 function C0(x){return cand(x)}
 FEST.forEach(function(F){var tg=F[3]===30?29:(F[2]?14+F[3]:F[3]-1);T.forEach(function(x){if(x.i===tg&&x.m===F[1]&&!x.adh)add(F[0],F[5].g||'f',x,F[4],F[5])})});
 T.forEach(function(x){var m=x.m,ad=x.adh?' (अधिक '+MN[m]+')':'';if(m==null)return;
  if(x.i===10)add((x.adh?'पद्मिनी':EKS[m])+' एकादशी'+ad,'e',x,'uda',{ek:1});
  if(x.i===25)add((x.adh?'परमा':EKKP[(m+1)%12])+' एकादशी'+ad,'e',x,'uda',{ek:1});
  if(x.i===14)add(MN[m]+' पूर्णिमा'+ad,'p',x,'uda',{});
  if(x.i===29)add(MN[m]+' अमावस्या'+ad,'p',x,'uda',{am:1});
  if(x.i===12||x.i===27)add('प्रदोष व्रत ('+MN[m]+' '+(x.i===12?'शुक्ल':'कृष्ण')+')'+ad,'r',x,'prd',{pr:1});
  if(x.i===18&&!(m===6||m===9||(m===4&&!x.adh)))add('संकष्टी चतुर्थी ('+MN[m]+' कृष्ण)'+ad,'c',x,'chd',{sk:1});
  if(x.i===3&&!(m===5&&!x.adh)&&!(m===10&&!x.adh))add('विनायकी चतुर्थी ('+MN[m]+' शुक्ल)'+ad,'c',x,'mad',{});
  if(x.i===28&&!(m===10&&!x.adh))add('मासिक शिवरात्रि ('+MN[m]+')'+ad,'s',x,'nis',{});});
 // अधिक मास
 M.forEach(function(m){if(m.adh){var d=D.filter(function(q){return q.R2>m.s})[0];if(d&&d.c.y===y)E.push({n:'अधिक (पुरुषोत्तम) '+MN[m.m]+' मास आरम्भ — समाप्ति '+fdt(m.e,L.tz),g:'a',x:{s:m.s,e:m.e,i:-1},k:'uda',o:{},p:{d:d,f:''},ex:''})}});
 // संक्रान्ति — रात्रि में हो तो: अर्धरात्रि से पहले → उसी दिन (उत्तरार्ध), बाद → अगले दिन; मकर — सदा अगले दिन, कर्क — सदा उसी दिन
 for(var k2=0;k2<D.length-1;k2++){var d=D[k2],r1=Math.floor(N(X.sunLon(d.R)-X.ayan(d.R))/30),r2=Math.floor(N(X.sunLon(d.R2)-X.ayan(d.R2))/30);if(r1===r2)continue;
  var ti=bound(d.R,d.R2,function(q){return Math.floor(N(X.sunLon(q)-X.ayan(q))/30)}),pd=d;
  if(ti>d.S){var mid=d.S+(d.R2-d.S)/2;if(r2===9||(r2!==3&&ti>mid))pd=D[k2+1]}
  if(pd.c.y===y)E.push({n:RASHI[r2]+' संक्रान्ति'+({0:' · सौर नववर्ष · वैशाखी',3:' · दक्षिणायन आरम्भ',8:' · खरमास आरम्भ',9:' · उत्तरायण · पोंगल · (पूर्व दिन लोहड़ी)',11:' · खरमास (मीन)'}[r2]||''),g:r2===9||r2===0?'m':'k',x:{s:ti,e:ti,i:-2},k:'uda',o:{sn:1},p:{d:pd,f:''},ex:'संक्रमण '+fdtm(ti,L.tz)});}
 E.forEach(function(e){if(e.o.after){var h=E.filter(function(q){return q.n===e.o.after})[0];if(h){var i=D.indexOf(h.p.d);if(i>=0&&D[i+1])e.p={d:D[i+1],f:'',C:e.p.C,sc:e.p.sc};e.ex='होलिका-दहन के अगले दिन'}}});
 E.sort(function(a,b){return a.p.d.R-b.p.d.R||(a.g==='m'?-1:1)});
 E.forEach(function(e,i){e.id=i});CALC[key]={E:E,D:D};return CALC[key]}
function wk(ms,tz){return new Intl.DateTimeFormat('en-GB',{timeZone:tz,weekday:'short'}).format(new Date(ms))}
var GMN=LANG==='en'?['January','February','March','April','May','June','July','August','September','October','November','December']:LANG==='gu'?['જાન્યુઆરી','ફેબ્રુઆરી','માર્ચ','એપ્રિલ','મે','જૂન','જુલાઈ','ઑગસ્ટ','સપ્ટેમ્બર','ઑક્ટોબર','નવેમ્બર','ડિસેમ્બર']:['जनवरी','फ़रवरी','मार्च','अप्रैल','मई','जून','जुलाई','अगस्त','सितम्बर','अक्टूबर','नवम्बर','दिसम्बर'];
function tag(e,tz){var w=wk(e.p.d.R,tz),t=[];if(e.o.am&&w==='Mon')t.push('सोमवती');if(e.o.am&&w==='Sat')t.push('शनैश्चरी');if(e.o.pr)t.push({Mon:'सोम प्रदोष',Tue:'भौम प्रदोष',Sat:'शनि प्रदोष'}[w]||'');if(e.o.sk&&w==='Tue')t.push('अंगारकी');return t.filter(Boolean).join(' · ')}
function tinfo(e){if(e.x.i<0)return e.ex;var i=e.x.i;return MN[e.x.m]+(e.x.adh?' (अधिक)':'')+' '+(i<15?'शुक्ल':'कृष्ण')+' '+(i===29?'अमावस्या':TN[i%15])+' · '+KN[e.k]}
var CF='all';
function calYear(box){var L=LOCS[S.loc],y=S.year,tz=L.tz;box.innerHTML='<p class="nnote">गणना हो रही है…</p>';
 setTimeout(function(){var C=yearCal(L,y),E=C.E.filter(function(e){return CF==='all'||e.g===CF||(CF==='f'&&e.g==='m')}),nowM=new Date().getMonth(),by={};
  E.forEach(function(e){var m=e.p.d.c.m-1;(by[m]=by[m]||[]).push(e)});
  var h='<div class="fl">'+[['all','सभी']].concat(Object.keys(GRP).map(function(k){return [k,GRP[k]]})).map(function(g){return '<button type="button" data-cf="'+g[0]+'"'+(CF===g[0]?' class="on"':'')+'>'+g[1]+'</button>'}).join('')+'</div>';
  h+='<p class="nnote">'+dn(y)+' · '+L.n+' — '+dn(E.length)+' प्रविष्टियाँ। किसी पर दबाएँ — तिथि का आरम्भ-अन्त, कर्मकाल और निर्णय।</p>';
  for(var m=0;m<12;m++){if(!by[m])continue;h+='<details class="mo"'+((y===new Date().getFullYear()?m===nowM:m===0)?' open':'')+'><summary>'+GMN[m]+' '+dn(y)+' <small>'+dn(by[m].length)+'</small></summary><div class="list">'+by[m].map(function(e){var tg=tag(e,tz),fl={vr:'⁺',ks:'',bo:'⚖️',bx:'',nn:''}[e.p.f]||'';
   return '<button type="button" class="cr'+(e.g==='m'?' mj':'')+'" data-ev="'+e.id+'"><span class="dt"><b>'+dn(e.p.d.c.d)+'</b><small>'+fdt(e.p.d.R,tz).split(',')[0]+'</small></span><span><b>'+esc(FN(e.n))+(fl?' '+fl:'')+'</b><small>'+esc(tinfo(e))+(tg?' · <em>'+tg+'</em>':'')+'</small></span></button>'}).join('')+'</div></details>'}
  box.innerHTML=h;
  box.querySelector('.fl').onclick=function(ev){var b=ev.target.closest('[data-cf]');if(b){CF=b.dataset.cf;calYear(box)}}},30)}
function evSheet(id){var L=LOCS[S.loc],tz=L.tz,C=yearCal(L,S.year),e=C.E[id];if(!e)return;var x=e.x,h='<div class="cd"><p class="tg">'+dn(S.year)+' · '+L.n+'</p><h2>'+esc(FN(e.n))+'</h2>';
 var rc=evRec(e,tz);h+='<div class="hfin"><small>✅ '+T('अंतिम निर्णय')+' · '+L.n+'</small><b>'+fdtY(e.p.d.R,tz)+'</b>'+(rc?'<p class="ht" style="font-size:24px">'+rc+'</p><p>'+T('अनुशंसित समय')+'</p>':'')+(x.i>=0&&LANG==='hi'?'<p>'+esc(tinfo(e))+'</p>':'')+'<p class="hc">🙏 '+T('अधिक परामर्श के लिए पंडित जी से संपर्क करें।')+'</p></div>'+PB('e:'+id)+'<div class="yr"><dl>';
 if(x.i>=0){h+='<dt>तिथि आरम्भ</dt><dd>'+fdtm(x.s,tz)+'</dd><dt>तिथि समाप्ति</dt><dd>'+fdtm(x.e,tz)+'</dd>';
  (e.p.sc||[]).forEach(function(q){h+='<dt>'+fdt(q.d.R,tz)+'</dt><dd>'+(e.k==='chd'?'चन्द्रोदय '+(q.d.mr?fmt(q.d.mr,tz):'—'):({pur:'पूर्वाह्ण',mad:'मध्याह्न',apr:'अपराह्ण',prd:'प्रदोष',nis:'निशीथ',aru:'अरुणोदय'}[e.k])+' '+fmt(q.w[0],tz)+'–'+fmt(q.w[1],tz))+' · '+(q.o>0?'<span class="ok">तिथि व्याप्त'+(e.k==='chd'?'':' ('+dn(Math.round(q.o*100))+'%)')+'</span>':'<span class="no">व्याप्त नहीं</span>')+'</dd>'});
  if(e.k==='uda')(e.p.C||[]).forEach(function(d){h+='<dt>'+fdt(d.R,tz)+'</dt><dd>सूर्योदय '+fmt(d.R,tz)+' · '+(d.R>=x.s&&d.R<x.e?'<span class="ok">तिथि है</span>':'<span class="no">तिथि नहीं</span>')+'</dd>'})}
 else h+='<dt>समय</dt><dd>'+esc(e.ex||'')+'</dd>';
 h+='</dl>';
 var fl={vr:'तिथि-वृद्धि: दोनों सूर्योदयों पर तिथि — पहला दिन लिया गया (स्थानीय परम्परा देखें)।',ks:'तिथि-क्षय: किसी सूर्योदय पर तिथि नहीं — जिस दिन तिथि आती है वह दिन।',bo:'⚖️ दोनों दिन कर्मकाल में समान व्याप्ति — शास्त्र में इस पर्व का विशेष वचन देखें; यहाँ पहला दिन दिखाया।',bx:'दोनों दिन आंशिक व्याप्ति — अधिक व्याप्ति वाला दिन लिया गया।',nn:'किसी दिन कर्मकाल में तिथि नहीं — उदया तिथि वाला दिन लिया गया।'}[e.p.f];
 if(fl)h+='<p class="vd">'+fl+'</p>';
 if(e.o.ek){var d=e.p.d,av=tix(d.R-96*6e4)!==x.i;h+='<p class="vd">स्मार्त: '+fdt(d.R,tz)+(av?' · <b>वैष्णव: अरुणोदय में दशमी-वेध — अगले दिन</b>':' · वैष्णव भी यही दिन (अरुणोदय शुद्ध)')+'। पारणा: अगले दिन द्वादशी में, हरिवासर (द्वादशी का पहला चौथाई) के बाद।</p>'}
 if(e.o.sn)h+='<p class="vd">पुण्यकाल-नियम: संक्रमण दिन में हो तो उसी दिन; रात्रि में — अर्धरात्रि से पहले तो उसी दिन (उत्तरार्ध), बाद में तो अगले दिन (पूर्वार्ध)। मकर संक्रान्ति रात्रि में हो तो सदा अगले दिन, कर्क संक्रान्ति सदा पहले दिन।</p>';
 h+='</div>';
 var cc=e.o.c?CARDS.filter(function(c){return c.id===e.o.c})[0]:(e.o.ek?CARDS.filter(function(c){return c.id==='ekadashi'})[0]:null);
 if(cc)h+='<h3 class="nsh3">शास्त्र-नियम व प्रमाण</h3><div class="list">'+cardRow(cc)+'</div>';
 var c=e.p.d.c,ds=c.y+'-'+String(c.m).padStart(2,'0')+'-'+String(c.d).padStart(2,'0');
 h+='<a class="scan" href="../din-muhurat/?d='+ds+'">🕰️ उस दिन के चौघड़िया · राहुकाल · मुहूर्त ›</a>';
 h+='<p class="nnote">गणना फ़ोन पर ही — '+L.n+' के सूर्योदय/सूर्यास्त से। कर्मकाल: '+KN[e.k]+'।'+(e.k==='chd'?' चन्द्रोदय खगोलीय सूत्र से (±५ मिनट)।':'')+'</p></div>';
 sheet(h)}
document.addEventListener('click',function(ev){var b=ev.target.closest('[data-ev]');if(b)evSheet(+b.dataset.ev)});
function festSearch(q){var L=LOCS[S.loc],C;try{C=yearCal(L,S.year)}catch(e){return ''}var STOP=' किस मास में करें करे कब क्या दिन समय नियम तिथि कैसे लिए विधि है और का की के को से व्रत पूजा पूजन होती होता चाहिए करना संस्कार कौन सा सी वाले वाली इस वर्ष साल '.split(' ').map(nz),w=nz(expand(q)).split(' ').filter(function(x){return x.length>2&&STOP.indexOf(x)<0}),tz=L.tz;
 var M=C.E.filter(function(e){var n=nz(e.n).split(' ');return w.some(function(x){return n.some(function(t){return t.indexOf(x)===0})})}).slice(0,6);if(!M.length)return '';
 return '<h3 class="nsh3">📅 '+dn(S.year)+' में ('+L.n+')</h3><div class="list">'+M.map(function(e){return '<button type="button" class="cr" data-ev="'+e.id+'"><span class="dt"><b>'+dn(e.p.d.c.d)+'</b><small>'+GMN[e.p.d.c.m-1].slice(0,4)+'</small></span><span><b>'+esc(FN(e.n))+'</b><small>'+fdt(e.p.d.R,tz)+' · '+esc(tinfo(e))+'</small></span></button>'}).join('')+'</div>'}

function evRec(e,tz){var d=e.p.d;if(e.x.i<0)return '';if(e.k==='chd')return d.mr?(LANG==='en'?'Moonrise ':LANG==='gu'?'ચંદ્રોદય ':'चन्द्रोदय ')+fmt(d.mr,tz):'';
 var q=(e.p.sc||[]).filter(function(q){return q.d===d})[0];if(q&&q.w&&q.o>0){var a=Math.max(q.w[0],e.x.s),z=Math.min(q.w[1],e.x.e);if(e.k==='nis'){a=q.w[0];z=q.w[1]}if(z>a)return fmt(a,tz)+' – '+fmt(z,tz)}
 if(e.k==='uda'||!e.k){var a2=Math.max(d.R,e.x.s);return fmt(a2,tz)+' – '+fmt(Math.min(e.x.e,d.S),tz)}return ''}
function pdfEv(id,msg){var L=LOCS[S.loc],tz=L.tz,e=yearCal(L,S.year).E[id];if(!e)return;var rc=evRec(e,tz),B=[],row=function(k,v){return '<tr><td><b>'+T(k)+'</b></td><td>'+v+'</td></tr>'};
 B.push('<div class="pi" style="--lc:#177245"><b>'+esc(FN(e.n))+'</b><p style="font-size:18px;font-weight:700">'+fdtY(e.p.d.R,tz)+'</p>'+(rc?'<p style="font-size:17px">'+T('अनुशंसित समय')+': <b>'+rc+'</b></p>':'')+'</div>');
 var t=[row('दिनांक',fdtY(e.p.d.R,tz)),row('अनुशंसित समय',rc||'—'),row('स्थान',esc(L.n))];if(e.x.i>=0){t.push(row('तिथि',fdtm(e.x.s,tz)+' – '+fdtm(e.x.e,tz)))}
 B.push('<table class="tb">'+t.join('')+'</table>');
 if(LANG==='hi'){var sc=$('nsh').querySelector('.cd');if(sc)sc.querySelectorAll('.yr .vd').forEach(function(v){B.push('<p class="best">'+v.innerHTML+'</p>')})}
 var cc=e.o.c?CARDS.filter(function(c){return c.id===e.o.c})[0]:(e.o.ek?CARDS.filter(function(c){return c.id==='ekadashi'})[0]:null);
 if(cc){B.push('<h2>'+T('सरल उत्तर')+'</h2><p style="font-weight:600">'+esc(CS(cc))+'</p>');B.push('<h2>'+T('शास्त्र-प्रमाण')+'</h2>'+cc.p.slice(0,3).map(function(p){return '<div class="mantra" style="text-align:left">'+esc(p[0])+'</div><p class="note" style="margin:-4px 0 10px">— '+esc(p[3])+'<br>'+TR(where(p))+'</p>'}).join(''))}
 B.push(consultP());
 NPDF.make({title:FN(e.n),sub:(LANG==='en'?'Festival decision':LANG==='gu'?'પર્વ-નિર્ણય':'पर्व-निर्णय')+' · '+L.n+' · '+dn(S.year),blocks:B,filename:fname(FN(e.n)),msg:msg}).catch(function(){})}
function pdfEvOld(id,msg){var L=LOCS[S.loc],tz=L.tz,e=yearCal(L,S.year).E[id];if(!e)return;var sc=$('nsh').querySelector('.cd'),B=[];
 B.push('<div class="pi" style="--lc:#177245"><b>निर्णय</b><p style="font-size:17px;font-weight:700">'+fdt(e.p.d.R,tz)+' '+dn(S.year)+(e.x.i>=0?' — '+esc(tinfo(e)):'')+'</p></div>');
 var rows=[];sc.querySelectorAll('.yr dl dt').forEach(function(dt){rows.push('<tr><td><b>'+dt.textContent+'</b></td><td>'+dt.nextElementSibling.innerHTML+'</td></tr>')});
 B.push('<h2>तिथि व कर्मकाल — '+L.n+'</h2><table class="tb">'+rows.join('')+'</table>');
 sc.querySelectorAll('.yr .vd').forEach(function(v){B.push('<p class="best">'+v.innerHTML+'</p>')});
 var cc=e.o.c?CARDS.filter(function(c){return c.id===e.o.c})[0]:(e.o.ek?CARDS.filter(function(c){return c.id==='ekadashi'})[0]:null);
 if(cc){B.push('<h2>शास्त्रीय निष्कर्ष</h2><p style="font-weight:600">'+esc(cc.n)+'</p>');B.push('<h2>शास्त्र-प्रमाण</h2>'+cc.p.map(function(p){var pn=pageNo(p[1],p[2]);return '<div class="mantra" style="text-align:left">'+esc(p[0])+'</div><p class="note" style="margin:-4px 0 10px">— '+esc(p[3])+'<br>'+where(p)+'</p>'}).join(''))}
 B.push('<p class="note">कर्मकाल-नियम: '+KN[e.k]+' तिथि ग्राह्य (धर्मसिन्धु / निर्णयसिन्धु के सामान्य तिथि-निर्णय के अनुसार)। गणना '+L.n+' के सूर्योदय-सूर्यास्त से।</p>');
 NPDF.make({title:e.n,sub:'पर्व-निर्णय · '+L.n+' · '+dn(S.year),blocks:B,filename:fname(e.n),msg:msg}).catch(function(){})}
