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
