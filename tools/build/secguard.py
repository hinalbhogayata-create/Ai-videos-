"""सुरक्षा कवच (हर HTML पेज): दूसरी साइट पेज को फ़्रेम में छिपाकर न दिखा सके (clickjacking), रेफ़रर सीमित,
और पेज के बाहर फ़ॉर्म/लिंक-हेरफेर रोकने हेतु base-uri/form-action नीति। उपयोग: secguard.py <gh-pages dir> (idempotent)"""
import sys, subprocess, re
G = sys.argv[1]
SNIP = ('<!--sec--><meta name="referrer" content="strict-origin-when-cross-origin">'
        '<meta http-equiv="Content-Security-Policy" content="base-uri \'self\'; form-action \'self\' https://wa.me https://api.whatsapp.com; object-src \'none\'">'
        '<script>if(window.top!==window.self){try{window.top.location.replace(window.self.location.href)}catch(e){document.documentElement.style.display="none"}}</script><!--/sec-->')
files = subprocess.run(['git', 'ls-files', '*.html'], cwd=G, capture_output=True, text=True).stdout.split()
n = 0
for f in files:
    if f.startswith('google'): continue
    p = f'{G}/{f}'; s = open(p, encoding='utf-8').read()
    t = re.sub(r'<!--sec-->.*?<!--/sec-->', '', s, flags=re.S)
    m = re.search(r'<head[^>]*>', t, re.I)
    if not m: continue
    t = t[:m.end()] + SNIP + t[m.end():]
    if t != s: open(p, 'w', encoding='utf-8').write(t); n += 1
print('secguard', n, 'changed of', len(files))
