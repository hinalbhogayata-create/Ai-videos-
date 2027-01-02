(function(){var h=document.documentElement;function chk(){var on=!!document.querySelector('#app article.detail');if(on!==h.classList.contains('gx-rd'))h.classList.toggle('gx-rd',on)}
chk();new MutationObserver(chk).observe(document.body,{childList:true,subtree:true});addEventListener('hashchange',function(){setTimeout(chk,30)})})();
