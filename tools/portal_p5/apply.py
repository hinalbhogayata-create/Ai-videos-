"""पंडित पोर्टल p5 परत लगाएँ: python3 apply.py <site>"""
import sys, os, re
D = os.path.dirname(os.path.abspath(__file__)); p = os.path.join(sys.argv[1], 'portal.html')
s = open(p, encoding='utf-8').read()
blk = '<!--p5--><style id="p5css">' + open(os.path.join(D, 'p5.css'), encoding='utf-8').read() + '</style><script id="p5js">' + open(os.path.join(D, 'p5.js'), encoding='utf-8').read() + '</script><!--/p5-->'
s = re.sub(r'<!--p5-->.*?<!--/p5-->', '', s, flags=re.S)
s = s.replace('</body>', blk + '\n</body>', 1)
open(p, 'w', encoding='utf-8').write(s); print('ok', len(s))
