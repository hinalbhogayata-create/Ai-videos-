(function(){"use strict";
var PAL=[["#5c0f0f","#a32a14"],["#1e3a8a","#2563eb"],["#14532d","#16a34a"],["#581c87","#9333ea"],["#713f12","#ca8a04"],["#831843","#db2777"],["#134e4a","#0d9488"]];
function txt(e){return e?e.textContent.replace(/\s+/g," ").trim():""}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
function build(){
 var lib=document.getElementById("lib");if(!lib||document.getElementById("gx"))return;
 var cats=[],books=[];
 lib.querySelectorAll(":scope>details.fold").forEach(function(f,ci){var cn=txt(f.querySelector(":scope>summary .ft b"));cats.push(cn);
  f.querySelectorAll("a.bk").forEach(function(a){var sub=a.closest("details.sub"),sb=sub?txt(sub.querySelector(":scope>summary .ft b")):"";var tl=a.querySelector(":scope>span:not(.i)");
   var ic=a.querySelector(".i");var icH=ic?(ic.querySelector("b")?'<span>'+esc(txt(ic.querySelector("span")))+'</span>'+esc(txt(ic.querySelector("b"))):esc(txt(ic))):"ॐ";
   var tags=[].map.call(a.querySelectorAll(".tg"),txt).filter(function(t){return t&&t!=="ऐप"&&t!=="ऑफ़लाइन"});
   books.push({h:a.getAttribute("href"),t:txt(tl&&tl.querySelector("b")),d:txt(tl&&tl.querySelector("small")),c:ci,s:sb,ic:icH,tags:tags,k:(txt(a)+" "+cn+" "+sb).toLowerCase()})})});
 var apps=[].map.call(document.querySelectorAll(".svf a.tool"),function(a){return{h:a.getAttribute("href"),e:txt(a.querySelector("em")),t:txt(a.querySelector("b"))}});
 var R=[];try{R=JSON.parse(localStorage.getItem("gx-recent")||"[]")}catch(e){}
 var SV='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>';
 var g=document.createElement("section");g.id="gx";
 g.innerHTML='<div class="gx-s"><label class="gx-in">'+SV+'<input id="gxq" type="search" placeholder="ग्रंथ, देवता, पूजा, स्तोत्र खोजें…" autocomplete="off"><button type="button" aria-label="साफ़">✕</button></label>'+
  '<div class="gx-ch"><button type="button" class="on" data-c="-1">सभी ग्रंथ</button>'+cats.map(function(c,i){return '<button type="button" data-c="'+i+'">'+esc(c)+'</button>'}).join("")+'</div></div>'+
  (R.length?'<div class="gx-rw"><h3 class="gx-h">हाल में पढ़े</h3><div class="gx-rec">'+R.map(function(r){return '<a href="'+esc(r.h)+'"><small>फिर से पढ़ें</small>'+esc(r.t)+'</a>'}).join("")+'</div></div>':"")+
  '<div class="gx-aw"><h3 class="gx-h">आचार्यों के ऐप</h3><div class="gx-apps">'+apps.map(function(a){return '<a href="'+esc(a.h)+'"><em>'+esc(a.e)+'</em>'+esc(a.t)+'</a>'}).join("")+'</div></div>'+
  '<h3 class="gx-h" id="gxT">सभी ग्रंथ <small id="gxN"></small></h3><div class="gx-list" id="gxL"></div>';
 var ban=document.querySelector(".gban");(ban&&ban.parentNode?ban:lib).insertAdjacentElement("afterend",g);
 var q=g.querySelector("#gxq"),L=g.querySelector("#gxL"),cur=-1;
 var COV={"shiv-puran/":1,"subhashit-ratna-bhandagar/":1};
function card(b){var p=PAL[b.c%PAL.length],cv=COV[b.h];return '<a class="gx-b" href="'+esc(b.h)+'"><span class="gx-cv'+(cv?' gx-img':'')+'" style="--c1:'+p[0]+';--c2:'+p[1]+(cv?';background-image:url('+esc(b.h)+'cover.webp)':'')+'">'+(cv?'':b.ic)+'</span><span class="gx-t"><b>'+esc(b.t)+'</b><small>'+esc(b.d)+'</small>'+(b.s?'<i>'+esc(b.s)+'</i>':"")+b.tags.map(function(t){return '<i>'+esc(t)+'</i>'}).join("")+'</span><span class="gx-ar">›</span></a>'}
 function draw(){var s=q.value.trim().toLowerCase();q.parentNode.classList.toggle("has",!!s);
  var list=books.filter(function(b){return(cur<0||b.c===cur)&&(!s||s.split(/\s+/).every(function(w){return b.k.indexOf(w)>=0}))});
  L.innerHTML=list.length?list.map(card).join(""):'<p class="gx-no">कोई ग्रंथ नहीं मिला — दूसरा शब्द लिखें</p>';
  g.querySelector("#gxT").firstChild.nodeValue=(s?"खोज परिणाम ":(cur<0?"सभी ग्रंथ ":cats[cur]+" "));
  g.querySelector("#gxN").textContent=list.length+" ग्रंथ";
  var aw=g.querySelector(".gx-aw"),rw=g.querySelector(".gx-rw");if(aw)aw.hidden=!!s||cur>=0;if(rw)rw.hidden=!!s||cur>=0}
 q.addEventListener("input",draw);
 g.querySelector(".gx-in button").onclick=function(){q.value="";draw();q.focus()};
 g.querySelector(".gx-ch").addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;cur=+b.dataset.c;g.querySelectorAll(".gx-ch button").forEach(function(x){x.classList.toggle("on",x===b)});draw()});
 g.addEventListener("click",function(e){var a=e.target.closest("a.gx-b");if(!a)return;var t=a.querySelector(".gx-t b").textContent,h=a.getAttribute("href");R=[{h:h,t:t}].concat(R.filter(function(r){return r.h!==h})).slice(0,6);try{localStorage.setItem("gx-recent",JSON.stringify(R))}catch(x){}});
 draw();}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",build);else build();
})();
