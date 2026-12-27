(function(){
var V=document.getElementById('rmv'),C=['#8e1d29','#bf360c','#2e7d32','#6d4c41','#c2185b','#b71c1c','#1565c0'];
var DN='०१२३४५६७८९';function n(x){return String(x).replace(/\d/g,function(d){return DN[d]})}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var LB={'चौ':'चौपाई','छं':'छन्द','दो':'दोहा / सोरठा','श्लो':'श्लोक'},CL={'चौ':'','छं':'chh','दो':'do','श्लो':'shl'};
function rng(p){var r=p.r;if(!r[1])return 'आरम्भ';return r[0]===r[1]?'दोहा '+n(r[0]):'दोहा '+n(r[0])+'–'+n(r[1])}
function two(l){l=l.replace(/ ॥/g,'\u00a0॥');var k=l.indexOf('। ');if(k>0&&k<l.length-4)return '<p class="cw"><span>'+esc(l.slice(0,k+1))+'</span><span>'+esc(l.slice(k+2))+'</span></p>';return '<p>'+esc(l)+'</p>'}
function home(){var h='<div class="kd">';RM.N.forEach(function(k,i){var P=RM.P[i],last=P[P.length-1].r[1];
 h+='<a class="kc" href="#k='+(i+1)+'" style="--c:'+C[i]+'"><em>'+n(i+1)+'</em><span><b>'+k+'</b><small>'+n(P.length)+' प्रसंग · '+n(last)+' दोहे</small></span></a>'});
 V.innerHTML=h+'</div>';document.title='श्रीरामचरितमानस · मूल पाठ'}
function kand(k){var P=RM.P[k-1],h='<div class="crumb"><a href="#">श्रीरामचरितमानस</a> › '+RM.N[k-1]+'</div><ol class="pl">';
 P.forEach(function(p,j){h+='<li><a href="#k='+k+'&p='+(j+1)+'"><i>'+n(j+1)+'</i><b>'+esc(p.t)+'</b><small>'+rng(p)+'</small></a></li>'});
 V.innerHTML=h+'</ol>';document.title=RM.N[k-1]+' · श्रीरामचरितमानस'}
function pras(k,j,hl){var P=RM.P[k-1],p=P[j-1];if(!p)return kand(k);
 var h='<div class="crumb"><a href="#">श्रीरामचरितमानस</a> › <a href="#k='+k+'">'+RM.N[k-1]+'</a> › प्रसंग '+n(j)+'</div>';
 h+='<button type="button" class="cp" id="cp">कॉपी</button><h2 class="pt">'+esc(p.t)+'</h2><p class="pr">'+RM.N[k-1]+' · '+rng(p)+'</p>'+(p.k?'<div class="ks"><span class="kl">📖 कथा-सार</span><p>'+esc(p.k)+'</p><small>— यह सार इसी प्रसंग के मूल पाठ ('+RM.N[k-1]+' · '+rng(p)+') के आधार पर है; प्रमाण नीचे दिया मूल पाठ ही है।'+(k==5?' विनायकी टीका सहित पूरा अर्थ “सुन्दरकाण्ड कथा” में देखें।':'')+'</small></div>':'');
 if(k===1)h+='<p class="pr" style="font-size:.85em">ℹ️ बालकाण्ड की विनायकी टीका 1915 की पुरानी छपाई के स्कैन से ली गई है — कहीं-कहीं छपाई/स्कैन की अशुद्धि रह सकती है; जो अंश पढ़ा नहीं जा सका वह छोड़ दिया है।</p>';
 if(k===5)h+='<a class="lk" href="../sundarkand-katha/">📖 सुन्दरकाण्ड की विस्तृत कथा, भावार्थ, विनायकी टीका और वाल्मीकि-प्रमाण के लिए — “श्री सुन्दरकाण्ड कथा” खोलें ›</a>';
 var li=0;p.b.forEach(function(b){h+='<div class="blk '+CL[b[0]]+'"><div class="lb">'+LB[b[0]]+(b[2]?' '+n(b[2]):'')+'</div>'+b[1].map(function(l,j){var c=li%3,tk=b[3]&&b[3][j];return '<div class="c'+c+'" data-i="'+(li++)+'">'+two(l)+'</div>'+(tk?'<div class="vk">'+tk.map(function(x){return '<span class="vl">'+(x[0]?esc(x[0]):'अर्थ')+' — श्री विनायकी टीका</span><p>'+esc(x[1])+'</p>'}).join('')+'</div>':'')}).join('')+'</div>'});
 if(j===P.length)h+='<p class="sop">इति श्रीमद्रामचरितमानसे सकलकलिकलुषविध्वंसने '+RM.S[k-1]+' सोपानः समाप्तः।<br>('+RM.N[k-1]+' समाप्त)</p>';
 var pk=j>1?[k,j-1]:(k>1?[k-1,RM.P[k-2].length]:null),nk=j<P.length?[k,j+1]:(k<7?[k+1,1]:null);
 h+='<div class="nav"><button type="button" id="pv"'+(pk?'':' disabled')+'>← पिछला प्रसंग</button><button type="button" id="nx"'+(nk?'':' disabled')+'>अगला प्रसंग →</button></div>';
 V.innerHTML=h;document.title=p.t+' · '+RM.N[k-1];
 if(pk)document.getElementById('pv').onclick=function(){location.hash='k='+pk[0]+'&p='+pk[1]};
 if(nk)document.getElementById('nx').onclick=function(){location.hash='k='+nk[0]+'&p='+nk[1]};
 document.getElementById('cp').onclick=function(){var t=p.t+'\n('+RM.N[k-1]+' · '+rng(p)+')\n\n'+p.b.map(function(b){return LB[b[0]]+'\n'+b[1].join('\n')}).join('\n\n');
  var b=this;(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent='✓ कॉपी हुआ';setTimeout(function(){b.textContent='कॉपी'},1500)},function(){})};
 if(hl!=null){var e=V.querySelector('[data-i="'+hl+'"]');if(e){e.classList.add('flash');setTimeout(function(){e.scrollIntoView({block:'center'})},30);return}}
 window.scrollTo(0,0)}
function norm(s){return s.replace(/[^\u0900-\u0963\u0966-\u097f]/g,'').replace(/[ँं]/g,'ं')}
function search(q){var Q=norm(q),r=[];if(Q.length<2){home();return}
 RM.P.forEach(function(P,ki){P.forEach(function(p,j){var li=0;if(norm(p.t).indexOf(Q)>=0)r.push([ki+1,j+1,null,p.t,1]);p.b.forEach(function(b){b[1].forEach(function(l){if(r.length<300&&norm(l).indexOf(Q)>=0)r.push([ki+1,j+1,li,l,0]);li++})})})});
 var h='<div class="crumb"><a href="#">श्रीरामचरितमानस</a> › खोज: “'+esc(q)+'” · '+n(r.length)+(r.length>=300?'+':'')+' परिणाम</div><div class="res">';
 if(!r.length)h+='<p>कुछ नहीं मिला — दूसरा शब्द आज़माएँ।</p>';
 r.forEach(function(x){h+='<a href="#k='+x[0]+'&p='+x[1]+(x[2]!=null?'&l='+x[2]:'')+'">'+(x[4]?'📁 <b>'+esc(x[3])+'</b>':esc(x[3]))+'<small>'+RM.N[x[0]-1]+' · '+esc(RM.P[x[0]-1][x[1]-1].t)+'</small></a>'});
 V.innerHTML=h+'</div>';window.scrollTo(0,0)}
function route(){var m=location.hash.slice(1),o={};m.split('&').forEach(function(x){var a=x.split('=');if(a[0])o[a[0]]=decodeURIComponent(a[1]||'')});
 if(o.q!=null){document.getElementById('rmq').value=o.q;return search(o.q)}
 var k=+o.k;if(k>=1&&k<=7){if(o.p)pras(k,+o.p,o.l!=null?+o.l:null);else kand(k);if(!o.p)window.scrollTo(0,0)}else home()}
document.getElementById('rmf').addEventListener('submit',function(e){e.preventDefault();var q=document.getElementById('rmq').value.trim();location.hash='q='+encodeURIComponent(q)});
var fs=+(localStorage.getItem('rmFs3')||1.85);function sf(){document.documentElement.style.setProperty('--fs',fs+'rem');localStorage.setItem('rmFs3',fs)}sf();
document.getElementById('fsM').onclick=function(){fs=Math.max(.9,+(fs-.08).toFixed(2));sf()};document.getElementById('fsP').onclick=function(){fs=Math.min(3,+(fs+.08).toFixed(2));sf()};
window.addEventListener('hashchange',route);route();
})();
