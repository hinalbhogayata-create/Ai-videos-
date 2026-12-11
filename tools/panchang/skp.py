#!/usr/bin/env python3
"""Sankalp-panchang widget (UK / India toggle, live by time). Returns the HTML block
wrapped in <!--skp--> ... <!--/skp-->. import skp; skp.block(auto_dark=False)"""
import os
PK = open(os.path.join(os.path.dirname(__file__), 'pk.js'), encoding='utf-8').read()

CSS = r'''<style id="skpCss">
.skw{--sk-bg:#fffdf7;--sk-ink:#2b1d12;--sk-mute:#7a6650;--sk-saf:#c2570c;--sk-line:#e3cfa9;--sk-p:#7a2a8c;--sk-b:#2a4bb5;max-width:760px;margin:18px auto;font-family:'Noto Serif Devanagari',serif;color:var(--sk-ink);text-align:left}
@media (prefers-color-scheme:dark){.skw.auto{--sk-bg:#261b12;--sk-ink:#f3e6d2;--sk-mute:#b9a589;--sk-saf:#f0914a;--sk-line:#5a4428;--sk-p:#d79be6;--sk-b:#8fa8ff}}
.skw .sk-tg{display:flex;justify-content:center;margin:0 0 10px}
.skw .sk-tg div{display:inline-grid;grid-template-columns:1fr 1fr;padding:3px;border-radius:999px;background:rgba(0,0,0,.06);border:1px solid var(--sk-line)}
.skw .sk-tg button{all:unset;cursor:pointer;padding:7px 18px;border-radius:999px;font:600 14px/1.3 Mukta,system-ui,sans-serif;color:var(--sk-mute);text-align:center;-webkit-tap-highlight-color:transparent}
.skw .sk-tg button[aria-pressed=true]{background:var(--sk-saf);color:#fff}
.skw .sk-c{background:var(--sk-bg);border:2px solid var(--sk-line);border-radius:12px;padding:18px 18px 16px;box-shadow:0 2px 10px rgba(80,40,0,.06)}
.skw .sk-t{text-align:center;color:var(--sk-saf);font-weight:700;font-size:1.12em;line-height:1.5}
.skw .sk-d{text-align:center;color:var(--sk-saf);font-weight:600;font-size:1.05em;line-height:1.5}.skw .sk-d b{color:var(--sk-ink)}
.skw .sk-v{text-align:center;color:var(--sk-mute);font-size:.92em;margin-bottom:6px}
.skw .sk-s{font-size:1.05em;line-height:2}
.skw .p{color:var(--sk-p)}.skw .b{color:var(--sk-b)}.skw .o{color:var(--sk-saf)}
.skw hr{border:0;border-top:1px dashed var(--sk-line);margin:14px 0 8px}
.skw .sk-f{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:12px}
.skw .sk-f small{flex:1 1 100%;color:var(--sk-mute);font:500 12.5px/1.5 Mukta,system-ui,sans-serif;text-align:center}
.skw .sk-f button{all:unset;cursor:pointer;flex:1;text-align:center;padding:8px 10px;border-radius:10px;border:1px solid var(--sk-line);font:600 13.5px/1.3 Mukta,system-ui,sans-serif;color:var(--sk-saf)}
@media print{.skw .sk-tg,.skw .sk-f button{display:none}}
</style>'''

JS = r'''<script>
if(!window.PK)%s
(function(){
var P=window.PK,LOC={uk:{tz:'Europe/London',lat:51.5072,lon:-0.1276,t:'UK समय के अनुसार',n:'UK'},in:{tz:'Asia/Kolkata',lat:23.1765,lon:75.7885,t:'भारत (IST) समय के अनुसार',n:'भारत'}};
function civ(ms,tz){var o={};new Intl.DateTimeFormat('en-GB',{timeZone:tz,hourCycle:'h23',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit'}).formatToParts(new Date(ms)).forEach(function(p){o[p.type]=p.value});return o}
function dv(s){return String(s).replace(/[0-9]/g,function(d){return '०१२३४५६७८९'[d]})}
function cur(){try{return localStorage.getItem('skp_loc')==='in'?'in':'uk'}catch(e){return 'uk'}}
function build(w){var k=cur(),L=LOC[k],now=Date.now(),o=civ(now,L.tz),cv={y:+o.year,m:+o.month,d:+o.day};
 var c=P.compute(now,cv,L.lat,L.lon),bb=function(s){return '<span class="b">'+s+'</span>'};
 var pk=c.paksha?'कृष्ण':'शुक्ल',kar=c.kar1+' परं '+c.kar2,mA=(c.adhik?'अधिक ':'')+c.masa,mP=(c.adhik?'अधिक ':'')+c.pmasa;
 var tail=function(m){return ' '+c.ayana+' '+c.ritu+'-'+bb('ऋतौ')+', '+m+'-'+bb('मासे')+', '+pk+'-'+bb('पक्षे')+', '+c.tithiLoc+' - '+bb('तिथौ')+', '+c.vaar+' -'+bb('वासरे')+' '+c.naks+' - '+bb('नक्षत्रे')+', '+c.yoga+' -'+bb('योगे')+', '+kar+' – '+bb('करणे')+' – <span class="o">सुमुहूर्ते</span> '+c.moonR+' -'+bb('राशिस्थिते चन्द्रे')+', '+c.sunR+'–'+bb('राशिस्थिते सूर्ये')+', '+c.jupR+'–'+bb('राशिस्थिते देवगुरौ')};
 var sw=P.sakaWords(c.saka);
 var hA=sw+' श्री शालिवाहन-शके अस्मिन्वर्तमाने <span class="p">'+c.sakaName+'नाम</span> संवत्सरे, <span class="p">'+P.vikWords(c.vikG)+' विक्रमाब्धे '+c.vikName+'नाम संवत्सरे,</span>'+tail(mA);
 var hP=sw+' श्री शालिवाहन-शके अस्मिन्वर्तमाने <span class="p">'+c.sakaName+'नाम संवत्सरे</span>,'+tail(mP);
 w._t={a:hA.replace(/<[^>]+>/g,''),p:hP.replace(/<[^>]+>/g,'')};
 w.querySelectorAll('.sk-tg button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.l===k)});
 w.querySelector('.sk-c').innerHTML='<div class="sk-t">'+L.t+' पञ्चाङ्ग (अमान्त)</div><div class="sk-d">'+o.day+'-'+o.month+'-'+o.year+' '+mA+', '+pk+', '+c.tithi+', <b>'+c.vaarN+'</b></div><div class="sk-v">गुजराती संवत '+dv(c.vikG)+'</div><div class="sk-s">'+hA+'</div><hr><div class="sk-t" style="font-size:1.02em">पञ्चाङ्ग (पूर्णिमान्त)</div><div class="sk-s">'+hP+'</div>';
 w.querySelector('.sk-f small').textContent='अभी '+o.hour+':'+o.minute+' ('+L.n+' समय) के अनुसार · समय के साथ तिथि, नक्षत्र, राशि अपने-आप बदलते हैं';
}
function all(){document.querySelectorAll('.skw').forEach(function(w){try{build(w)}catch(e){}})}
document.querySelectorAll('.skw').forEach(function(w){if(w.dataset.on)return;w.dataset.on=1;
 w.querySelectorAll('.sk-tg button').forEach(function(b){b.onclick=function(){try{localStorage.setItem('skp_loc',b.dataset.l)}catch(e){}all()}});
 w.querySelectorAll('.sk-f button').forEach(function(b){b.onclick=function(){var s=w._t[b.dataset.k],l=b.textContent;var ok=function(){b.textContent='✓ कॉपी हो गया';setTimeout(function(){b.textContent=l},1600)};(navigator.clipboard?navigator.clipboard.writeText(s):Promise.reject()).then(ok,function(){prompt('कॉपी करें',s)})}})});
all();setInterval(all,60000);
document.addEventListener('visibilitychange',function(){if(!document.hidden)all()});
addEventListener('pageshow',function(e){if(e.persisted)all()});
})();
</script>''' % PK.strip()

def widget(auto_dark=False, title=''):
    h = f'<div class="skw{" auto" if auto_dark else ""}">'
    if title: h += f'<div class="sk-t" style="margin-bottom:8px">{title}</div>'
    h += ('<div class="sk-tg"><div role="group" aria-label="देश"><button type="button" data-l="uk">🇬🇧 UK</button>'
          '<button type="button" data-l="in">🇮🇳 India</button></div></div><div class="sk-c" aria-live="polite"></div>'
          '<div class="sk-f"><small></small><button type="button" data-k="a">कॉपी (अमान्त)</button>'
          '<button type="button" data-k="p">कॉपी (पूर्णिमान्त)</button></div></div>')
    return h

def block(auto_dark=False, title='', css=True, js=True):
    return '<!--skp-->' + (CSS if css else '') + widget(auto_dark, title) + (JS if js else '') + '<!--/skp-->'
