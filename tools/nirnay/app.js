/* निर्णय-सिन्धु खोज — पूरी तरह ऑफ़लाइन। डेटा: data/*.json (ग्रंथ-पाठ, पन्ना-दर-पन्ना), cards.js (निर्णय-कार्ड), toc.js (प्रकरण-सूची) */
(function(){
'use strict';
var $=function(id){return document.getElementById(id)};
var BOOKS=window.NBOOKS, CARDS=window.NCARDS, TOC=window.NTOC;
var BK={};BOOKS.forEach(function(b){BK[b.id]=b;if(LANG!=='hi'){var m={nh:['Nirnayasindhu — Hindi tika','નિર્ણયસિંધુ — હિન્દી ટીકા'],ns:['Nirnayasindhu','નિર્ણયસિંધુ'],ds:['Dharmasindhu','ધર્મસિંધુ'],mc:['Muhurta Chintamani','મુહૂર્તચિંતામણિ'],sp:['Samayaprakasha','સમયપ્રકાશ'],ap:['Ahnikaprakasha','આહ્નિકપ્રકાશ']}[b.id];if(m)b.s=m[LANG==='en'?0:1]}});
var DATA={};        // id -> {pg:[[leaf,p,text]], byLeaf:{}}
var DG=LANG==='en'?'0123456789':LANG==='gu'?'૦૧૨૩૪૫૬૭૮૯':'०१२३४५६७८९',LOC=LANG==='en'?'en-GB':LANG==='gu'?'gu-IN':'hi-IN';function dn(n){return String(n).replace(/[0-9]/g,function(d){return DG[d]})}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
// ---------- सामान्यीकरण (OCR-सहिष्णु) ----------
function nz(s){return s.normalize('NFC').replace(/[\u200c\u200d\u093c\u0951\u0952]/g,'').replace(/[ंँ]/g,'न्').replace(/ः/g,'').replace(/[ञङण]/g,'न').replace(/[षश]/g,'स').replace(/व/g,'ब').replace(/ॠ|ृ/g,'रि').replace(/ऋ/g,'रि').replace(/ळ/g,'ल').replace(/्/g,'').replace(/[।॥|‘’“”"'`\-—,.;:!?()\[\]{}]/g,' ').replace(/\s+/g,' ').toLowerCase().trim()}
function sk(s){return nz(s).replace(/[\u093e-\u094c\u0962\u0963]/g,'').replace(/[अआइईउऊएऐओऔ]/g,'अ').replace(/\s+/g,'')}
// हिंदी/गुजराती/अंग्रेज़ी शब्द → ग्रंथ में मिलने वाले संस्कृत शब्द
var SYN=[['रक्षाबंधन|राखी|rakhi|raksha|રક્ષાબંધન|રાખી','रक्षाबन्धन श्रावणी'],['होली|holi|હોળી|હોલી','होलिका होलाका'],['दिवाली|दीवाली|diwali|દિવાળી','दीपावली लक्ष्मीपूजन'],['भद्रा|bhadra|ભદ્રા','भद्रा विष्टि'],
 ['सूतक|sutak|સૂતક|पातक','आशौच सूतक'],['ग्रहण|grahan|eclipse|ગ્રહણ','ग्रहण'],['एकादशी|ग्यारस|ekadashi|એકાદશી|અગિયારસ','एकादशी'],['पारणा|पारण|parana|પારણા','पारण'],['श्राद्ध|shraddha|શ્રાદ્ધ|बरसी','श्राद्ध'],
 ['जनेऊ|janeu|upanayan|જનોઈ','उपनयन'],['मुंडन|mundan|મુંડન|चोटी','चौल चूडा'],['नामकरण|namkaran|નામકરણ','नामकर्म नामकरण'],['गृहप्रवेश|गृह प्रवेश|grihapravesh|ગૃહપ્રવેશ','गृहप्रवेश'],['शादी|विवाह|marriage|vivah|લગ્ન','विवाह'],
 ['जन्माष्टमी|janmashtami|જન્માષ્ટમી','जन्माष्टमी जयन्ती'],['शिवरात्रि|shivratri|શિવરાત્રી','शिवरात्रि'],['नवरात्र|नवरात्रि|navratri|નવરાત્રી','नवरात्र'],['दशहरा|dussehra|દશેરા','विजयादशमी'],['अधिक मास|अधिकमास|मलमास|પુરુષોત્તમ|અધિક','मलमास अधिमास'],
 ['पितृपक्ष|pitru|શ્રાદ્ધ પક્ષ','महालय'],['संक्रांति|sankranti|સંક્રાંતિ','संक्रान्ति'],['गणेश|ganesh|ગણેશ','गणेश विनायक'],['कृष्ण पक्ष','कृष्णपक्ष'],['पूनम|purnima|પૂનમ|પૂર્ણિમા','पूर्णिमा पौर्णमासी'],['अमावस|amavasya|અમાસ','अमावास्या दर्श']];
function expand(q){var out=[q];SYN.forEach(function(s){if(new RegExp(s[0],'i').test(q))out.push(s[1])});return out.join(' ')}
// ---------- राज्य ----------
var S={tab:'k',loc:'uk',year:new Date().getFullYear()};try{var o=JSON.parse(localStorage.getItem('nirnay')||'{}');if(o.loc)S.loc=o.loc;}catch(e){}
function save(){try{localStorage.setItem('nirnay',JSON.stringify({loc:S.loc}))}catch(e){}}
// ---------- ग्रंथ लोड ----------
function load(id){if(DATA[id])return Promise.resolve(DATA[id]);
 return fetch('data/'+id+'.json').then(function(r){return r.json()}).then(function(d){d.byLeaf={};d.idx={};d.pg.forEach(function(p,i){d.byLeaf[p[0]]=i});DATA[id]=d;return d})}
function loadAll(){return Promise.all(BOOKS.map(function(b){return load(b.id)}))}
function scanUrl(id,leaf){var b=BK[id];if(b.ia)return 'https://archive.org/details/'+b.ia+'/page/n'+leaf+'/mode/1up';return b.ws?'https://sa.wikisource.org/wiki/'+encodeURIComponent(b.ws):''}
// प्रमाण का स्थान: ग्रंथ · परिच्छेद/प्रकरण · प्रसंग · श्लोक-क्रमांक · पृष्ठ
function where(p){var T=TOC[p[1]]||[],sec='',pr='';if(p[1]!=='ap')for(var i=0;i<T.length;i++){var e=T[i];if(e[0]==='#'){if(i+1<T.length&&T[i+1][0]!=='#'&&T[i+1][0]>p[2])break;sec=e[1];pr=''}else if(e[0]<=p[2])pr=e[1];else break}
 var m=String(p[3]).match(/([०-९]+)\s*$/),pn=pageNo(p[1],p[2]),a=['<b>'+BK[p[1]].n+'</b>'];if(sec)a.push(esc(sec.split(' — ')[0]));if(pr)a.push('प्रसंग: '+esc(pr.split(' — ')[0]));if(m)a.push('श्लोक '+m[1]);if(pn)a.push('पृष्ठ <b>'+pn+'</b>');return a.join(' · ')}
function pageNo(id,leaf){var m=(window.NPG||{})[id];return m&&m[leaf]||''}
// ---------- दृश्य ----------
var CAT={vivah:'विवाह',parva:'व्रत-पर्व',vrata:'व्रत-नियम',muhurta:'मुहूर्त',kaal:'काल-निर्णय',shraddha:'श्राद्ध',ashaucha:'आशौच (सूतक)',samskara:'संस्कार'};
function tabs(t){S.tab=t;['k','g','c'].forEach(function(x){$('nt'+x).classList.toggle('on',x===t);$('nv'+x).hidden=x!==t});if(t==='c')calcView();if(t==='g'&&!$('nvg').dataset.done)booksView();scrollTo(0,0)}
function chips(){var C=['विवाह गुण मिलान','विवाह में सूतक','सगोत्र विवाह','एकादशी व्रत','रक्षाबंधन में भद्रा','होलिका दहन','जन्माष्टमी','शिवरात्रि','दीपावली लक्ष्मी पूजन','नवरात्र घटस्थापना','ग्रहण सूतक','अधिक मास','श्राद्ध तिथि','पितृपक्ष','विवाह मास','भद्रा मुख पुच्छ'];
 $('nch').innerHTML=C.map(function(c){return '<button type="button">'+c+'</button>'}).join('');
 $('nch').onclick=function(e){var b=e.target.closest('button');if(b){$('nq').value=b.textContent;run()}}}
var CC={vivah:'#c2185b',parva:'#e65100',vrata:'#3949ab',muhurta:'#00897b',kaal:'#f9a825',shraddha:'#6d4c41',ashaucha:'#546e7a',samskara:'#7b1fa2'},CI={vivah:'💍',parva:'🪔',vrata:'🌙',muhurta:'⏳',kaal:'☀️',shraddha:'🙏',ashaucha:'🕯️',samskara:'🔱'};
var BC={nh:'#bf360c',ns:'#8e1d29',ds:'#1565c0',mc:'#2e7d32',sp:'#6a1b9a',ap:'#00838f'};
function bks(c){return c.p.map(function(p){return p[1]}).filter(function(v,i,a){return a.indexOf(v)===i})}
function chip(id){return '<span class="bch" style="--b:'+BC[id]+'">'+BK[id].s+'</span>'}
function cover(id,cls){var b=BK[id];return b.ia&&id!=='nh'?'<img class="'+(cls||'cv')+'" src="covers/'+id+'.webp" alt="'+b.n+' — मूल ग्रंथ का पहला पन्ना" loading="lazy">':'<span class="'+(cls||'cv')+' cvx" style="--b:'+BC[id]+'"><i>॥ श्रीः ॥</i><b>'+b.n.split(' — ')[0]+'</b><b>'+(b.n.split(' — ')[1]||'')+'</b><small>'+b.a.split(' (')[0]+'</small></span>'}
function cardRow(c){return '<button type="button" class="row" data-c="'+c.id+'" style="--c:'+(CC[c.cat]||'#8e1d29')+'"><span class="i">'+(CI[c.cat]||'📖')+'</span><span><b>'+esc(c.t)+'</b><small class="chs">'+bks(c).map(chip).join('')+'</small></span></button>'}
function home(){var g={};CARDS.forEach(function(c){(g[c.cat]=g[c.cat]||[]).push(c)});
 var IC=CI;
 $('nres').innerHTML='<p class="nnote">कोई भी प्रश्न ऊपर लिखें — जैसे "विवाह किस मास में", "सूतक में पूजा", "एकादशी पारणा"। सबसे ऊपर <b>निष्कर्ष</b> मिलेगा, फिर प्रमाण और ग्रंथ के पन्ने।</p>'+
 Object.keys(CAT).filter(function(k){return g[k]}).map(function(k){return '<details class="fold cf" style="--c:'+CC[k]+'"><summary><span class="fi">'+IC[k]+'</span>'+CAT[k]+' <small>'+dn(g[k].length)+' '+T('निर्णय')+'</small></summary><div class="list">'+g[k].map(cardRow).join('')+'</div></details>'}).join('')+
 shelf()+allIndex()+'<button type="button" class="fold fbtn" id="nyr">🗓️ इस वर्ष के सभी व्रत-पर्व (माह-वार) ›</button>'+
 '<p class="nnote">इन निर्णय-कार्डों के अतिरिक्त — पाँचों ग्रंथों के <b>हर पन्ने</b> में खोज होती है। "📚 ग्रंथ" में हर ग्रंथ की पूरी प्रकरण-सूची और पूरा पाठ है।</p>';
 $('nyr').onclick=function(){tabs('c')}}
// ---------- खोज ----------
var SEQ=0;
function run(){var q=$('nq').value.trim();if(!q){home();return}S.q=q;
 var STW=' किस में करें करे कब क्या कैसे लिए है और का की के को से होती होता चाहिए करना कौन सा सी वाले वाली इस हो तो ना न नहीं हम कोई'.split(' ').map(nz);
 var my=++SEQ, words=nz(expand(q)).split(' ').filter(function(w){return w.length>1&&STW.indexOf(w)<0});
 var qn=nz(q);
 var sc=CARDS.map(function(c){var hay=nz(c.t+' '+c.k+' '+c.q),s=0;words.forEach(function(w){if(hay.indexOf(w)>=0)s+=w.length>3?3:1});if(nz(c.t).indexOf(qn)>=0)s+=6;return [s,c]}).filter(function(x){return x[0]>0}).sort(function(a,b){return b[0]-a[0]});
 var h='';if(sc.length){var tc=sc[0][1];h+='<div class="ans"><small>✅ सरल उत्तर · '+esc(CT(tc))+'</small><p>'+esc(CS(tc))+'</p><button type="button" class="go" data-c="'+tc.id+'">पूरा निर्णय व शास्त्र-प्रमाण ›</button></div>'}
 h+=festSearch(q);h+=tocSearch(words);if(sc.length)h+='<h3 class="nsh3">निर्णय-कार्ड</h3><div class="list">'+sc.slice(0,8).map(function(x){return cardRow(x[1])}).join('')+'</div>';
 h+='<h3 class="nsh3">ग्रंथों में मिले स्थान <small id="nfs">खोज रहे हैं…</small></h3><div id="nft"></div>';
 $('nres').innerHTML=h;
 loadAll().then(function(){if(my!==SEQ)return;fullText(q,words)}).catch(function(){$('nfs').textContent='ग्रंथ-पाठ लोड नहीं हुआ — एक बार नेट से पेज खोलें, फिर बिना नेट भी चलेगा।'})}
function tocSearch(words){var W=words.filter(function(w){return w.length>2}).map(sk).filter(function(x){return x.length>=2});if(!W.length)return '';var out=[];
 BOOKS.forEach(function(b){var T=TOC[b.id]||[],sec='';T.forEach(function(e){if(e[0]==='#'){sec=e[1];return}var t=sk(e[1]),n=0;W.forEach(function(w){if(t.indexOf(w)>=0)n++});if(n)out.push({b:b.id,e:e,n:n,sec:sec})})});
 if(!out.length)return '';out.sort(function(a,b){return b.n-a.n});
 return '<details class="fold cf" style="--c:#5d4037" open><summary><span class="fi">📑</span>ग्रंथों की अनुक्रमणिका में <small>'+dn(out.length)+' प्रकरण</small></summary><div class="list">'+out.slice(0,25).map(function(o){var pn=pageNo(o.b,o.e[0]);return '<button type="button" class="te" data-b="'+o.b+'" data-l="'+o.e[0]+'" style="--b:'+BC[o.b]+'"><span>'+chip(o.b)+' '+esc(o.e[1])+'<small style="display:block;color:var(--ink2)">'+esc(o.sec)+'</small></span><i>'+(pn?'पृ. '+pn:'')+'</i></button>'}).join('')+'</div></details>'}
// सम्पूर्ण विषय-सूची (सभी ग्रंथ)
function allIndex(){return '<details class="fold cf" style="--c:#37474f"><summary><span class="fi">🗂️</span>सम्पूर्ण विषय-सूची — सभी ग्रंथ <small>हर प्रकरण, पृष्ठ सहित</small></summary><div>'+BOOKS.map(function(b){var T=TOC[b.id]||[],n=T.filter(function(e){return e[0]!=='#'}).length;if(!n)return '';
  return '<details class="fold cf" style="--c:'+BC[b.id]+';margin:6px 10px"><summary><span class="fi">📜</span>'+b.s+' <small>'+dn(n)+' प्रकरण</small></summary><div>'+T.map(function(e){return e[0]==='#'?'<h3 class="nsh3">'+esc(e[1])+'</h3>':'<button type="button" class="te" data-b="'+b.id+'" data-l="'+e[0]+'"><span>'+esc(e[1])+'</span><i>'+(pageNo(b.id,e[0])?'पृ. '+pageNo(b.id,e[0]):'')+'</i></button>'}).join('')+'</div></details>'}).join('')+'</div></details>'}
function fullText(q,words){
 // शब्द-संयोजन: सभी (या अधिकतम) शब्द एक ही पन्ने पर। हर शब्द के लिए ढीला (skeleton) मिलान भी।
 var raw=nz(q).split(' ').filter(function(w){return w.length>1}),groups=raw.map(function(w){var alt=[w];SYN.forEach(function(s){if(new RegExp(s[0],'i').test(w))alt=alt.concat(nz(s[1]).split(' '))});return alt.map(sk).filter(function(x){return x.length>=2})}).filter(function(g){return g.length});
 if(!groups.length){$('nfs').textContent='';return}
 var hits=[];
 BOOKS.forEach(function(b){var d=DATA[b.id];if(!d.sk)d.sk=d.pg.map(function(p){return sk(p[2])});
  d.pg.forEach(function(p,i){var t=d.sk[i],n=0,pos=-1;groups.forEach(function(g){for(var j=0;j<g.length;j++){var k=t.indexOf(g[j]);if(k>=0){n++;if(pos<0)pos=k;break}}});
   if(n===groups.length||(groups.length>2&&n>=groups.length-1))hits.push({b:b.id,i:i,n:n})})});
 hits.sort(function(a,b){return b.n-a.n||BOOKS.indexOf(BK[a.b])-BOOKS.indexOf(BK[b.b])||a.i-b.i});
 $('nfs').textContent=hits.length?dn(hits.length)+' पन्ने':'कोई पन्ना नहीं मिला';
 var per={};hits.forEach(function(h){per[h.b]=(per[h.b]||0)+1});
 var show=hits.slice(0,60),firstAlt=groups.map(function(g){return g});
 $('nft').innerHTML=(hits.length?'<p class="nnote">'+BOOKS.filter(function(b){return per[b.id]}).map(function(b){return b.s+' '+dn(per[b.id])}).join(' · ')+'</p>':'')+
  '<div class="list">'+show.map(function(h){var d=DATA[h.b],p=d.pg[h.i];return '<button type="button" class="hit" data-b="'+h.b+'" data-l="'+p[0]+'"><span class="bk">'+BK[h.b].s+' · पृष्ठ '+(p[1]||'—')+'</span><span class="sn">'+snip(p[2],firstAlt)+'</span></button>'}).join('')+'</div>'+(hits.length>60?'<p class="nnote">पहले ६० पन्ने दिखाए — और सटीक शब्द लिखें।</p>':'')}
function snip(t,groups){var g=groups[0]||[],best=-1;
 // मूल पाठ में पहला शब्द ढूँढने के लिए अक्षरशः skeleton-स्थान से अनुमान
 var words=t.split(' ');for(var i=0;i<words.length&&best<0;i++){var w=sk(words[i]+' '+(words[i+1]||''));for(var j=0;j<g.length;j++)if(w.indexOf(g[j])>=0){best=i;break}}
 if(best<0)best=0;var a=Math.max(0,best-12),z=Math.min(words.length,best+22);
 return (a?'… ':'')+words.slice(a,z).map(function(w,k){return a+k===best?'<mark>'+esc(w)+'</mark>':esc(w)}).join(' ')+(z<words.length?' …':'')}
// ---------- कार्ड ----------
function card(id){var c=CARDS.filter(function(x){return x.id===id})[0];if(!c)return;
 (function(){
 var h='<div class="cd"><p class="tg">'+CAT[c.cat]+'</p><h2>'+esc(CT(c))+'</h2>'+(LANG==='hi'?'<p class="qq">❓ '+esc(c.q)+'</p>':'')+
 '<div class="usedb"><span>📚 आधार-ग्रंथ:</span>'+bks(c).map(function(id){return '<button type="button" class="ub" data-bk="'+id+'" style="--b:'+BC[id]+'">'+cover(id,'cvt')+'<b>'+BK[id].s+'</b></button>'}).join('')+'</div>'+
 '<div class="easy"><b>✅ सरल उत्तर</b><p>'+esc(CS(c))+'</p><p class="cons">🙏 '+T('अधिक परामर्श के लिए पंडित जी से संपर्क करें।')+'</p></div>'+
 '<div class="sar" id="nsar"></div>'+PB('c:'+c.id)+
 '<details class="fold cf more" style="--c:#8e1d29"><summary><span class="fi">📖</span>विस्तार से — शास्त्रीय निष्कर्ष व नियम <small>दबाकर खोलें</small></summary><div class="nk"><p>'+esc(c.n)+'</p></div><ul class="pt">'+c.r.map(function(r){return '<li>'+esc(r)+'</li>'}).join('')+'</ul></details>'+
 (c.c?'<div class="yr" id="ncy"></div>':'')+
 '<h3 class="nsh3">शास्त्र-प्रमाण</h3>'+c.p.map(function(p){var b=BK[p[1]],pn=pageNo(p[1],p[2]);return '<div class="pr" style="--b:'+BC[p[1]]+'"><span class="prt">'+BK[p[1]].s+'</span><p class="q">'+esc(p[0])+'</p><div class="src"><span>'+esc(p[3])+'<br>'+where(p)+'</span><button type="button" class="go" data-b="'+p[1]+'" data-l="'+p[2]+'">ग्रंथ में देखें ›</button>'+(p[1]==='ns'&&window.NHMAP[p[2]]!=null?'<button type="button" class="go" data-b="nh" data-l="'+window.NHMAP[p[2]]+'">हिन्दी टीका ›</button>':'')+'</div></div>'}).join('')+
 (c.rel&&c.rel.length?'<h3 class="nsh3">सम्बन्धित निर्णय</h3><div class="list">'+c.rel.map(function(r){var x=CARDS.filter(function(y){return y.id===r})[0];return x?cardRow(x):''}).join('')+'</div>':'')+
 '<p class="nnote">प्रमाण-पाठ ग्रंथ के मूल स्कैन से मिलाकर शुद्ध किया गया है। "ग्रंथ में देखें" से उसी पन्ने का पूरा पाठ और मूल स्कैन देखें।</p></div>';
 sheet(h);if(c.c)calcInto($('ncy'),c.c,true);sar(c)})()}
// ---------- सार-निर्णय (सभी ग्रंथ मिलाकर) ----------
function srcList(c){var seen={},out=[];c.p.forEach(function(p){var k=p[1]+p[2];if(seen[k])return;seen[k]=1;var pn=pageNo(p[1],p[2]);out.push(BK[p[1]].s+(pn?' पृ. '+pn:''))});return out.join(' · ')}
function sar(c){var b=$('nsar');if(!b)return;var L=LOCS[S.loc],y=$('ncy'),vd=y?[].map.call(y.querySelectorAll('.vd'),function(e){return e.innerHTML}).filter(Boolean):[];
 var h='<b>📅 इस वर्ष कब करें? <small>(सभी ग्रंथ मिलाकर)</small></b>';
 if(vd.length)h+='<p class="sy">'+dn(S.year)+' · '+L.n+':</p>'+vd.map(function(x){return '<p>'+x.replace(/^✅\s*/,'')+'</p>'}).join('');
 else{b.style.display='none';return}b.style.display='';
 h+='<p class="sw">आधार: '+esc(srcList(c))+'</p>';b.innerHTML=h;
 if(y&&!y.dataset.so){y.dataset.so=1;new MutationObserver(function(){sar(c)}).observe(y,{childList:true})}}
// ---------- PDF · WhatsApp (साइट का साझा NPDF इंजन) ----------
function PB(k){return '<div class="pdfb"><button type="button" class="pdfbtn" data-pdf="'+k+'">📄 PDF बनाएँ · WhatsApp पर भेजें</button><div class="pmsg"></div></div>'}
function fname(t){var L=LOCS[S.loc],b=(S.q||t).replace(/[\\/:*?"<>|।॥,.?!—–()\[\]]+/g,' ').trim().replace(/\s+/g,'-').slice(0,60);return b+'-'+S.year+'-'+L.n.replace(/\s*\(.*\)/,'').replace(/\s+/g,'')+'.pdf'}
function recBox(sc){var f=sc&&sc.querySelector('.hfin');if(!f)return null;var b=f.querySelector('b'),t=f.querySelector('.ht');return {d:b?b.textContent:'',t:t?t.textContent:''}}
function consultP(){return '<div class="pi" style="--lc:#7a1520"><p style="font-weight:700">🙏 '+T('अधिक परामर्श के लिए पंडित जी से संपर्क करें।')+'</p><p class="note" style="margin:2px 0 0">'+(LANG==='en'?'Acharya Shri Hinalbhai Bhogayata':LANG==='gu'?'આચાર્ય શ્રી હિનલભાઈ ભોગાયતા':'आचार्य श्री हिनलभाई भोगायता')+' · WhatsApp 07459088180</p></div>'}
function pdfCard(c,msg){var L=LOCS[S.loc],y=$('ncy'),B=[],pr=function(p){return '<div class="mantra" style="text-align:left">'+esc(p[0])+'</div><p class="note" style="margin:-4px 0 10px">— '+esc(p[3])+'<br>'+TR(where(p))+'</p>'};
 B.push('<div class="pi" style="--lc:#177245"><b>'+T('सरल उत्तर')+'</b><p style="font-size:17px;font-weight:600">'+esc(CS(c))+'</p></div>');
 var rb=recBox(y);if(rb){var row=function(k,v){return '<tr><td><b>'+T(k)+'</b></td><td>'+v+'</td></tr>'};
  B.push('<h2>'+(LANG==='en'?'This year — '+dn(S.year):LANG==='gu'?'આ વર્ષે — '+dn(S.year):'इस वर्ष — '+dn(S.year))+'</h2><table class="tb">'+row('दिनांक',(function(d){var n=/ की रात$/.test(d);d=d.replace(/ की रात$/,'')+' '+dn(S.year);return n?(LANG==='en'?'Night of '+d:LANG==='gu'?d+' ની રાત્રિ':d+' की रात'):d})(rb.d))+row('अनुशंसित समय','<b>'+esc(rb.t||'—')+'</b>')+row('स्थान',esc(L.n))+'</table>');
  var hg=LANG==='hi'&&y.querySelector('.hg');if(hg){var cg=hg.cloneNode(true);cg.querySelectorAll('button,.tl,.hny,.hfin,h3,.hn').forEach(function(x){x.remove()});cg.querySelectorAll('.hq').forEach(function(x){x.outerHTML='<div class="mantra" style="text-align:left;font-size:14px">'+x.innerHTML+'</div>'});cg.querySelectorAll('*').forEach(function(x){if(x.className!=='mantra'){x.removeAttribute('class');x.removeAttribute('style')}});B.push('<h2>'+(LANG==='en'?'Step by step':LANG==='gu'?'પગલે-પગલે':'चरण-दर-चरण')+'</h2>'+TR(cg.innerHTML))}
  var ny=y.querySelector('.hny table');if(ny)B.push('<h2>'+T('📆 आने वाले वर्ष')+'</h2><table class="tb">'+TR(ny.innerHTML)+'</table>')}
 if(LANG==='hi'){B.push('<h2>विस्तार — शास्त्रीय निष्कर्ष</h2><p style="font-size:15px">'+esc(c.n)+'</p>');B.push('<h2>नियम</h2><ul style="margin:0;padding-left:22px">'+c.r.map(function(r){return '<li style="margin:3px 0">'+esc(r)+'</li>'}).join('')+'</ul>')}
 else B.push('<p class="note">'+T('विस्तृत शास्त्रीय व्याख्या हिन्दी में है; श्लोक मूल संस्कृत में।')+'</p>');
 B.push('<h2>'+T('शास्त्र-प्रमाण')+'</h2>'+c.p.map(pr).join(''));
 B.push(consultP());
 NPDF.make({title:CT(c).split(' — ')[0],sub:T('निर्णय-सिन्धु खोज')+' · '+L.n+' · '+dn(S.year),blocks:B,filename:fname(CT(c)),msg:msg}).catch(function(){})}
document.addEventListener('click',function(e){var m=e.target.closest('.img1');if(!m)return;var w=m.nextElementSibling;if(w.innerHTML){w.innerHTML='';m.textContent='📷 मूल पन्ने का फ़ोटो देखें (नेट चाहिए)';return}
 w.innerHTML='<img src="'+m.dataset.src+'" alt="मूल पन्ना" onerror="this.outerHTML=\'<p class=nnote>फ़ोटो नहीं खुला — नेट जाँचें।</p>\'">';m.textContent='📷 फ़ोटो छिपाएँ'});
document.addEventListener('click',function(e){var b=e.target.closest('[data-pdf]');if(!b)return;var msg=b.parentNode.querySelector('.pmsg');
 if(!window.NPDF){msg.textContent='PDF अभी तैयार नहीं — पेज एक बार नेट से खोलें।';return}
 var k=b.dataset.pdf.split(':');if(k[0]==='c'){var c=CARDS.filter(function(x){return x.id===k[1]})[0];if(c)pdfCard(c,msg)}else if(k[0]==='e')pdfEv(+k[1],msg)});
// ---------- पन्ना पढ़ें ----------
// सेतु टीका: हिन्दी वाक्यों को अलग रंग में (संस्कृत मूल सामान्य रंग में)
var HIW=/(^|[\s,(])(है|हैं|हो|में|को|से|का|की|के|और|नहीं|होता|होती|करना|करे|करें|कहा|लिखा|चाहिये|इसका|उसका|जानना|यह|वह|जो|तो|भी)(?=[\s,।॥)]|$)/g;
function hiMark(s){return s.split(/(?<=[।॥])\s*/).map(function(x){var m=(x.match(HIW)||[]).length;return m>=2?'<span class="hi1">'+esc(x)+'</span>':esc(x)}).join(' ')}
function page(id,leaf,hl){load(id).then(function(d){var i=d.byLeaf[leaf];if(i==null){i=0;for(var k=0;k<d.pg.length;k++)if(d.pg[k][0]<=leaf)i=k}
 var p=d.pg[i],b=BK[id],t=id==='nh'?hiMark(p[2]):esc(p[2]);
 var u=scanUrl(id,p[0]);
 sheet('<div class="rd"><p class="tg">'+b.n+' · '+b.a+'</p><h2>पृष्ठ '+(p[1]||'—')+' <small>(स्कैन-पन्ना '+dn(p[0]+1)+')</small></h2>'+
  '<div class="nav"><button type="button" class="pv" data-b="'+id+'" data-i="'+(i-1)+'"'+(i>0?'':' disabled')+'>‹ पिछला</button><button type="button" class="pv" data-b="'+id+'" data-i="'+(i+1)+'"'+(i<d.pg.length-1?'':' disabled')+'>अगला ›</button></div>'+
  (b.ia?'<button type="button" class="fbtn img1" data-src="https://archive.org/download/'+b.ia+'/page/n'+p[0]+'_w1000.jpg">📷 मूल पन्ने का फ़ोटो देखें (नेट चाहिए)</button><div class="imgw"></div>':'')+
  (id==='ns'&&window.NHMAP[p[0]]!=null?'<button type="button" class="fbtn" style="background:'+BC.nh+'" data-b="nh" data-l="'+window.NHMAP[p[0]]+'">📖 इस पन्ने का हिन्दी अर्थ (सेतु टीका) ›</button>':'')+
  (id==='nh'?'<p class="nnote">इस संस्करण में हर संस्कृत अंश के बाद पं. ज्वालाप्रसाद मिश्र कृत हिन्दी अर्थ (सेतु टीका, ई. १९१३) छपा है — नीचे पन्ने का पूरा पाठ (हिन्दी अर्थ नीले रंग में)। पन्ने आगे-पीछे करके पूरा प्रसंग पढ़ें।</p>':'')+
  '<div class="tx">'+t+'</div>'+
  (b.ia?'<p class="nnote">यह पाठ स्कैन से मशीन द्वारा पढ़ा गया (OCR) है — कहीं-कहीं अक्षर-त्रुटि सम्भव है। शुद्ध पाठ हेतु मूल स्कैन देखें।</p>':'<p class="nnote">डिजिटल पाठ: संस्कृत विकिस्रोत।</p>')+
  (u?'<a class="scan" href="'+u+'" target="_blank" rel="noopener">📜 मूल स्कैन देखें (नेट चाहिए) ↗</a>':'')+'</div>',true)})}
function pageIdx(id,i){var d=DATA[id];if(d&&d.pg[i])page(id,d.pg[i][0])}
// ---------- ग्रंथ ----------
function used(id){return CARDS.filter(function(c){return c.p.some(function(p){return p[1]===id})})}
function shelf(){return '<details class="fold cf" style="--c:#5d4037" open><summary><span class="fi">📚</span>आधार-ग्रंथ <small>इन ग्रंथों से सब निर्णय</small></summary><div class="shelf">'+BOOKS.map(function(b){return '<button type="button" class="sb1" data-bk="'+b.id+'">'+cover(b.id,'cvs')+'<b>'+b.s+'</b><small>'+dn(used(b.id).length)+' निर्णय</small></button>'}).join('')+'</div></details>'}
function booksView(){$('nvg').dataset.done=1;
 $('nvg').innerHTML='<div class="ghd"><b>📚 ग्रंथ-संग्रह</b><p>इन '+dn(BOOKS.length)+' मूल ग्रंथों से सारे निष्कर्ष निकाले गए हैं। ग्रंथ पर दबाएँ — परिचय, उससे लिए गए निर्णय, प्रकरण-सूची और पूरा पाठ।</p></div>'+
 '<div class="ggrid">'+BOOKS.map(function(b){var n=used(b.id).length;return '<button type="button" class="gcard" data-bk="'+b.id+'" style="--b:'+BC[b.id]+'">'+cover(b.id)+'<span class="gi"><b>'+b.n+'</b><small>'+b.a+'</small><em>'+dn(n)+' '+T('निर्णय')+' · '+dn(Object.keys(window.NPG[b.id]||{}).length)+' पन्ने</em></span></button>'}).join('')+'</div>'+
 '<p class="nnote">सभी ग्रंथ सार्वजनिक (public-domain) मुद्रित संस्करण हैं। चित्र — मूल स्कैन का पहला पन्ना (Internet Archive)। वीरमित्रोदय का पाठ संस्कृत विकिस्रोत से है, इसलिए उसका चित्र नहीं, केवल नाम-पट।</p>'}
function tocView(id){var b=BK[id],T=TOC[id]||[],U=used(id);
 sheet('<div class="tc"><div class="bhero" style="--b:'+BC[id]+'">'+cover(id,'cvb')+'<div><p class="tg">'+(b.ia?'मूल मुद्रित ग्रंथ':'डिजिटल पाठ')+'</p><h2>'+b.n+'</h2><p>'+b.a+'</p><p class="nnote" style="margin:4px 0 0">'+b.ed+'</p></div></div>'+
  (U.length?'<details class="fold cf" style="--c:'+BC[id]+'" open><summary><span class="fi">✅</span>इस ग्रंथ से लिए गए निर्णय <small>'+dn(U.length)+'</small></summary><div class="list">'+U.map(cardRow).join('')+'</div></details>':'')+
  '<details class="fold cf" style="--c:'+BC[id]+'"><summary><span class="fi">📑</span>प्रकरण-सूची <small>दबाकर खोलें</small></summary><div>'+T.map(function(e){return e[0]==='#'?'<h3 class="nsh3">'+esc(e[1])+'</h3>':'<button type="button" class="te" data-b="'+id+'" data-l="'+e[0]+'"><span>'+esc(e[1])+'</span><i>'+(pageNo(id,e[0])?'पृ. '+pageNo(id,e[0]):'')+'</i></button>'}).join('')+'</div></details>'+
  '<button type="button" class="fbtn" style="background:'+BC[id]+'" data-b="'+id+'" data-l="'+(T.filter(function(e){return e[0]!=='#'})[0]||[0])[0]+'">📖 पूरा पाठ पढ़ें ›</button>'+
  (b.ia?'<a class="scan" href="https://archive.org/details/'+b.ia+'" target="_blank" rel="noopener">📜 पूरा मूल स्कैन (नेट चाहिए) ↗</a>':'')+'</div>')}
// ---------- शीट (पूर्ण-पृष्ठ परत) ----------
var STACK=[];
function sheet(h,replace){var el=$('nsh');if(replace&&STACK.length)STACK.pop();STACK.push(h);el.innerHTML='<div class="stb"><button type="button" class="bk2" aria-label="वापस">‹ वापस</button></div><div class="sc">'+h+'</div>';el.hidden=false;document.body.classList.add('nso');el.scrollTop=0;
 if(history.state!=='ns')history.pushState('ns','')}
function back(){STACK.pop();if(STACK.length){var h=STACK.pop();sheet(h)}else{$('nsh').hidden=true;document.body.classList.remove('nso')}}
window.addEventListener('popstate',function(){if(!$('nsh').hidden){back();if(!$('nsh').hidden)history.pushState('ns','')}});
document.addEventListener('click',function(e){var t=e.target.closest('[data-c],[data-b],[data-bk],.bk2,.pv');if(!t)return;
 if(t.classList.contains('bk2')){history.back();return}
 if(t.classList.contains('pv')){pageIdx(t.dataset.b,+t.dataset.i);return}
 if(t.dataset.c){card(t.dataset.c);return}
 if(t.dataset.bk){tocView(t.dataset.bk);return}
 if(t.dataset.b){page(t.dataset.b,+t.dataset.l);return}});
// ---------- पर्व-काल गणना ----------
var X=window.PKX,PK=window.PK;
var LOCS={uk:{n:'लंदन (UK)',tz:'Europe/London',lat:51.5072,lon:-0.1276},lei:{n:'लेस्टर (UK)',tz:'Europe/London',lat:52.6369,lon:-1.1398},bhm:{n:'बर्मिंघम (UK)',tz:'Europe/London',lat:52.4862,lon:-1.8904},man:{n:'मैनचेस्टर (UK)',tz:'Europe/London',lat:53.4808,lon:-2.2426},lds:{n:'लीड्स (UK)',tz:'Europe/London',lat:53.8008,lon:-1.5491},brd:{n:'ब्रैडफ़र्ड (UK)',tz:'Europe/London',lat:53.795,lon:-1.7594},cdf:{n:'कार्डिफ़ (UK)',tz:'Europe/London',lat:51.4816,lon:-3.1791},gla:{n:'ग्लासगो (UK)',tz:'Europe/London',lat:55.8642,lon:-4.2518},ahd:{n:'अहमदाबाद',tz:'Asia/Kolkata',lat:23.0225,lon:72.5714},ujj:{n:'उज्जैन',tz:'Asia/Kolkata',lat:23.1765,lon:75.7885},del:{n:'दिल्ली',tz:'Asia/Kolkata',lat:28.6139,lon:77.209},mum:{n:'मुम्बई',tz:'Asia/Kolkata',lat:19.076,lon:72.8777},vns:{n:'वाराणसी',tz:'Asia/Kolkata',lat:25.3176,lon:82.9739}};
if(LANG!=='hi'){var LN={uk:['London (UK)','લંડન (UK)'],lei:['Leicester (UK)','લેસ્ટર (UK)'],bhm:['Birmingham (UK)','બર્મિંગહામ (UK)'],man:['Manchester (UK)','માન્ચેસ્ટર (UK)'],lds:['Leeds (UK)','લીડ્સ (UK)'],brd:['Bradford (UK)','બ્રેડફર્ડ (UK)'],cdf:['Cardiff (UK)','કાર્ડિફ (UK)'],gla:['Glasgow (UK)','ગ્લાસગો (UK)'],ahd:['Ahmedabad','અમદાવાદ'],ujj:['Ujjain','ઉજ્જૈન'],del:['Delhi','દિલ્હી'],mum:['Mumbai','મુંબઈ'],vns:['Varanasi','વારાણસી']};Object.keys(LOCS).forEach(function(k){if(LN[k])LOCS[k].n=LN[k][LANG==='en'?0:1]})}
function N(x){return ((x%360)+360)%360}
function el(t){return N(X.moonLon(t)-X.sunLon(t))}
function tix(t){return Math.floor(el(t)/12)}           // 0..29
function kix(t){return Math.floor(el(t)/6)}            // 0..59 करण
function isV(k){return k>=7&&k<=56&&k%7===0}           // विष्टि
function fmt(ms,tz){return new Intl.DateTimeFormat(LOC,{timeZone:tz,hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).format(new Date(ms)).replace(/[0-9]/g,function(d){return DG[d]})}
function fdtY(ms,tz){return new Intl.DateTimeFormat(LOC,{timeZone:tz,day:'numeric',month:'long',year:'numeric',weekday:'long'}).format(new Date(ms)).replace(/[0-9]/g,function(d){return DG[d]})}
function fdt(ms,tz){return new Intl.DateTimeFormat(LOC,{timeZone:tz,day:'numeric',month:'short',weekday:'short'}).format(new Date(ms)).replace(/[0-9]/g,function(d){return DG[d]})}
function fdtm(ms,tz){return fdt(ms,tz)+' '+fmt(ms,tz)}
function civ(ms,tz){var o={};new Intl.DateTimeFormat('en-GB',{timeZone:tz,year:'numeric',month:'numeric',day:'numeric'}).formatToParts(new Date(ms)).forEach(function(p){o[p.type]=+p.value});return {y:o.year,m:o.month,d:o.day}}
function sun(y,m,d,L){return X.sunTimes(y,m,d,L.lat,L.lon)}
function bound(a,b,fn){var v=fn(a);for(var i=0;i<30;i++){var m=(a+b)/2;if(fn(m)===v)a=m;else b=m}return b}
function tithiSpan(t,target){ // target 0..29 वाली तिथि का आरम्भ-अन्त (t उस तिथि में)
 var a=t,b=t;while(tix(a-3600e3)===target)a-=3600e3;a=bound(a-3600e3,a,function(x){return tix(x)===target});
 while(tix(b+3600e3)===target)b+=3600e3;b=bound(b,b+3600e3,function(x){return tix(x)===target});return [a,b]}
function masaAt(t,L){var c=civ(t,L.tz),r=PK.compute(t,c,L.lat,L.lon);return {m:['चैत्र','वैशाख','ज्येष्ठ','आषाढ','श्रावण','भाद्रपद','आश्विन','कार्तिक','मार्गशीर्ष','पौष','माघ','फाल्गुन'].indexOf(r.masa),adhik:r.adhik,name:r.masa}}
function daysOf(L,y){var out=[];for(var i=-2;i<370;i++){var dt=new Date(Date.UTC(y,0,1+i)),c={y:dt.getUTCFullYear(),m:dt.getUTCMonth()+1,d:dt.getUTCDate()},s=sun(c.y,c.m,c.d,L),dt2=new Date(Date.UTC(c.y,c.m-1,c.d+1)),s2=sun(dt2.getUTCFullYear(),dt2.getUTCMonth()+1,dt2.getUTCDate(),L);out.push({c:c,R:s.rise,S:s.set,R2:s2.rise})}return out}
function kala(D,k){var day=D.S-D.R,nt=D.R2-D.S;switch(k){
 case 'apr':return [D.R+day*3/5,D.R+day*4/5,'अपराह्ण'];case 'mad':return [D.R+day*2/5,D.R+day*3/5,'मध्याह्न'];
 case 'prd':return [D.S,D.S+nt*3/15,'प्रदोष'];case 'nis':return [D.S+nt*7/15,D.S+nt*8/15,'निशीथ'];
 case 'aru':return [D.R-96*60e3,D.R,'अरुणोदय (सूर्योदय से ९६ मिनट पहले)'];case 'uda':return [D.R,D.R+day*3/15,'सूर्योदय के बाद ३ मुहूर्त'];}}
function overlap(a,b,fn){var n=0,st=(b-a)/40;for(var t=a+st/2;t<b;t+=st)if(fn(t))n++;return n/40}
function vishtiIn(a,b){var out=[],t=a,cur=isV(kix(a)),st=cur?a:null;for(t=a+600e3;t<=b;t+=600e3){var v=isV(kix(t));if(v!==cur){var x=bound(t-600e3,t,function(z){return isV(kix(z))===cur});if(cur)out.push([st,x]);else st=x;cur=v}}if(cur)out.push([st,b]);return out}
// भद्रा मुख/पुच्छ (मुहूर्तचिन्तामणि ४४): तिथि के ८ प्रहर; मुख = प्रहर की पहली ५ घटी, पुच्छ = प्रहर की अन्तिम ३ घटी (घटी = तिथि/६०)
var MUKH={3:5,7:2,10:7,14:4,17:8,21:3,24:6,28:1},PUCH={3:8,7:1,10:6,14:3,17:7,21:2,24:5,28:4};
function mukhPuch(target,span){var L=span[1]-span[0],pr=L/8,g=L/60,m=MUKH[target],p=PUCH[target];if(!m)return null;
 var ms=span[0]+(m-1)*pr,ps=span[0]+p*pr-3*g;return {mukh:[ms,ms+5*g],puch:[ps,ps+3*g]}}
function findParva(spec,L,y){var D=daysOf(L,y),tg=spec.t===30?29:(spec.pk?14+spec.t:spec.t-1),res=[];
 for(var i=1;i<D.length-1;i++){var d=D[i];if(d.c.y!==y)continue;
  var a=tix(d.R),b=tix(d.R2-1);if((tg-a+30)%30>(b-a+30)%30)continue;
  var tt=a===tg?d.R:(b===tg?d.R2-1:null);if(tt==null)for(var q=d.R;q<d.R2;q+=18e5)if(tix(q)===tg){tt=q;break}
  if(tt==null)continue;var mm=masaAt(tt,L);
  if(mm.m!==spec.m||mm.adhik)continue;
  var span=tithiSpan(tt,tg);if(res.length&&Math.abs(res[res.length-1].span[0]-span[0])<36e5){res[res.length-1].days.push(i);continue}
  res.push({span:span,days:[i],masa:mm.name})}
 return res.map(function(r){var ds=[];for(var j=r.days[0]-1;j<=r.days[r.days.length-1]+1;j++){var d=D[j],k=kala(d,spec.k),ov=overlap(k[0],k[1],function(t){return tix(t)===tg});if(ov>0||r.days.indexOf(j)>=0)ds.push({d:d,k:k,ov:ov})}r.ds=ds;return r})}
function verdict(spec,ds){var hit=ds.filter(function(x){return x.ov>0});
 if(hit.length===1)return hit[0];
 if(hit.length>1){var f=hit[0],l=hit[hit.length-1];
  if(spec.gp)return (f.ov<0.999&&l.ov>=0.999)?l:f;
  if(spec.both)return spec.both==='u'?l:f;return {amb:1}}
 if(spec.none)return {none:spec.none};
 return null}
function calcInto(box,spec,mini){var L=LOCS[S.loc],y=S.year,tz=L.tz;
 if(spec.ekadashi)return ekadashiInto(box,L,y,mini);if(spec.mahalaya)return mahalayaInto(box,L,y,mini);
 var R;try{R=findParva(spec,L,y)}catch(e){box.innerHTML='<p class="nnote">गणना नहीं हो सकी।</p>';return}
 var h='<b>📅 '+dn(y)+' — '+L.n+'</b>'+locBar();
 if(!R.length)h+='<p class="nnote">इस वर्ष यह तिथि (अधिक मास छोड़कर) नहीं मिली।</p>';
 R.forEach(function(r){var h0;(function(){var v=verdict(spec,r.ds),tg=spec.t===30?29:(spec.pk?14+spec.t:spec.t-1);
  h+='<dl><dt>तिथि</dt><dd>'+fdtm(r.span[0],tz)+' से '+fdtm(r.span[1],tz)+'</dd>';
  r.ds.forEach(function(x){h+='<dt>'+fdt(x.d.R,tz)+'</dt><dd>'+x.k[2]+' '+fmt(x.k[0],tz)+'–'+fmt(x.k[1],tz)+' · '+(x.ov>0?'<span class="ok">तिथि व्याप्त ('+dn(Math.round(x.ov*100))+'%)</span>':'<span class="no">व्याप्त नहीं</span>')+'</dd>'});
  if(spec.b){var vv=vishtiIn(r.span[0]-36e5,r.span[1]+36e5),mp=mukhPuch(tg,r.span);
   h+='<dt>भद्रा</dt><dd>'+(vv.length?vv.map(function(s){return fdtm(s[0],tz)+' – '+fmt(s[1],tz)}).join(', '):'नहीं')+'</dd>';
   if(mp&&vv.length)h+='<dt>भद्रा-मुख</dt><dd class="no">'+fmt(mp.mukh[0],tz)+'–'+fmt(mp.mukh[1],tz)+' (सर्वथा त्याज्य)</dd><dt>भद्रा-पुच्छ</dt><dd>'+fmt(mp.puch[0],tz)+'–'+fmt(mp.puch[1],tz)+'</dd>'}
  h+='</dl>';if(spec.b)h+=bhadraWhy(tg,r.span,tz,spec);h0=h.length;
  if(spec.rk){h+=rakshaVerdict(r,tz);return}
  if(spec.hk){h+=holikaVerdict(r,tz)+holikaGuide(r,tz);return}
  if(v&&v.amb){h+='<p class="vd">⚖️ दोनों दिन '+r.ds[0].k[2]+' में तिथि व्याप्त — ग्रंथ में इस स्थिति का विशेष नियम (कार्ड में) देखकर निर्णय करें।</p>';return}
  if(v&&v.none){var ud0=r.ds.filter(function(x){return x.d.R>r.span[0]&&x.d.R<r.span[1]}),dd=v.none==='u'?ud0[ud0.length-1]:r.ds.filter(function(x){return x.d.S>r.span[0]})[0];
   h+='<p class="vd">✅ किसी भी दिन '+r.ds[0].k[2]+' में तिथि नहीं — शास्त्र-नियम से '+(v.none==='u'?'दूसरा (परा)':'पहला (पूर्वा)')+' दिन'+(dd?': <b>'+fdt(dd.d.R,tz)+'</b>':'')+'।</p>';return}
  if(v){var k=v.k,a=k[0],z=k[1];if(spec.b){vishtiIn(a,a+864e5).forEach(function(s){if(s[0]<=a&&s[1]>a)a=s[1]})}
   var tE=r.span[1];if(tE<z&&spec.k!=='nis')z=Math.max(a,tE);
   h+='<p class="vd">✅ शास्त्र-नियम के अनुसार: <b>'+fdt(v.d.R,tz)+'</b>'+(a<z?' · '+k[2]+' में <b>'+fmt(a,tz)+' – '+fmt(z,tz)+'</b>':'')+(spec.b&&a>=z?' — इस काल में भद्रा है; भद्रा समाप्ति ('+fmt(a,tz)+') के बाद करें':'')+'</p>'}
  else{var ud=r.ds.filter(function(x){return x.d.R>r.span[0]&&x.d.R<r.span[1]})[0];
   h+='<p class="vd">⚠️ किसी भी दिन '+r.ds[0].k[2]+' में तिथि नहीं — शास्त्र-नियम से परा (सूर्योदय-व्यापिनी) तिथि ग्राह्य'+(ud?': <b>'+fdt(ud.d.R,tz)+'</b>':'')+'। कार्ड के नियम अवश्य देखें।</p>'}})();
  var vdm=h.slice(h0).match(/<p class="vd">[^]*?<\/p>/);if(vdm&&!spec.hk)h+=genGuide(spec,r,tz,vdm[0])});
 h+='<p class="nnote">गणना फ़ोन पर ही, खगोलीय सूत्रों से (लाहिरी अयनांश)। दिन को पाँच भागों में बाँटकर मध्याह्न/अपराह्ण; रात्रि के १५ मुहूर्तों से प्रदोष (पहले ३) व निशीथ (८वाँ)।</p>';
 box.innerHTML=h;bindLoc(box,spec,mini)}
// रक्षाबन्धन — धर्मसिन्धु: उदय-व्यापिनी पूर्णिमा ३ मुहूर्त से अधिक → उसी दिन अपराह्ण/प्रदोष; कम → पूर्व दिन भद्रा-रहित प्रदोष आदि
function rakshaVerdict(r,tz){var L=LOCS[S.loc],D2=null,D1=null;r.ds.forEach(function(x){if(x.d.R>r.span[0]&&x.d.R<r.span[1]&&!D2)D2=x.d});
 r.ds.forEach(function(x){if(x.d.R<r.span[0]+864e5&&x.d.R2>r.span[0]&&x.d.S>r.span[0])D1=D1||x.d});
 var free=function(a,z){vishtiIn(a,a+864e5).forEach(function(s){if(s[0]<=a&&s[1]>a)a=s[1]});return [a,z]};
 if(D2){var mu3=(D2.S-D2.R)/5,after=r.span[1]-D2.R;
  if(after>mu3){var ap=kala(D2,'apr'),pr=kala(D2,'prd'),w=free(ap[0],pr[1]);
   return '<p class="vd">✅ धर्मसिन्धु-नियम: सूर्योदय के बाद पूर्णिमा '+dn(Math.round(after/6e4))+' मिनट (तीन मुहूर्त = '+dn(Math.round(mu3/6e4))+' मि. से अधिक) — <b>'+fdt(D2.R,tz)+'</b> को रक्षाबन्धन। श्रेष्ठ काल: अपराह्ण '+fmt(ap[0],tz)+'–'+fmt(ap[1],tz)+' या प्रदोष '+fmt(pr[0],tz)+'–'+fmt(pr[1],tz)+(w[0]>ap[0]?' (भद्रा '+fmt(w[0],tz)+' तक — उसके बाद)':'')+'। अनुशंसित समय: <b>'+(w[0]<ap[1]?fmt(w[0],tz)+' – '+fmt(ap[1],tz)+(ap[1]-w[0]<36e5?' या प्रदोष '+fmt(pr[0],tz)+' – '+fmt(pr[1],tz):''):fmt(w[0],tz)+' – '+fmt(Math.max(pr[1],w[0]+36e5),tz))+'</b>।</p>'}
  else if(D1)return pre(D1,'सूर्योदय के बाद पूर्णिमा केवल '+dn(Math.round(Math.max(0,after)/6e4))+' मिनट (तीन मुहूर्त से कम) — इसलिए पहले दिन')}
 else if(D1)return pre(D1,'अगले सूर्योदय पर पूर्णिमा नहीं — इसलिए पूर्णिमा वाले दिन');
 return '<p class="vd">⚠️ स्थिति असामान्य — कार्ड के नियम देखें।</p>';
 function pre(D,why){var ap=kala(D,'apr'),pr=kala(D,'prd'),a=Math.max(ap[0],r.span[0]),w=free(a,pr[1]);
  return '<p class="vd">✅ धर्मसिन्धु-नियम: '+why+' <b>'+fdt(D.R,tz)+'</b> को, भद्रा-रहित काल में। '+(w[0]<w[1]?'समय: <b>'+fmt(w[0],tz)+' – '+fmt(w[1],tz)+'</b>'+(w[0]>a?' (भद्रा-समाप्ति के बाद; अपराह्ण/प्रदोष)':' (अपराह्ण से प्रदोष तक)'):'अपराह्ण-प्रदोष में भद्रा है — <b>भद्रा समाप्ति ('+fmt(w[0],tz)+') के बाद</b> रात्रि में (निर्णयामृत)')+'।</p>'}}
// होलिका — धर्मसिन्धु (फाल्गुन मास, होलिका-निर्णय): प्रदोष-व्यापिनी भद्रा-रहित पूर्णिमा; परदिन प्रदोष-स्पर्श न हो तो —
// भद्रा निशीथ से पहले समाप्त → भद्रा के बाद; निशीथ के बाद तक → भद्रा-मुख छोड़कर भद्रा में (पुच्छ श्रेष्ठ)
function holikaVerdict(r,tz){var D1=null,D2=null;r.ds.forEach(function(x){var d=x.d;if(d.S>r.span[0]&&d.S<r.span[1]){if(!D1)D1=d;else D2=d}});
 if(!D1)return '<p class="vd">⚠️ इस वर्ष किसी दिन सूर्यास्त पर पूर्णिमा नहीं — कार्ड के नियम देखें।</p>';
 if(D2){var p2=kala(D2,'prd');return '<p class="vd">✅ धर्मसिन्धु-नियम: दोनों दिन प्रदोष में पूर्णिमा — परदिन <b>'+fdt(D2.R,tz)+'</b> को प्रदोष में होलिका-दहन: <b>'+fmt(p2[0],tz)+' – '+fmt(Math.min(p2[1],r.span[1]),tz)+'</b>।</p>'}
 var p1=kala(D1,'prd'),vv=vishtiIn(D1.R,D1.R2+6*36e5).filter(function(s){return s[1]>p1[0]&&s[0]<D1.R2}),tg=14,mp=mukhPuch(tg,r.span);
 var head='✅ धर्मसिन्धु-नियम: <b>'+fdt(D1.R,tz)+'</b> की रात्रि (अगले दिन प्रदोष में पूर्णिमा नहीं)। ';
 if(!vv.length||vv[0][0]>=p1[1])return '<p class="vd">'+head+'प्रदोष भद्रा-रहित — होलिका-दहन <b>'+fmt(p1[0],tz)+' – '+fmt(vv.length?Math.min(p1[1],vv[0][0]):p1[1],tz)+'</b>।</p>';
 if(vv[0][0]>p1[0])return '<p class="vd">'+head+'प्रदोष के आरम्भ में भद्रा-रहित काल — <b>'+fmt(p1[0],tz)+' – '+fmt(vv[0][0],tz)+'</b>।</p>';
 var be=vv[0][1],nis=D1.S+(D1.R2-D1.S)/2;
 if(be<=nis)return '<p class="vd">'+head+'भद्रा निशीथ से पहले समाप्त ('+fmt(be,tz)+') — <b>भद्रा समाप्ति के बाद '+fmt(be,tz)+' से</b> होलिका-दहन।</p>';
 return '<p class="vd">'+head+'भद्रा निशीथ के बाद तक ('+fmt(be,tz)+') — भद्रा-मुख'+(mp?' ('+fmt(mp.mukh[0],tz)+'–'+fmt(mp.mukh[1],tz)+')':'')+' छोड़कर भद्रा में ही; श्रेष्ठ: <b>भद्रा-पुच्छ'+(mp?' '+fmt(mp.puch[0],tz)+' – '+fmt(mp.puch[1],tz):'')+'</b>। (भद्रा-पुच्छ न मिले तो प्रदोष के बाद, मुख छोड़कर।)</p>'}

var KX=LANG==='en'?{apr:'Aparahna — 4th fifth of the day (afternoon)',mad:'Madhyahna — 3rd fifth of the day (midday)',prd:'Pradosh — first 3 muhurtas of the night after sunset (about 2–2½ hours)',nis:'Nishitha — midnight (8th muhurta of the night)',aru:'Arunodaya — 96 minutes before sunrise',uda:'Sunrise — udaya tithi',chd:'At moonrise',pur:'Purvahna — first third of the day'}:LANG==='gu'?{apr:'અપરાહ્ણ — દિવસનો ચોથો પાંચમો ભાગ (બપોર પછી)',mad:'મધ્યાહ્ન — દિવસનો ત્રીજો પાંચમો ભાગ (બપોર)',prd:'પ્રદોષ — સૂર્યાસ્ત પછી રાત્રિના પહેલા ૩ મુહૂર્ત (આશરે ૨–૨½ કલાક)',nis:'નિશીથ — મધ્યરાત્રિ (રાત્રિનું ૮મું મુહૂર્ત)',aru:'અરુણોદય — સૂર્યોદયથી ૯૬ મિનિટ પહેલાં',uda:'સૂર્યોદય — ઉદયા તિથિ',chd:'ચંદ્રોદય સમયે',pur:'પૂર્વાહ્ણ — દિવસનો પહેલો ત્રીજો ભાગ'}:{apr:'अपराह्ण — दिन का चौथा पाँचवाँ भाग (दोपहर बाद)',mad:'मध्याह्न — दिन का तीसरा पाँचवाँ भाग (दोपहर)',prd:'प्रदोष — सूर्यास्त के बाद रात्रि के पहले ३ मुहूर्त (लगभग २–२½ घंटे)',nis:'निशीथ — आधी रात (रात्रि का ८वाँ मुहूर्त)',aru:'अरुणोदय — सूर्योदय से ९६ मिनट पहले',uda:'सूर्योदय — उदया तिथि',chd:'चन्द्रोदय के समय',pur:'पूर्वाह्ण — दिन का पहला तिहाई भाग'};
function yrRows(spec){if(S._row)return '';var L=LOCS[S.loc],y0=S.year,out=[];S._row=1;
 try{for(var y=y0+1;y<=y0+3;y++){S.year=y;var tmp=document.createElement('div');calcInto(tmp,spec,true);var vd=tmp.querySelector('.vd');if(!vd)continue;var bs=vd.querySelectorAll('b');
  out.push('<tr><td><b>'+dn(y)+'</b></td><td>'+(bs[0]?bs[0].innerHTML:'—')+'</td><td>'+(bs[1]?bs[1].innerHTML:'')+'</td></tr>')}}catch(e){}
 S.year=y0;S._row=0;return out.length?'<div class="hny"><b>📆 आने वाले वर्ष ('+L.n+') — अपने-आप गणना</b><table><tr><th>वर्ष</th><th>दिन</th><th>समय</th></tr>'+out.join('')+'</table><p class="nnote">ऊपर ‹ › से कोई भी वर्ष चुनें — हर वर्ष की गणना अपने-आप होती है।</p></div>':''}
function genGuide(spec,r,tz,vdHtml){if(S._row)return '';var c=CARDS.filter(function(x){return x.c===spec})[0];if(!c)return '';var L=LOCS[S.loc],st=[],n=0,
 step=function(q,a,ok,ref){n++;st.push('<li><b class="hn">'+dn(n)+'</b><div><p class="hqq">'+q+'</p><p class="ha '+(ok===false?'no':'ok')+'">'+a+'</p>'+(ref||'')+'</div></li>')},
 P=function(p){return refq(p[1],p[2],p[0],p[3])};
 var tn=CT(c).split(' — ')[0].split(' (')[0];
 step('तिथि कब से कब है?',LANG==='hi'?fdtm(r.span[0],tz)+' से '+fdtm(r.span[1],tz)+' तक ('+L.n+' के समय से)।':fdtm(r.span[0],tz)+' → '+fdtm(r.span[1],tz)+' ('+L.n+')',true,'');
 if(spec.k)step('शास्त्र के अनुसार किस समय वाली तिथि लेनी है?',KX[spec.k]||spec.k,true,P(c.p[0]));
 step('किस दिन उस समय तिथि है?',r.ds.map(function(x){return fdt(x.d.R,tz)+': '+(LANG==='hi'?x.k[2]:T(x.k[2]))+' '+fmt(x.k[0],tz)+'–'+fmt(x.k[1],tz)+' — '+(x.ov>0?'✔ '+(LANG==='en'?'tithi present':LANG==='gu'?'તિથિ છે':'तिथि है')+' ('+dn(Math.round(x.ov*100))+'%)':'✘ '+(LANG==='en'?'not present':LANG==='gu'?'તિથિ નથી':'तिथि नहीं'))}).join('<br>'),true,'');
 if(spec.b){var vv=vishtiIn(r.span[0]-36e5,r.span[1]+36e5);step('भद्रा है?',vv.length?'हाँ — '+vv.map(function(s){return fdtm(s[0],tz)+' – '+fmt(s[1],tz)}).join(', ')+'। भद्रा का समय छोड़ना है।':'नहीं।',!vv.length,c.p[1]?P(c.p[1]):'')}
 var rule=c.r.filter(function(x){return /दोनों|पहले दिन|दूसरे दिन|परदिन|पूर्व/.test(x)})[0];
 step('तो कौन-सा दिन? (नियम)',(rule?esc(rule)+'<br>':'')+'→ '+vdHtml.replace(/<\/?p[^>]*>/g,'').replace(/^✅\s*/,''),true,c.p[2]&&!spec.b?P(c.p[2]):'');
 var bs=(function(){var d=document.createElement('div');d.innerHTML=vdHtml;return d.querySelectorAll('b')})();
 var fin='<div class="hfin" style="background:linear-gradient(135deg,'+(CC[c.cat]||'#8e1d29')+',#4a148c)"><small>✅ अंतिम निर्णय · '+dn(S.year)+' · '+L.n+'</small><b>'+(bs[0]?bs[0].innerHTML:'—')+'</b>'+(bs[1]?'<p class="ht" style="font-size:24px">'+bs[1].innerHTML+'</p>':'')+''+(spec.k==='nis'?'<p>(आधी रात — अर्थात अगली तारीख़ के आरम्भ में)</p>':'')+'<p class="hc">🙏 '+T('अधिक परामर्श के लिए पंडित जी से संपर्क करें।')+'</p></div>';
 return '<div class="hg" style="border-color:'+(CC[c.cat]||'#ef6c00')+'"><h3>🧭 '+esc(tn)+' '+dn(S.year)+' — कब और किस समय? <small>(चरण-दर-चरण, प्रमाण सहित)</small></h3>'+fin+'<ol class="hst">'+st.join('')+'</ol>'+yrRows(spec)+'</div>'}

// होलिका-दहन — चरण-दर-चरण: इस वर्ष की स्थिति → कौन-सा प्रमाण लागू → अंतिम दिन व समय
function hkDecide(r){var D1=null,D2=null;r.ds.forEach(function(x){var d=x.d;if(d.S>r.span[0]&&d.S<r.span[1]){if(!D1)D1=d;else D2=d}});
 if(!D1)return null;var o={D1:D1,D2:D2,p1:kala(D1,'prd'),nis:D1.S+(D1.R2-D1.S)/2,mp:mukhPuch(14,r.span)};
 o.vv=vishtiIn(D1.S-6*36e5,D1.R2+6*36e5).filter(function(s){return s[1]>o.p1[0]&&s[0]<D1.R2});
 if(D2){var p2=kala(D2,'prd');o.day=D2;o.a=p2[0];o.z=Math.min(p2[1],r.span[1]);o.case='both';return o}
 o.day=D1;var p1=o.p1,v=o.vv[0];
 if(!v||v[0]>=p1[1]){o.case='free';o.a=p1[0];o.z=v?Math.min(p1[1],v[0]):p1[1]}
 else if(v[0]>p1[0]){o.case='early';o.a=p1[0];o.z=v[0]}
 else if(v[1]<=o.nis){o.case='after';o.a=v[1];o.z=o.nis}
 else{o.case='puch';if(o.mp&&o.mp.puch[1]>p1[0]){o.a=o.mp.puch[0];o.z=o.mp.puch[1]}else{o.a=Math.max(p1[1],o.mp?o.mp.mukh[1]:p1[1]);o.z=o.a+36e5;o.case='nopuch'}}
 return o}
function refq(b,leaf,q,who){var pn=pageNo(b,leaf);return '<div class="hq" style="--b:'+BC[b]+'"><p>"'+esc(q)+'"</p><span>— '+esc(who)+' · <b>'+BK[b].s+(pn?' पृ. '+pn:'')+'</b> <button type="button" class="go" data-b="'+b+'" data-l="'+leaf+'">देखें ›</button></span></div>'}
function tline(o,tz){var A=o.day.S,Z=o.day.R2,T=Z-A,pc=function(x){return Math.max(0,Math.min(100,(x-A)/T*100)).toFixed(2)},sg=function(a,z,c,t){if(z<=A||a>=Z)return '';a=Math.max(a,A);z=Math.min(z,Z);return '<i class="'+c+'" style="left:'+pc(a)+'%;width:'+(pc(z)-pc(a)).toFixed(2)+'%"><em>'+t+'</em></i>'};
 var h='<div class="tl"><div class="tlb">'+sg(o.day===o.D1?o.p1[0]:kala(o.day,'prd')[0],o.day===o.D1?o.p1[1]:kala(o.day,'prd')[1],'tp','प्रदोष');
 if(o.day===o.D1)o.vv.forEach(function(v){h+=sg(v[0],v[1],'tb2','भद्रा')});
 if(o.day===o.D1&&o.mp&&o.vv.length){h+=sg(o.mp.mukh[0],o.mp.mukh[1],'tm','मुख');h+=sg(o.mp.puch[0],o.mp.puch[1],'tq','पुच्छ')}
 h+=sg(o.a,o.z,'tok','✔');h+='<b class="tn" style="left:'+pc(o.nis)+'%"></b></div><div class="tll"><span>सूर्यास्त '+fmt(A,tz)+'</span><span>आधी रात '+fmt(o.nis,tz)+'</span><span>सूर्योदय '+fmt(Z,tz)+'</span></div>'+
 '<div class="tlk"><span><i class="tp"></i>प्रदोष</span><span><i class="tb2"></i>भद्रा</span><span><i class="tm"></i>भद्रा-मुख (कभी नहीं)</span><span><i class="tq"></i>भद्रा-पुच्छ</span><span><i class="tok"></i>दहन का समय</span></div></div>';return h}
function holikaGuide(r,tz){if(S._row)return '';var o=hkDecide(r);if(!o)return '';var L=LOCS[S.loc],st=[],n=0,step=function(q,a,ok,refs){n++;st.push('<li><b class="hn">'+dn(n)+'</b><div><p class="hqq">'+q+'</p><p class="ha '+(ok?'ok':'no')+'">'+a+'</p>'+(refs||'')+'</div></li>')};
 var P0=refq('ns',191,'प्रदोषव्यापिनी ग्राह्या पौर्णिमा फाल्गुनी सदा । तस्यां भद्रामुखं त्यक्त्वा पूज्या होला निशामुखे ॥','नारद-वचन');
 step('किस दिन सूर्यास्त के बाद (प्रदोष में) पूर्णिमा है?',o.D2?'दोनों दिन — '+fdt(o.D1.R,tz)+' और '+fdt(o.D2.R,tz)+' की शाम पूर्णिमा है। तब दूसरा दिन लेते हैं।':'केवल '+fdt(o.D1.R,tz)+' की शाम (प्रदोष '+fmt(o.p1[0],tz)+'–'+fmt(o.p1[1],tz)+') में पूर्णिमा है। अगली शाम से पहले पूर्णिमा समाप्त ('+fdtm(r.span[1],tz)+')। इसलिए यही दिन।',true,P0+(o.D2?refq('ds',138,'सा प्रदोषव्यापिनी भद्रारहिता ग्राह्या ।','धर्मसिन्धु — होलिका-निर्णय'):''));
 if(o.case!=='both'){var v=o.vv[0];
  step('उस शाम (प्रदोष) में भद्रा है?',!v||v[0]>=o.p1[1]?'नहीं — प्रदोष भद्रा से मुक्त है।':(v[0]>o.p1[0]?'भद्रा '+fmt(v[0],tz)+' से शुरू होती है — उससे पहले का प्रदोष भद्रा-मुक्त है।':'हाँ — भद्रा '+fdtm(v[0],tz)+' से '+fdtm(v[1],tz)+' तक है। भद्रा में होलिका नहीं जलाते।'),!v||v[0]>o.p1[0],refq('ns',191,'भद्रायां दीपिता होली राष्ट्रभङ्गं करोति वै । नगरस्य च नैवेष्टा तस्मात्तां परिवर्जयेत् ॥','पुराणसमुच्चय'));
  if(o.case==='after'||o.case==='puch'||o.case==='nopuch'){var be=v[1];
   step('भद्रा आधी रात ('+fmt(o.nis,tz)+') से पहले खत्म होती है?',o.case==='after'?'हाँ — भद्रा '+fmt(be,tz)+' पर खत्म। इसलिए भद्रा खत्म होते ही, आधी रात से पहले दहन।':'नहीं — भद्रा '+fdtm(be,tz)+' तक है। तब भद्रा का "मुख" छोड़कर, भद्रा के "पुच्छ" (अंतिम भाग) में दहन।',o.case==='after',
    o.case==='after'?refq('ds',138,'पूर्वदिने यदि निशीथात्प्राक् भद्रासमाप्तिस्तदा भद्रावसानोत्तरमेव होलिकादीपनम् ।','धर्मसिन्धु')+refq('ns',191,'दिनार्धात्परतोऽपि स्यात्फाल्गुनी पूर्णिमा यदि । रात्रौ भद्रावसाने तु होलिका दीप्यते तदा ॥','निर्णयसिन्धु'):
    refq('ds',138,'निशीथोत्तरं भद्रासमाप्तौ भद्रामुखं त्यक्त्वा भद्रायामेव ।','धर्मसिन्धु')+refq('mc',49,'यामेष्वन्त्यघटीत्रयं शुभकरं पुच्छम्','मुहूर्तचिन्तामणि, श्लोक ४४'))}}
 step('दिन में कर सकते हैं?','नहीं — सूर्यास्त से पहले होलिका-दहन किसी भी ग्रंथ में मान्य नहीं।',false,refq('ds',138,'दिवा होलिकादीपनं तु सर्वग्रन्थविरुद्धम् ।','धर्मसिन्धु'));
 var fin='<div class="hfin"><small>🔥 अंतिम निर्णय · '+dn(S.year)+' · '+L.n+'</small><b>'+fdt(o.day.R,tz)+' की रात</b><p class="ht">'+fmt(o.a,tz)+' – '+fmt(o.z,tz)+'</p>'+(civ(o.a,tz).d!==civ(o.day.R,tz).d?'<p>(आधी रात के बाद — अर्थात '+fdt(o.a,tz)+' तड़के)</p>':'')+'<p>'+({both:'प्रदोष-काल में (दूसरे दिन)',free:'प्रदोष-काल में — भद्रा नहीं',early:'प्रदोष में, भद्रा शुरू होने से पहले',after:'भद्रा खत्म होने के बाद, आधी रात से पहले',puch:'भद्रा-पुच्छ में (भद्रा का शुभ अंतिम भाग)',nopuch:'भद्रा-मुख खत्म होने के बाद (पुच्छ प्रदोष से पहले था)'})[o.case]+'</p>'+
  (o.mp&&o.vv.length&&o.case!=='both'&&o.case!=='free'?'<p class="hx">❌ न करें: भद्रा-मुख '+fmt(o.mp.mukh[0],tz)+'–'+fmt(o.mp.mukh[1],tz)+'</p>':'')+'<p class="hc">🙏 '+T('अधिक परामर्श के लिए पंडित जी से संपर्क करें।')+'</p></div>';
 // आने वाले वर्ष — अपने-आप
 var yrs=[];for(var y=S.year+1;y<=S.year+3;y++){try{var R2=findParva({m:11,pk:0,t:15,k:'prd',b:1,hk:1},L,y);if(R2[0]){var q=hkDecide(R2[0]);if(q)yrs.push('<tr><td><b>'+dn(y)+'</b></td><td>'+fdt(q.day.R,tz)+'</td><td>'+fmt(q.a,tz)+' – '+fmt(q.z,tz)+'</td></tr>')}}catch(e){}}
 return '<div class="hg"><h3>🔥 होलिका-दहन '+dn(S.year)+' — कब और किस समय? <small>(चरण-दर-चरण, प्रमाण सहित)</small></h3>'+fin+tline(o,tz)+'<ol class="hst">'+st.join('')+'</ol>'+
  (yrs.length?'<div class="hny"><b>📆 आने वाले वर्ष ('+L.n+') — अपने-आप गणना</b><table><tr><th>वर्ष</th><th>दिन</th><th>समय</th></tr>'+yrs.join('')+'</table><p class="nnote">ऊपर ‹ › से कोई भी वर्ष चुनें — हर वर्ष की गणना अपने-आप होती है।</p></div>':'')+'</div>'}
// भद्रा — मुख / मध्य / पुच्छ: क्यों वर्जित, कब छूट (छिपा हुआ; दबाने पर खुलता है)
function bhadraWhy(tg,span,tz,spec){var vv=vishtiIn(span[0]-36e5,span[1]+36e5);if(!vv.length)return '';
 var mp=mukhPuch(tg,span),g=(span[1]-span[0])/60,B=vv[0],T=B[1]-B[0],seg=function(a,z,c,t){a=Math.max(a,B[0]);z=Math.min(z,B[1]);if(z<=a)return '';return '<i class="'+c+'" style="left:'+((a-B[0])/T*100).toFixed(2)+'%;width:'+((z-a)/T*100).toFixed(2)+'%" title="'+t+'"></i>'};
 var bar=mp?'<div class="bbar">'+seg(B[0],B[1],'bm','भद्रा')+seg(mp.mukh[0],mp.mukh[1],'bx','मुख')+seg(mp.puch[0],mp.puch[1],'bp','पुच्छ')+'</div><div class="bl"><span>'+fmt(B[0],tz)+'</span><span>'+fmt(B[1],tz)+'</span></div>':'';
 var sp=spec.hk?'फाल्गुनी (होलिका)':'श्रावणी (रक्षाबन्धन)';
 return '<details class="why"><summary>❓ भद्रा में क्यों नहीं? मुख · मध्य · पुच्छ समझें <small>(दबाएँ)</small></summary><div>'+bar+
 '<ul class="bk3"><li><b class="no">🔴 भद्रा-मुख</b>'+(mp?' '+fmt(mp.mukh[0],tz)+'–'+fmt(mp.mukh[1],tz):'')+' — <b>सर्वथा त्याज्य</b>। मुहूर्तचिन्तामणि: "विष्टेरास्यमसत्" — भद्रा का मुख अशुभ। (निर्धारित प्रहर की पहली ५ घड़ी)</li>'+
 '<li><b style="color:#a86400">🟠 मध्य (शेष भद्रा)</b>'+' '+fmt(B[0],tz)+'–'+fmt(B[1],tz)+' (मुख-पुच्छ छोड़कर) — शुभ/मांगलिक कर्म वर्जित। '+sp+' के लिए विशेष निषेध: "भद्रायां द्वे न कर्तव्ये श्रावणी फाल्गुनी तथा । श्रावणी नृपतिं हन्ति ग्रामं दहति फाल्गुनी ॥" (निर्णयसिन्धु)</li>'+
 '<li><b class="ok">🟢 भद्रा-पुच्छ</b>'+(mp?' '+fmt(mp.puch[0],tz)+'–'+fmt(mp.puch[1],tz):'')+' — <b>शुभकर</b>। मुहूर्तचिन्तामणि: "यामेष्वन्त्यघटीत्रयं शुभकरं पुच्छम्" (निर्धारित प्रहर की अन्तिम ३ घड़ी)। धर्मसिन्धु: भद्रा निशीथ के बाद तक हो तो होलिका-दहन भद्रा-पुच्छ में।</li></ul>'+
 '<p class="nnote">गणना: इस तिथि की लम्बाई '+dn(Math.round((span[1]-span[0])/6e4))+' मिनट → १ घड़ी = तिथि/६० = '+dn(Math.round(g/6e4*10)/10)+' मिनट; तिथि के ८ प्रहर (हर प्रहर '+dn(Math.round(g*7.5/6e4))+' मिनट)। '+(tg===14?'पूर्णिमा: मुख ४थे प्रहर की पहली ५ घड़ी, पुच्छ ३रे प्रहर की अन्तिम ३ घड़ी।':'')+
 ' मुहूर्तचिन्तामणि यह भी कहता है कि तिथि के पूर्वार्ध की भद्रा रात्रि में हो तो शुभकरी — पर श्रावणी व फाल्गुनी के लिए निर्णयसिन्धु-धर्मसिन्धु का विशेष निषेध लागू है; इसलिए यहाँ केवल पुच्छ की छूट ली गई है।</p>'+
 '<button type="button" class="go" data-b="mc" data-l="49">मुहूर्तचिन्तामणि श्लोक ४४ देखें ›</button></div></details>'}
function locBar(){var op=function(k){return '<option value="'+k+'"'+(k===S.loc?' selected':'')+'>'+LOCS[k].n+'</option>'},ks=Object.keys(LOCS);return '<div class="lb"><select class="ls" aria-label="स्थान"><optgroup label="🇬🇧 यूके">'+ks.filter(function(k){return LOCS[k].tz==='Europe/London'}).map(op).join('')+'</optgroup><optgroup label="🇮🇳 भारत">'+ks.filter(function(k){return LOCS[k].tz!=='Europe/London'}).map(op).join('')+'</optgroup></select><span class="yb"><button type="button" class="ym">‹</button><b>'+dn(S.year)+'</b><button type="button" class="yp">›</button></span></div>'}
function bindLoc(box,spec,mini){var s=box.querySelector('.ls');if(s)s.onchange=function(){S.loc=s.value;save();calcInto(box,spec,mini)};
 var m=box.querySelector('.ym'),p=box.querySelector('.yp');if(m)m.onclick=function(){S.year--;calcInto(box,spec,mini)};if(p)p.onclick=function(){S.year++;calcInto(box,spec,mini)}}
function ekadashiInto(box,L,y,mini){var D=daysOf(L,y),tz=L.tz,rows=[];
 for(var i=1;i<D.length-1;i++){var d=D[i];if(d.c.y!==y)continue;var a=tix(d.R);if(a!==10&&a!==25)continue;if(tix(D[i-1].R)===a)continue;
  var aru=tix(d.R-96*60e3)===a-1,ud=true,nxt=tix(D[i+1].R)===a,sp=tithiSpan(d.R,a),mm=masaAt(d.R,L);
  var smarta=nxt?'१ला (गृहस्थ) / २रा (यति, वैष्णव)':'यही दिन',vaish=aru?(tix(D[i+1].R)===a||tix(D[i+1].R)===a+1?'अगला दिन (अरुणोदय में दशमी-वेध)':'यही'):(nxt?'२रा दिन':'यही दिन');
  rows.push('<tr><td>'+fdt(d.R,tz)+'</td><td>'+mm.name+(mm.adhik?' (अधिक)':'')+' '+(a===10?'शुक्ल':'कृष्ण')+'</td><td>'+fdtm(sp[0],tz)+' – '+fdtm(sp[1],tz)+'</td><td>'+(aru?'<span class="no">अरुणोदय में दशमी</span>':'शुद्ध')+(nxt?' · दो दिन':'')+'</td></tr>')}
 box.innerHTML='<b>📅 '+dn(y)+' की एकादशियाँ — '+L.n+'</b>'+locBar()+'<div class="tw"><table><tr><th>सूर्योदय पर एकादशी</th><th>मास</th><th>एकादशी काल</th><th>वेध</th></tr>'+rows.join('')+'</table></div><p class="nnote">स्मार्त: सूर्योदय-व्यापिनी (उदया) एकादशी। वैष्णव: अरुणोदय (सूर्योदय से ९६ मिनट पहले) में दशमी हो तो वह दिन छोड़कर अगले दिन। "दो दिन" — दोनों सूर्योदयों पर एकादशी: गृहस्थ पहला, यति/वैष्णव दूसरा दिन।</p>';bindLoc(box,{ekadashi:1},mini)}
function mahalayaInto(box,L,y,mini){var D=daysOf(L,y),tz=L.tz,rows=[];
 for(var i=1;i<D.length-1;i++){var d=D[i];if(d.c.y!==y)continue;var k=kala(d,'apr'),best=-1,bo=0;
  for(var t=15;t<30;t++){var ov=overlap(k[0],k[1],function(x){return tix(x)===t});if(ov>bo){bo=ov;best=t}}
  if(best<0)continue;var mm=masaAt(k[0],L);if(mm.m!==5||mm.adhik)continue;
  var nm=best===29?'अमावस्या':['प्रतिपदा','द्वितीया','तृतीया','चतुर्थी','पञ्चमी','षष्ठी','सप्तमी','अष्टमी','नवमी','दशमी','एकादशी','द्वादशी','त्रयोदशी','चतुर्दशी'][best-15];
  rows.push('<tr><td>'+fdt(d.R,tz)+'</td><td>'+nm+(best===28?' <span class="no">(सामान्यतः वर्जित)</span>':'')+'</td><td>'+fmt(k[0],tz)+'–'+fmt(k[1],tz)+'</td></tr>')}
 box.innerHTML='<b>📅 '+dn(y)+' पितृपक्ष — अपराह्ण-व्यापिनी तिथि ('+L.n+')</b>'+locBar()+'<div class="tw"><table><tr><th>दिन</th><th>अपराह्ण में तिथि</th><th>अपराह्ण</th></tr>'+rows.join('')+'</table></div><p class="nnote">जिस तिथि को मृत्यु हुई, उस तिथि का श्राद्ध उस दिन करें जिस दिन वह तिथि अपराह्ण में (अधिक भाग) हो। चतुर्दशी में सामान्य महालय नहीं (शस्त्रहत आदि अपवाद)।</p>';bindLoc(box,{mahalaya:1},mini)}
function calcView(){var v=$('nvc');var P=CARDS.filter(function(c){return c.c});
 v.innerHTML='<div class="yr top" id="ncb"></div><div id="ncal"></div>'+
 '<details class="fold"><summary>📌 शास्त्र-नियम सहित विस्तृत निर्णय <small>('+dn(P.length)+' पर्व — भद्रा, कर्मकाल, प्रमाण)</small></summary><div><div class="pp">'+P.map(function(c){return '<button type="button" class="pc" data-p="'+c.id+'">'+esc(c.t.split(' — ')[0].split(' (')[0])+'</button>'}).join('')+'</div><div class="yr" id="ncv"></div></div></details>';
 var top=function(){var b=$('ncb');b.innerHTML='<b>🗓️ वार्षिक पर्व-पञ्चाङ्ग</b>'+locBar();
  var sl=b.querySelector('.ls');sl.onchange=function(){S.loc=sl.value;save();top();calYear($('ncal'));redo()};
  b.querySelector('.ym').onclick=function(){S.year--;top();calYear($('ncal'));redo()};b.querySelector('.yp').onclick=function(){S.year++;top();calYear($('ncal'));redo()}};
 var curP=null,redo=function(){if(curP){$('ncv').innerHTML='';calcInto($('ncv'),curP.c,false);addBtn(curP)}},addBtn=function(c){var a=document.createElement('button');a.type='button';a.className='go';a.dataset.c=c.id;a.textContent='पूरा निर्णय व प्रमाण ›';$('ncv').appendChild(a)};
 top();calYear($('ncal'));
 v.querySelector('.pp').onclick=function(e){var b=e.target.closest('.pc');if(!b)return;v.querySelectorAll('.pc').forEach(function(x){x.classList.toggle('on',x===b)});curP=CARDS.filter(function(x){return x.id===b.dataset.p})[0];redo()};
 v.querySelector('.fold').addEventListener('toggle',function(){if(this.open&&!curP)v.querySelector('.pc').click()})}
/*@CAL@*/
// ---------- आरम्भ ----------
$('ntk').onclick=function(){tabs('k')};$('ntg').onclick=function(){tabs('g')};$('ntc').onclick=function(){tabs('c')};
var tm;$('nq').oninput=function(){clearTimeout(tm);tm=setTimeout(run,350)};$('nf').onsubmit=function(e){e.preventDefault();$('nq').blur();run()};
(function(){var h=document.querySelector('.nhd');if(h)h.insertAdjacentHTML('beforeend',langBar());if(LANG!=='hi'){document.documentElement.lang=LANG==='en'?'en':'gu';trNode(document.body);new MutationObserver(function(ms){ms.forEach(function(m){m.addedNodes.forEach(function(n){if(n.nodeType===1)trNode(n);else if(n.nodeType===3&&n.parentNode)trNode(n.parentNode)})})}).observe(document.body,{childList:true,subtree:true})}})();
chips();home();
var q0=new URLSearchParams(location.search).get('q');if(q0){$('nq').value=q0;run()}
})();
