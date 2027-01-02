"""Traditional fonts + colour-coded mantras for every portal page (granthalaya/*, portal, kundli, muhurat, namkaran, yajman).
Fonts: Sanskrit mantras = Tiro Devanagari Sanskrit; Hindi = Noto Serif Devanagari; English = Lora; headings = Yatra One (Devanagari)
with Cormorant Garamond (Latin); Gujarati = Noto Serif Gujarati.
Colours (line by line): वैदिक मन्त्र (labelled वेदोक्त/वैदिक, or with svara marks, or Paraskara-tagged) · पौराणिक / श्लोक · क्रिया
(…समर्पयामि / …नमः lines) · हिन्दी निर्देश. Idempotent; run by au. Usage: typo.py <gh-pages worktree>"""
import os, re, sys, glob
G = sys.argv[1]
FONT = ('<link rel="stylesheet" id="tyF" href="https://fonts.googleapis.com/css2?family=Tiro+Devanagari+Sanskrit&family=Noto+Serif+Devanagari:wght@400;500;600;700'
        '&family=Yatra+One&family=Cormorant+Garamond:wght@600;700&family=Lora:wght@400;500;600;700&family=Noto+Serif+Gujarati:wght@400;600&display=swap">')
SA = ('.pg .box,.sh,.vsh,.mabt,p.sl,p.mt,p.vd,div.m,div.tr-m,blockquote p,.shloka,.dv,.mz-on')
CSS = ('<style id="tyCss">'
 ':root{--mzV:#a3141c;--mzP:#173f93;--mzK:#b35300;--mzH:#5d4838;--mzA0:#a3141c;--mzA1:#a86400}'
 '.mzdk{--mzV:#ff9a9a;--mzP:#a9c4ff;--mzK:#ffb870;--mzH:#d6c6b4;--mzA0:#ff9a9a;--mzA1:#ffd27a}.mzlt{--mzV:#a3141c;--mzP:#173f93;--mzK:#b35300;--mzH:#5d4838;--mzA0:#a3141c;--mzA1:#a86400}'
 'html.dark,.dark{--mzV:#ff9a9a;--mzP:#a9c4ff;--mzK:#ffb870;--mzH:#d6c6b4;--mzA0:#ff9a9a;--mzA1:#ffd27a}'
 'body,body :where(p,li,div,span,a,button,input,select,textarea,label,small,b,strong,em,td,th,summary,dd,dt,figcaption){font-family:"Lora","Noto Serif Devanagari","Noto Serif Gujarati",Georgia,serif!important}'
 'body :where(h1,h2,h3,h4,h5,.dtitle,.gkn){font-family:"Cormorant Garamond","Yatra One","Noto Serif Gujarati",serif!important;font-weight:700}'
 + SA.replace(',', ' ,').replace(' ,', ',') + ',' + ','.join(s + ' *' for s in SA.split(',')) +
 '{font-family:"Tiro Devanagari Sanskrit","Noto Serif Devanagari",serif!important}'
 '.mzA0,.mzA0 *{color:var(--mzA0)!important}.mzA1,.mzA1 *{color:var(--mzA1)!important}.mz{display:block}.mz-g{height:.6em;overflow:hidden}.mz-v{color:var(--mzV)}.mz-p{color:var(--mzP)}.mz-k{color:var(--mzK);font-weight:600}'
 'body .mz-h,body .mz-h *{color:var(--mzH);font-family:"Lora","Noto Serif Devanagari","Noto Serif Gujarati",serif!important;font-size:.9em}'
 '.lb.mzl-v{background:color-mix(in srgb,var(--mzV) 13%,transparent)!important;color:var(--mzV)!important}'
 '.lb.mzl-p{background:color-mix(in srgb,var(--mzP) 13%,transparent)!important;color:var(--mzP)!important}'
 '.mzleg{display:flex;flex-wrap:wrap;gap:6px 12px;align-items:center;margin:8px 0;padding:6px 10px;border-radius:12px;font:500 13px/1.4 "Noto Serif Devanagari",serif;'
 'background:color-mix(in srgb,var(--mzH) 7%,transparent);color:var(--mzH)}.mzleg i{font-style:normal;font-weight:700}'
 '.mzleg i:before{content:"";display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:4px;background:currentColor;vertical-align:0}'
 '</style>')
JS = r'''<script id="tyDk">/* हल्के मन्त्र-रंग केवल वहीं जहाँ पीछे सचमुच गहरा रंग हो (फ़ोन Dark Mode में हो पर पेज क्रीम हो तो गहरे रंग ही रहें) */
(function(){function bg(e){for(;e&&e.nodeType===1;e=e.parentElement){var c=getComputedStyle(e).backgroundColor,m=c.match(/[\d.]+/g);if(m&&(m.length<4||+m[3]>.5))return m}return[255,255,255]}
function lum(m){return(.299*m[0]+.587*m[1]+.114*m[2])/255}
function run(){document.querySelectorAll('.mz,.mzleg,.lb.mzl-v,.lb.mzl-p').forEach(function(e){var p=e.parentElement||e;var d=lum(bg(p))<.45;if(p.classList.contains('mzdk')!==d)p.classList.toggle('mzdk',d);if(p.classList.contains('mzlt')===d)p.classList.toggle('mzlt',!d)})}
var t;function q(){clearTimeout(t);t=setTimeout(run,120)}
if(document.readyState!=='loading')q();else document.addEventListener('DOMContentLoaded',q);addEventListener('load',q);
try{matchMedia('(prefers-color-scheme: dark)').addEventListener('change',q)}catch(e){}
new MutationObserver(q).observe(document.documentElement,{childList:true,subtree:true,attributes:true,attributeFilter:['class','data-theme']})})();</script>'''+'''<script id="tyJs">(function(){
var SEL="''' + SA.replace('.mz-on', '.mz-on') + r'''";
var SV=/[\u0951\u0952\u1CDA\u1CD0-\u1CF9]/,HI=/(^|\s)(है|हैं|के|की|का|में|से|करें|और|पर|को|लिए|यह|जो|तथा|बाद|पहले|हाथ|जल|फिर|लें|दें|रखें|करना|किया)(?=\s|[।,.;:]|$)|[A-Za-z]{3,}|[\u0A80-\u0AFF]/;
var KR=/(समर्पयामि|पूजयामि|आवाहयामि|ध्यायामि|दर्शयामि|आघ्रापयामि|निवेदयामि|धारयामि|स्थापयामि|तर्पयामि|नमस्करोमि|प्रार्थयामि|कल्पयामि|अर्पयामि|अलङ्करोमि|प्रदक्षिणं|विनियोगः|करिष्ये)/;
function NMf(x){var g=x.replace(/\([^)]*\)/g,'').split(/[।॥|]+/).map(function(z){return z.replace(/[\d०-९]+/g,'').trim()}).filter(Boolean);return g.length>0&&g.every(function(z){return /^(ॐ\s+)?(\S+\s+){0,3}(नमः|नमो नमः)$/.test(z)})}
var INL=/^(SPAN|B|I|EM|STRONG|SMALL|SUP|SUB|U|BR|A|MARK)$/,leg=false;
function txt(h){var d=document.createElement('div');d.innerHTML=h;return d.textContent}
function cls(t,mode){var s=t.replace(/\s+/g,' ').trim();if(!s)return '';
 if(HI.test(s)&&!/[॥]/.test(s.slice(-3)))return 'h';
 if(SV.test(s))return 'v';
 if(KR.test(s)||NMf(s))return 'k';
 return mode||'p'}
function mlab(t){return /वेद|वैदिक|श्रुति|सूक्त/.test(t)?'v':/पुराण|पौराणिक|स्मृति|तन्त्र|आगम/.test(t)?'p':''}
function bal(h){var o=(h.match(/<(span|b|i|em|strong|small|a|u|mark)\b/gi)||[]).length,c=(h.match(/<\/(span|b|i|em|strong|small|a|u|mark)>/gi)||[]).length;return o===c}
function one(el){if(el.dataset.mz)return;el.dataset.mz=1;
 for(var i=0;i<el.children.length;i++)if(!INL.test(el.children[i].tagName))return;
 var li=el.closest('li'),mode=(li&&li.querySelector(':scope>.st.p'))?'v':'';
 var tk=el.innerHTML.replace(/<small\b/gi,'\u0001<small').split(/(<br\s*\/?>|\n|\u0001)/i),L=[],out=[],ok=true;
 for(var j=0;j<tk.length;j+=2){L.push([tk[j],(tk[j+1]||'').replace('\u0001','')]);if(!bal(tk[j]))ok=false}
 if(!ok||L.length<2){var c=cls(el.textContent,mode);if(c)el.classList.add('mz-'+c);return}
 L.forEach(function(x){var h=x[0],sp=x[1];
  var m=h.match(/<span class="lb">([^<]*)<\/span>/);if(m){var lm=mlab(m[1]);mode=lm;if(lm)h=h.replace('<span class="lb">','<span class="lb mzl-'+lm+'">');
   var rest=txt(h.replace(/<span class="lb[^"]*">[^<]*<\/span>/,''));out.push('<span class="mz mz-'+(rest.trim()?cls(rest,mode):'g')+'">'+h+sp+'</span>');return}
  var t=txt(h);if(!t.trim()){if(sp||h)out.push('<span class="mz mz-g">'+h+sp+'</span>');mode='';return}
  out.push('<span class="mz mz-'+cls(t,mode)+'">'+h+sp+'</span>')});
 // लम्बे स्तोत्र / सूक्त / सहस्रनाम / पुष्पाञ्जलि: हर मन्त्र (॥ तक) बारी-बारी दो रंगों में
 var vc=0,k2=0;out.forEach(function(h){var m=h.match(/^<span class="mz mz-([a-z])">/);if(m&&m[1]!=='h'&&m[1]!=='g'&&/॥\s*[\d०-९.]*\s*॥?\s*$/.test(txt(h).trim()))vc++});
 if(vc>=3){out=out.map(function(h){var m=h.match(/^<span class="mz mz-([a-z])">/);if(!m)return h;var c=m[1],t=txt(h).trim();
   if(c==='g'||c==='h')return h;var r=h.replace('<span class="mz mz-'+c+'">','<span class="mz mz-'+c+' mzA'+(k2%2)+'">');
   if(/॥\s*[\d०-९.]*\s*॥?\s*$/.test(t))k2++;return r});el.classList.add('mzAlt')}
 el.innerHTML=out.join('');
 if(!leg&&!document.querySelector('.mzleg')){leg=true;var L=document.createElement('div');L.className='mzleg';L.innerHTML='रंग-संकेत: <i style="color:var(--mzV)">वैदिक मन्त्र</i><i style="color:var(--mzP)">पौराणिक / श्लोक</i><i style="color:var(--mzK)">क्रिया · समर्पयामि</i><i style="color:var(--mzH)">निर्देश</i><span>· लम्बे स्तोत्र-सूक्त में हर मन्त्र बारी-बारी <i style="color:var(--mzA0)">लाल</i> / <i style="color:var(--mzA1)">केसरिया</i></span>';
  var a=el.closest('li,section,article,.card,.step')||el;a.parentNode.insertBefore(L,a)}}
// एक-एक श्लोक अलग ब्लॉक में हो (सहस्रनाम, पुष्पाञ्जलि आदि): लगातार ३+ श्लोक-ब्लॉक बारी-बारी दो रंगों में
var VE=/॥\s*[\d०-९.]*\s*॥?\s*$/;
function isM(e){if(!e.matches||!e.matches(SEL)||e.classList.contains('mzAlt')||e.closest('.mzAlt'))return false;if(/(^| )mz-h( |$)/.test(e.className))return false;
 var t=e.textContent.trim();if(!/[\u0900-\u097F]/.test(t)||!/[।॥]/.test(t))return false;var sp=e.querySelectorAll(':scope>.mz');if(sp.length&&![].some.call(sp,function(x){return !/mz-[hg]/.test(x.className)}))return false;return true}
function paint(e,k){var sp=e.querySelectorAll(':scope>.mz');if(sp.length)sp.forEach(function(x){if(!/mz-[hg]/.test(x.className)){x.classList.remove('mzA0','mzA1');x.classList.add('mzA'+k)}});else{e.classList.remove('mzA0','mzA1');e.classList.add('mzA'+k)}}
function sib(){var seen=new Set();document.querySelectorAll(SEL).forEach(function(e){var P=e.parentElement;if(!P||seen.has(P))return;seen.add(P);
 var run=[];function flush(){if(run.length>=3)run.forEach(function(x,i){paint(x,i%2)});run=[]}
 [].forEach.call(P.children,function(c){if(/^H[1-6]$/.test(c.tagName)||c.querySelector&&c.querySelector('h1,h2,h3,h4')){flush();return}if(isM(c))run.push(c)});flush()})}
function all(r){(r||document).querySelectorAll(SEL).forEach(one);sib()}
var q=0;function sch(){if(q)return;q=setTimeout(function(){q=0;all()},60)}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',function(){all();new MutationObserver(sch).observe(document.body,{childList:true,subtree:true})});
else{all();new MutationObserver(sch).observe(document.body,{childList:true,subtree:true})}
})();</script>'''
files = glob.glob(f'{G}/granthalaya/**/index.html', recursive=True) + [f'{G}/{x}' for x in ('portal.html', 'kundli/index.html', 'muhurat/index.html', 'namkaran/index.html', 'yajman/index.html')]
n = 0
for f in files:
    if not os.path.exists(f) or '/nirnay-sindhu/' in f:
        continue
    s = open(f, encoding='utf-8').read()
    s = re.sub(r'<link rel="stylesheet" id="tyF"[^>]*>', '', s)
    s = re.sub(r'<style id="tyCss">.*?</style>', '', s, flags=re.S)
    s = re.sub(r'<script id="tyJs">.*?</script>', '', s, flags=re.S)
    s = re.sub(r'<script id="tyDk">.*?</script>', '', s, flags=re.S)
    s = s.replace('</head>', FONT + CSS + '</head>', 1)
    i = s.rfind('</body>')
    s = s[:i] + JS + s[i:] if i > 0 else s + JS
    open(f, 'w', encoding='utf-8').write(s); n += 1
print('typo ->', n)
