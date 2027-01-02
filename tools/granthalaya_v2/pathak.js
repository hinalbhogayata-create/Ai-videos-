(function(){var h=document.documentElement;function chk(){var on=!!document.querySelector('#app article.detail');if(on!==h.classList.contains('gx-rd'))h.classList.toggle('gx-rd',on)}
chk();new MutationObserver(chk).observe(document.body,{childList:true,subtree:true});addEventListener('hashchange',function(){setTimeout(chk,30)})})();
(function(){"use strict";
 function open(title,node){var R=document.getElementById("gxR");if(R)R.remove();R=document.createElement("div");R.id="gxR";
  var f=+(localStorage.getItem("gx-fs")||22);
  R.innerHTML='<div class="gr-h"><button type="button" data-a="x" aria-label="बन्द करें">✕</button><b></b><button type="button" data-a="-">अ−</button><button type="button" data-a="+">अ+</button></div><div class="gr-b"><div class="gr-t"></div></div>';
  R.querySelector("b").textContent=title;var t=R.querySelector(".gr-t");t.appendChild(node);t.style.setProperty("--gxf",f+"px");
  var dk=matchMedia("(prefers-color-scheme:dark)").matches;t.classList.add(dk?"mzdk":"mzlt");
  R.addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;var a=b.dataset.a;
   if(a==="x"){R.remove();document.documentElement.style.overflow="";history.state&&history.state.gxR&&history.back();return}
   f=Math.max(16,Math.min(36,f+(a==="+"?2:-2)));t.style.setProperty("--gxf",f+"px");try{localStorage.setItem("gx-fs",f)}catch(x){}});
  document.body.appendChild(R);document.documentElement.style.overflow="hidden";try{history.pushState({gxR:1},"")}catch(x){}}
 addEventListener("popstate",function(){var R=document.getElementById("gxR");if(R){R.remove();document.documentElement.style.overflow=""}});
 document.addEventListener("click",function(e){var b=e.target.closest("[data-mab]");if(!b)return;
  setTimeout(function(){var box=b.closest("details")||document;var p=box.querySelector(".mabt p.sh");if(!p||!p.textContent.trim())return;
   var c=p.cloneNode(true);c.removeAttribute("class");open(b.textContent.replace("★","").trim(),c);var m=box.querySelector(".mabt");if(m)m.hidden=true},60)});
})();
(function(){"use strict";
 var SEL=".shlok,p.sh,.dsv-t,.gr-t,.mabt p,blockquote,.verse";
 function targets(){var a=[].slice.call(document.querySelectorAll(SEL));
  [].forEach.call(document.querySelectorAll("span.mz"),function(s){var p=s.parentElement;if(p&&a.indexOf(p)<0&&!p.closest(SEL))a.push(p)});
  return a.filter(function(e){return e.offsetParent!==null&&!e.closest(".gx-skipfit")&&!e.querySelector(SEL)})}
 function lines(e){return e.querySelectorAll(":scope>span.vl,:scope>span.mz")}
 function inner(e){var c=getComputedStyle(e);return e.clientWidth-parseFloat(c.paddingLeft)-parseFloat(c.paddingRight)}
 function rw(n){var r=document.createRange();r.selectNodeContents(n);var b=r.getBoundingClientRect();return Math.ceil(b.width)}
 function meas(e){var L=lines(e);if(!L.length){var c=e.cloneNode(true);return e.scrollWidth-parseFloat(getComputedStyle(e).paddingLeft)-parseFloat(getComputedStyle(e).paddingRight)}var m=0;[].forEach.call(L,function(l){var x=rw(l);if(x>m)m=x});return m}
 function fit(e){var w=e.clientWidth;if(!w)return;if(e._gxw===w)return;e._gxw=w;
  e._gxf=0;e.style.setProperty("font-size","","important");e.classList.remove("gx-bal");e.classList.add("gx-nw");
  var sw=meas(e);w=inner(e);if(sw<=w+1){e._gxf=parseFloat(getComputedStyle(e).fontSize);e.classList.add("gx-fit");return}
  var fs=parseFloat(getComputedStyle(e).fontSize),min=Math.max(15,fs*0.66),n=fs*(w/sw)*0.95;
  if(n>=min){e.style.setProperty("font-size",n.toFixed(1)+"px","important");if(meas(e)>inner(e)+1)e.style.setProperty("font-size",(n*0.95).toFixed(1)+"px","important");e._gxf=parseFloat(e.style.fontSize);}
  else{e.style.setProperty("font-size","","important");e.classList.remove("gx-nw");e.classList.add("gx-bal")}}
 function uni(T){/* एक पेज-खंड में सब श्लोक एक ही आकार में */var G=new Map();T.forEach(function(e){if(!e.matches(".shlok,p.sh")||e.classList.contains("gx-bal"))return;var k=e.closest("article,section,main,ol")||document.body;(G.get(k)||G.set(k,[]).get(k)).push(e)});G.forEach(function(L){var m=1e9;L.forEach(function(e){var f=e._gxf||(e._gxf=parseFloat(e.style.fontSize||getComputedStyle(e).fontSize));if(f<m)m=f});L.forEach(function(e){e.style.setProperty("font-size",m.toFixed(1)+"px","important");e.classList.add("gx-nw")})})}
 function keep(e){/* गणना के बाद भी पंक्ति न टूटे */if(e.style.fontSize&&!e.classList.contains("gx-bal"))e.classList.add("gx-nw")}
 var t=0;function run(){clearTimeout(t);t=setTimeout(function(){var T=targets();T.forEach(function(e){try{fit(e)}catch(x){}keep(e)})},120)}
 function reset(){[].forEach.call(document.querySelectorAll(SEL+",*"),function(e){if(e._gxw)e._gxw=0});run()}
 addEventListener("load",run);addEventListener("resize",reset);addEventListener("orientationchange",function(){setTimeout(reset,300)});
 document.addEventListener("toggle",run,true);document.addEventListener("click",function(){setTimeout(run,80)},true);
 if(window.MutationObserver)new MutationObserver(run).observe(document.documentElement,{childList:true,subtree:true});
 if(document.fonts&&document.fonts.ready)document.fonts.ready.then(reset);run();
})();
