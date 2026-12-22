#!/usr/bin/env python3
"""वैदिक विवाह पद्धति: अंग्रेज़ी + गुजराती उच्चारण (.wl > .w) — लेआउट जैसा था वैसा, केवल हर वाक्य अलग रंग में
(भूरा → नीला → हरा), ताकि कहाँ रुकना है और नया वाक्य कहाँ से शुरू होता है, दिखे। साथ में गोत्र-फ़ॉर्म का लिंक।
Idempotent. Usage: pause.py <gh-pages worktree>"""
import re, sys
P = sys.argv[1] + '/granthalaya/vivah-paddhati/index.html'
s = open(P, encoding='utf-8').read()
s = re.sub(r'<style id="vpz">.*?</style>|<script id="vpzj">.*?</script>', '', s, flags=re.S)
CSS = '''<style id="vpz">
.wl .w.s1 .en{color:#0f4c9a!important}.wl .w.s1 .gu{color:#2a6fc0!important}
.wl .w.s2 .en{color:#0b6b3a!important}.wl .w.s2 .gu{color:#2c8a55!important}
.wl .w.s0 .en{color:#2b1a12!important}.wl .w.s0 .gu{color:#9a3a0a!important}
.vpzl{margin:8px 0 12px;padding:8px 12px;border-radius:12px;background:#fff6e2;border:1px solid #ecd2a2;font:600 14px/1.6 "Hind Vadodara",system-ui,sans-serif;color:#4a2e05}
.vpzl i{font-style:normal;padding:0 6px;border-radius:6px}
</style>'''
JS = r'''<script id="vpzj">(function(){
var ST=/[.!?]["'”’)]*$/;
function run(){document.querySelectorAll('.wl:not([data-pz])').forEach(function(wl){wl.setAttribute('data-pz','1');var k=0;
 wl.querySelectorAll('.w').forEach(function(w){var en=w.querySelector('.en');if(!en)return;w.classList.add('s'+(k%3));if(ST.test(en.textContent.trim()))k++})})}
function legend(){document.querySelectorAll('.pg').forEach(function(pg){if(pg.querySelector('.vpzl')||!pg.querySelector('.wl'))return;var d=document.createElement('div');d.className='vpzl';
 d.innerHTML='🗣️ बोलते समय: हर वाक्य अलग रंग में है — <i style="color:#2b1a12;background:#f6ead2">भूरा</i> → <i style="color:#0f4c9a;background:#e4eefb">नीला</i> → <i style="color:#0b6b3a;background:#e3f4e8">हरा</i>. रंग बदले, वहाँ रुकें और फिर नया वाक्य बोलें।';
 var f=pg.querySelector('h2');f?f.after(d):pg.prepend(d)})}
function go(){run();legend()}
if(document.readyState!=='loading')go();else document.addEventListener('DOMContentLoaded',go);
new MutationObserver(function(){clearTimeout(window.__vpz);window.__vpz=setTimeout(go,60)}).observe(document.documentElement,{childList:true,subtree:true});
})();</script>'''
s = re.sub(r'<div class="vgf">.*?</div><!--/vgf-->', '', s, flags=re.S)
H = '<b>वर-कन्या गोत्रोच्चार</b></span></p>'
assert s.count(H) == 1
s = s.replace(H, H + '<div class="vgf" style="margin:10px 0 14px;padding:12px 14px;border-radius:14px;background:#eef8f0;border:1.5px solid #8cc9a0;font:600 15px/1.5 \'Hind Vadodara\',system-ui,sans-serif;color:#0b4a2a">📜 दोनों पक्षों के गोत्र, प्रवर व तीन पीढ़ियों के नाम पहले से मँगवाएँ — <a href="../../yajman/?f=gotra" target="_blank" rel="noopener" style="display:inline-block;margin-top:6px;padding:8px 14px;border-radius:30px;background:#128c4a;color:#fff;text-decoration:none">गोत्र विवरण फ़ॉर्म खोलें / यजमान को भेजें ›</a><br><small style="font-weight:500">यजमान फ़ॉर्म भरकर WhatsApp पर भेज सकते हैं या स्वयं PDF बना सकते हैं; उसमें गोत्रोच्चार नाम भरकर तैयार मिलेगा।</small></div><!--/vgf-->', 1)
s = s.replace('</head>', CSS + '</head>', 1).replace('</body>', JS + '</body>', 1)
open(P, 'w', encoding='utf-8').write(s)
print('vivah pause ok')
