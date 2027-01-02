"""ग्रंथालय पाठक-मोड परत सभी ग्रंथ पृष्ठों में: python3 apply.py <site>"""
import sys, os, re, glob
D = os.path.dirname(os.path.abspath(__file__))
blk = '<!--gxp--><style id="gxpCss">' + open(f'{D}/pathak.css', encoding='utf-8').read() + '</style><script id="gxpJs">' + open(f'{D}/pathak.js', encoding='utf-8').read() + '</script><!--/gxp-->'
n = 0
for p in glob.glob(os.path.join(sys.argv[1], 'granthalaya', '*', 'index.html')):
    s = open(p, encoding='utf-8').read()
    t = re.sub(r'<!--gxp-->.*?<!--/gxp-->', '', s, flags=re.S)
    if '</body>' not in t: continue
    t = t.replace('</body>', blk + '</body>', 1)
    if t != s: open(p, 'w', encoding='utf-8').write(t); n += 1
print('pathak', n)
# मुख्य पृष्ठ
p = os.path.join(sys.argv[1], 'granthalaya', 'index.html')
s = open(p, encoding='utf-8').read()
s = re.sub(r'<!--gxl-->.*?<!--/gxl-->', '', s, flags=re.S)
s = s.replace('</body>', '<!--gxl--><style id="gxlCss">' + open(f'{D}/lib.css', encoding='utf-8').read() + '</style><script id="gxlJs">' + open(f'{D}/lib.js', encoding='utf-8').read() + '</script><!--/gxl-->' + '</body>', 1)
open(p, 'w', encoding='utf-8').write(s); print('lib ok')
