(function(){
var X=window.PKX,P=window.PK,$=function(i){return document.getElementById(i)};
var REG={uk:{tz:'Europe/London',n:'UK',c:[['लंदन',51.5072,-0.1276],['लेस्टर',52.6369,-1.1398],['बर्मिंघम',52.4862,-1.8904],['मैनचेस्टर',53.4808,-2.2426],['लीड्स',53.8008,-1.5491],['एडिनबरा',55.9533,-3.1883],['ग्लासगो',55.8642,-4.2518],['कार्डिफ़',51.4816,-3.1791]]},
 in:{tz:'Asia/Kolkata',n:'भारत',c:[['उज्जैन',23.1765,75.7885],['अहमदाबाद',23.0225,72.5714],['राजकोट',22.3039,70.8022],['वडोदरा',22.3072,73.1812],['सूरत',21.1702,72.8311],['जामनगर',22.4707,70.0577],['मुंबई',19.076,72.8777],['दिल्ली',28.6139,77.209]]}};
var K='dinMuh',S={r:'uk',c:0};try{var o=JSON.parse(localStorage.getItem(K)||'{}');if(REG[o.r]){S.r=o.r;S.c=Math.min(+o.c||0,REG[o.r].c.length-1)}}catch(e){}
function save(){try{localStorage.setItem(K,JSON.stringify(S))}catch(e){}}
function parts(ms,tz){var o={};new Intl.DateTimeFormat('en-GB',{timeZone:tz,hourCycle:'h23',year:'numeric',month:'numeric',day:'numeric',hour:'numeric',minute:'numeric'}).formatToParts(new Date(ms)).forEach(function(p){o[p.type]=+p.value});return o}
var TZ,DAY0;
function tm(ms){var o=parts(ms,TZ),h=o.hour,mi=o.minute,ap=h<4?'रात':h<12?'सुबह':h<16?'दोपहर':h<20?'शाम':'रात';var h12=h%12||12;
 var dd=Math.round((Date.UTC(o.year,o.month-1,o.day)-DAY0)/864e5);return '<span class="t">'+ap+' '+h12+':'+(mi<10?'0':'')+mi+(dd>0?'<sup>+1</sup>':'')+'</span>'}
function rng(a,b){return tm(a)+' – '+tm(b)}
function dur(a,b){var m=Math.round((b-a)/60000);return (m>=60?Math.floor(m/60)+' घं ':'')+(m%60?m%60+' मि':'')}
function norm(x){x%=360;return x<0?x+360:x}
function scan(a,b,fn){var out=[],step=600000,t=a,cur=fn(a),st=cur?a:null;
 for(t=a+step;t<=b+step;t+=step){var tt=Math.min(t,b),v=fn(tt);if(v!==cur){var lo=tt-step,hi=tt;for(var i=0;i<18;i++){var m=(lo+hi)/2;if(fn(m)===cur)lo=m;else hi=m}
  if(cur)out.push([st,hi]);else st=hi;cur=v}if(tt>=b)break}
 if(cur)out.push([st,b]);return out}
var CH=['उद्वेग','चर','लाभ','अमृत','काल','शुभ','रोग'],CHQ=[0,1,2,2,0,2,0],DS=[0,3,6,2,5,1,4];
var CHW={'अमृत':'पूजा, जप, गृह-कार्य, सभी शुभ कार्य','शुभ':'विवाह-मांगलिक, शिक्षा, धार्मिक कार्य','लाभ':'व्यापार, खरीदारी, नया काम, नौकरी','चर':'यात्रा, वाहन, घूमना-फिरना'};
var RAHU=[8,2,7,5,6,4,3],YAMA=[5,4,3,2,1,7,6],GULI=[7,6,5,4,3,2,1],DURM={0:[14],1:[9,12],2:[4],3:[8],4:[6,12],5:[4,9],6:[1,2]};
var NG=[['क्षिप्र (लघु)','व्यापार, दवाई आरम्भ, शिक्षा, आभूषण, यात्रा',2],['उग्र (क्रूर)','शुभ-मांगलिक कार्य टालें; साहसिक/कठोर कार्य ही करें',0],['मिश्र','दैनिक कार्य, अग्निहोत्र; बड़े शुभ कार्य टालें',1],['स्थिर (ध्रुव)','गृह प्रवेश, नींव, बीज बोना, स्थायी कार्य, अभिषेक',2],
 ['मृदु (मैत्र)','वस्त्र-आभूषण, संगीत-कला, मित्रता, मांगलिक कार्य',2],['तीक्ष्ण (दारुण)','शुभ-मांगलिक कार्य टालें; शान्ति-अनुष्ठान ठीक',0],['चर (चल)','यात्रा, वाहन खरीदना, बगीचा, परिवर्तन के कार्य',2]];
var NGI=[0,1,2,3,4,5,6,0,5,1,1,3,0,4,6,2,4,5,5,1,3,6,6,6,1,3,4];
var VW=['रविवार — सरकारी कार्य, औषधि, पिता/गुरु सम्बन्धी कार्य ठीक','सोमवार — शुभ वार; सभी मांगलिक कार्यों हेतु अच्छा','मंगलवार — क्रूर वार; भूमि, साहस, शल्य कार्य ठीक; मांगलिक कार्य टालें','बुधवार — शुभ वार; व्यापार, शिक्षा, लेखन हेतु अच्छा','गुरुवार — अति शुभ; विवाह, विद्या, धार्मिक कार्य','शुक्रवार — शुभ वार; विवाह, वस्त्र-आभूषण, कला','शनिवार — क्रूर वार; स्थायी कार्य, लोहा/मशीन; मांगलिक कार्य टालें'];
var VN=['रविवार','सोमवार','मंगलवार','बुधवार','गुरुवार','शुक्रवार','शनिवार'];
function tname(i){return (i===29?'अमावस्या':P.TITHI[i%15])+' ('+(i<15?'शुक्ल':'कृष्ण')+')'}
function sub(segs,bad){bad.forEach(function(b){var o=[];segs.forEach(function(s){if(b[1]<=s[0]||b[0]>=s[1]){o.push(s);return}if(b[0]>s[0])o.push([s[0],b[0],s[2]]);if(b[1]<s[1])o.push([b[1],s[1],s[2]])});segs=o});return segs}
function ymd(d){return d.getUTCFullYear()+'-'+('0'+(d.getUTCMonth()+1)).slice(-2)+'-'+('0'+d.getUTCDate()).slice(-2)}
function run(){
 var R=REG[S.r],C=R.c[S.c],lat=C[1],lon=C[2];TZ=R.tz;
 var v=$('dmD').value.split('-'),y=+v[0],m=+v[1],d=+v[2];if(!y)return;
 DAY0=Date.UTC(y,m-1,d);var nx=new Date(DAY0+864e5),pv=new Date(DAY0-864e5);
 var st=X.sunTimes(y,m,d,lat,lon),rise=st.rise,set=st.set,nr=X.sunTimes(nx.getUTCFullYear(),nx.getUTCMonth()+1,nx.getUTCDate(),lat,lon).rise,
  ps=X.sunTimes(pv.getUTCFullYear(),pv.getUTCMonth()+1,pv.getUTCDate(),lat,lon).set;
 var wd=new Date(DAY0).getUTCDay(),c=P.compute(rise+60000,{y:y,m:m,d:d},lat,lon);
 var ti=c.tithiIdx,ni=X.NAKS.indexOf(c.naks),yi=X.YOGA.indexOf(c.yoga);
 var dl=(set-rise)/8,mu=(set-rise)/15,nm=(nr-set)/15,pnm=(rise-ps)/15;
 var part=function(k){return [rise+(k-1)*dl,rise+k*dl]};
 var bad=[['राहुकाल'].concat(part(RAHU[wd])),['यमगण्ड'].concat(part(YAMA[wd])),['गुलिक काल'].concat(part(GULI[wd]))];
 DURM[wd].forEach(function(k){bad.push(['दुर्मुहूर्त',rise+(k-1)*mu,rise+k*mu])});
 if(wd===2)bad.push(['दुर्मुहूर्त (रात्रि)',set+6*nm,set+7*nm]);
 var kf=function(t){var k=Math.floor(norm(X.moonLon(t)-X.sunLon(t))/6);return /विष्टि/.test(X.karName(k+1))};
 scan(rise,nr,kf).forEach(function(s){bad.push(['भद्रा (विष्टि करण)',s[0],s[1]])});
 var pf=function(t){return norm(X.moonLon(t)-X.ayan(t))>=293.3333};var pan=scan(rise,nr,pf);
 bad.sort(function(a,b){return a[1]-b[1]});bad=bad.reduce(function(o,x){var l=o[o.length-1];if(l&&l[0]===x[0]&&x[1]-l[2]<120000){l[2]=Math.max(l[2],x[2])}else o.push(x.slice());return o},[]);
 // choghadiya
 var ch=[],i,s=DS[wd],ns=(s+5)%7;for(i=0;i<8;i++)ch.push([CH[(s+i)%7],rise+i*dl,rise+(i+1)*dl,0]);
 var ndl=(nr-set)/8;for(i=0;i<8;i++)ch.push([CH[(((ns-2*i)%7)+7)%7],set+i*ndl,set+(i+1)*ndl,1]);
 var good=[];ch.forEach(function(x){var q=CHQ[CH.indexOf(x[0])];if(q>0)good.push([x[1],x[2],x[0]])});
 var abh=[rise+7*mu,rise+8*mu];
 var segs=sub(good,bad.map(function(b){return [b[1],b[2]]})).filter(function(g){return g[1]-g[0]>=20*60000});
 var h='';
 // panchang card
 var tEnd=c.tEnd,nEnd=c.nEnd;
 h+='<section class="dc pc"><h2>🕉️ '+VN[wd]+' · '+$('dmD').value.split('-').reverse().join('-')+' <small>'+C[0]+', '+R.n+'</small></h2><div class="pg">'+
  '<div><i>सूर्योदय</i>'+tm(rise)+'</div><div><i>सूर्यास्त</i>'+tm(set)+'</div>'+
  '<div class="w2"><i>तिथि</i><b>'+tname(ti)+'</b>'+(tEnd&&tEnd<nr?' <small>'+tm(tEnd)+' तक, फिर '+tname((ti+1)%30)+'</small>':'')+'</div>'+
  '<div class="w2"><i>नक्षत्र</i><b>'+c.naks+'</b>'+(nEnd&&nEnd<nr?' <small>'+tm(nEnd)+' तक, फिर '+X.NAKS[(ni+1)%27]+'</small>':'')+'</div>'+
  '<div><i>योग</i><b>'+c.yoga+'</b></div><div><i>करण</i><b>'+c.kar1+'</b></div><div><i>चन्द्र राशि</i><b>'+c.moonR+'</b></div><div><i>मास</i><b>'+c.pmasa+'</b></div></div></section>';
 // ---- one clear time-line: sunrise to next sunrise ----
 var abOK=wd!==3;
 function tl(a0,b0){var pts=[a0,b0];bad.forEach(function(x){pts.push(x[1],x[2])});ch.forEach(function(x){pts.push(x[1],x[2])});if(abOK)pts.push(abh[0],abh[1]);
  pts=pts.filter(function(t){return t>=a0&&t<=b0}).sort(function(p,q){return p-q});var u=[];pts.forEach(function(t){if(!u.length||t-u[u.length-1]>30000)u.push(t)});
  var rows=[];for(var k=0;k+1<u.length;k++){var m=(u[k]+u[k+1])/2,bn=[];bad.forEach(function(x){if(x[1]<=m&&x[2]>m&&bn.indexOf(x[0])<0)bn.push(x[0])});
   var cc=ch.filter(function(x){return x[1]<=m&&x[2]>m})[0],cn=cc?cc[0]:'',q=cc?CHQ[CH.indexOf(cn)]:0,cls,lab;
   if(bn.length){cls='b';lab=bn.join(' + ')}else if(abOK&&abh[0]<=m&&abh[1]>m){cls='a';lab='⭐ अभिजित मुहूर्त'}else if(q===2){cls='g';lab=cn}else if(q===1){cls='c';lab=cn}else{cls='x';lab=cn}
   var L=rows[rows.length-1];
   if(L&&L.cls===cls&&(cls==='g'||cls==='x'||cls==='b'||L.lab===lab)){L.b=u[k+1];lab.split(' + ').forEach(function(z){if(L.ls.indexOf(z)<0)L.ls.push(z)})}else rows.push({a:u[k],b:u[k+1],cls:cls,lab:lab,ls:lab.split(' + ')})}
  return rows.filter(function(r){return r.b-r.a>=60000})}
 var TX={g:['✅','शुभ समय','चौघड़िया'],a:['⭐','सर्वश्रेष्ठ',''],c:['🟡','चर — यात्रा हेतु ठीक','चौघड़िया'],x:['⚪','सामान्य — शुभ कार्य टालें','चौघड़िया'],b:['⛔','अशुभ — शुभ कार्य न करें','']};
 function rowH(r){var T=TX[r.cls],nm=r.cls==='g'||r.cls==='x'||r.cls==='c'?r.ls.join(', ')+' '+T[2]:r.cls==='b'?r.ls.join(' + '):r.lab;
  return '<li class="r'+r.cls+'"><span class="rt">'+tm(r.a)+'<i>–</i>'+tm(r.b)+'</span><span class="rl"><b>'+(r.cls==='a'?nm:T[0]+' '+T[1])+'</b><small>'+(r.cls==='a'?'दिन का सर्वश्रेष्ठ मुहूर्त — लगभग हर शुभ कार्य':r.cls==='g'?nm+' — '+r.ls.map(function(n){return CHW[n]}).filter(Boolean)[0]:nm)+'</small></span></li>'}
 // summary: every named muhurat in one line
 var chip=function(c,n,a0,b0){return '<span class="ck '+c+'"><b>'+n+'</b><span>'+tm(a0)+' – '+tm(b0)+'</span></span>'};
 var sm=chip('kb','🌅 ब्रह्म मुहूर्त',rise-2*pnm,rise-pnm)+(abOK?chip('ka','⭐ अभिजित',abh[0],abh[1]):'<span class="ck kx"><b>⭐ अभिजित</b><span>बुधवार को वर्जित</span></span>');
 bad.forEach(function(x){sm+=chip('kn','⛔ '+x[0],x[1],x[2])});
 sm+=chip('kp','🪔 प्रदोष',set,set+3*nm);
 pan.forEach(function(x){sm+=chip('kn','⚠️ पंचक',x[0],x[1])});
 h+='<section class="dc sm"><h2>📌 आज के सभी मुहूर्त — एक नज़र में</h2><div class="cks">'+sm+'</div>'+(pan.length?'<p class="nt">पंचक में दक्षिण दिशा की यात्रा, लकड़ी-संग्रह, छत डालना, चारपाई बनाना टालें।</p>':'')+'</section>';
 var dayR=tl(rise,set),ngtR=tl(set,nr),gs=dayR.filter(function(r){return r.cls==='g'||r.cls==='a'});
 h+='<section class="dc tlx"><h2>☀️ दिन का समय-क्रम <small>सूर्योदय '+tm(rise)+' से सूर्यास्त '+tm(set)+' तक · ✅ = यहाँ से यहाँ तक सब शुभ</small></h2><ul class="rw">'+dayR.map(rowH).join('')+'</ul>'+
  (gs.length?'':'<p class="nt">आज दिन में कोई साफ़ शुभ समय नहीं बचा — आवश्यक हो तो आचार्य से परामर्श करें।</p>')+
  '<p class="nt">✅ शुभ = अमृत, शुभ, लाभ चौघड़िया जिनमें से राहुकाल, यमगण्ड, गुलिक, दुर्मुहूर्त और भद्रा का समय हटा दिया गया है।</p></section>';
 h+='<details class="dc chd"><summary>🌙 रात का समय-क्रम (सूर्यास्त से अगले सूर्योदय तक)</summary><ul class="rw" style="margin-top:10px">'+ngtR.map(rowH).join('')+'</ul></details>';
 // day nature
 var g=NG[NGI[ni]],tn=ti%15,notes=[];
 notes.push('<li class="z'+g[2]+'"><b>नक्षत्र '+c.naks+' — '+g[0]+'</b><small>'+g[1]+'</small></li>');
 notes.push('<li class="z'+(wd===2||wd===6?0:2)+'"><b>'+VW[wd].split(' — ')[0]+'</b><small>'+VW[wd].split(' — ')[1]+'</small></li>');
 if(ti===29)notes.push('<li class="z0"><b>अमावस्या</b><small>नये शुभ कार्य टालें; पितृ-तर्पण, दान, शान्ति कर्म उत्तम</small></li>');
 else if(tn===3||tn===8||tn===13)notes.push('<li class="z0"><b>रिक्ता तिथि ('+P.TITHI[tn]+')</b><small>नये शुभ कार्य का आरम्भ टालें</small></li>');
 else if(tn===10)notes.push('<li class="z1"><b>एकादशी</b><small>व्रत, विष्णु पूजा; अन्न-संबंधी बड़े आयोजन टालें</small></li>');
 else if(ti===14)notes.push('<li class="z2"><b>पूर्णिमा</b><small>सत्यनारायण कथा, व्रत, दान, पूजा हेतु उत्तम</small></li>');
 else notes.push('<li class="z2"><b>तिथि '+P.TITHI[tn]+'</b><small>सामान्य शुभ कार्यों हेतु ठीक</small></li>');
 if(yi===16||yi===26)notes.push('<li class="z0"><b>'+c.yoga+' योग</b><small>शुभ-मांगलिक कार्य टालें</small></li>');
 h+='<details class="dc chd dn"><summary>📋 आज का दिन किन कामों के लिए</summary><ul class="nl" style="margin-top:10px">'+notes.join('')+'</ul></details>';
 // choghadiya table
 var row=function(x){var q=CHQ[CH.indexOf(x[0])];return '<li class="c'+q+'"><b>'+x[0]+'</b>'+rng(x[1],x[2])+'</li>'};
 h+='<details class="dc chd"><summary>🕰️ पूरा चौघड़िया — दिन और रात</summary><div class="cg"><div><h3>☀️ दिन</h3><ul>'+ch.slice(0,8).map(row).join('')+'</ul></div><div><h3>🌙 रात</h3><ul>'+ch.slice(8).map(row).join('')+'</ul></div></div>'+
  '<p class="nt">हरा = शुभ (अमृत, शुभ, लाभ) · पीला = चर (यात्रा हेतु) · लाल = अशुभ (रोग, काल, उद्वेग)</p></details>';
 $('dmOut').innerHTML=h;
}
function fillC(){$('dmC').innerHTML=REG[S.r].c.map(function(x,i){return '<option value="'+i+'"'+(i===S.c?' selected':'')+'>'+x[0]+'</option>'}).join('');
 document.querySelectorAll('#dmR button').forEach(function(b){b.classList.toggle('on',b.dataset.r===S.r)})}
function today(){var o=parts(Date.now(),REG[S.r].tz);return ymd(new Date(Date.UTC(o.year,o.month-1,o.day)))}
function shift(n){var v=$('dmD').value.split('-');$('dmD').value=ymd(new Date(Date.UTC(+v[0],v[1]-1,+v[2])+n*864e5));run()}
document.querySelectorAll('#dmR button').forEach(function(b){b.onclick=function(){S.r=b.dataset.r;S.c=0;save();fillC();run()}});
$('dmC').onchange=function(){S.c=+this.value;save();run()};
$('dmD').onchange=run;$('dmP').onclick=function(){shift(-1)};$('dmN').onclick=function(){shift(1)};$('dmT').onclick=function(){$('dmD').value=today();run()};
fillC();$('dmD').value=today();run();
})();
