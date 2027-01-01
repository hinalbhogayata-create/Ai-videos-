"""ग्रंथ-ताला: पासवर्ड वाले पन्नों और उनकी डेटा-फ़ाइलों को AES-GCM से कूट-बद्ध करता है।
उपयोग:
  lock.py wrap <pw-file> <mk-file> <wrap.json>   एक बार: पासवर्ड से मास्टर-कुंजी लपेटना (pw-file गुप्त, repo में नहीं)
  lock.py enc  <dir> <mk-file> <wrap.json>       प्रकाशन-प्रति (<dir>) को ताले में बंद करना
मास्टर-कुंजी (mk-file) कभी सार्वजनिक repo में नहीं जाती। wrap.json सार्वजनिक रह सकती है।"""
import sys, os, json, base64, hashlib, re
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
ITER = 310000
b64 = lambda b: base64.b64encode(b).decode()

def wrap(pwf, mkf, wf):
    pw = open(pwf, encoding='utf-8').read().strip()
    if os.path.exists(mkf): mk = open(mkf, 'rb').read()
    else:
        mk = os.urandom(32); os.makedirs(os.path.dirname(mkf) or '.', exist_ok=True)
        open(mkf, 'wb').write(mk); os.chmod(mkf, 0o600)
    salt, iv = os.urandom(16), os.urandom(12)
    kek = hashlib.pbkdf2_hmac('sha256', pw.encode(), salt, ITER, 32)
    json.dump({'s': b64(salt), 'i': ITER, 'v': b64(iv), 'c': b64(AESGCM(kek).encrypt(iv, mk, None))}, open(wf, 'w'))
    print('wrapped')

def seal(mk, data):
    iv = os.urandom(12); return b'NK1' + iv + AESGCM(mk).encrypt(iv, data, None)

STUB = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stub.html'), encoding='utf-8').read()

def enc(d, mkf, wf):
    mk = open(mkf, 'rb').read(); W = open(wf).read().strip()
    # 1) डेटा-फ़ाइलें (पहले, ताकि सूची बने)
    data = []
    for root, _, fs in os.walk(d):
        for f in fs:
            p = os.path.join(root, f); rel = os.path.relpath(p, d).replace(os.sep, '/')
            if (rel.startswith('granthalaya/nirnay-sindhu/data/') and f.endswith('.json')) or \
               (rel.startswith('kundli/js/') and f.endswith('.js') and '/vendor/' not in rel):
                b = open(p, 'rb').read()
                if not b.startswith(b'NK1'): open(p, 'wb').write(seal(mk, b))
                data.append('/' + rel)
    # 2) पन्ने
    n = 0
    for root, _, fs in os.walk(d):
        for f in fs:
            if not f.endswith('.html'): continue
            p = os.path.join(root, f); rel = os.path.relpath(p, d).replace(os.sep, '/')
            if rel == 'portal.html': continue          # पोर्टल की सूची पहले से कूट-बद्ध है
            s = open(p, encoding='utf-8').read()
            if 'niyati-acharya' not in s or 'data-nk-stub' in s: continue
            t = re.search(r'<title>(.*?)</title>', s, re.S)
            title = t.group(1).strip() if t else 'Niyati'
            blob = b64(seal(mk, s.encode('utf-8')))
            out = STUB.replace('%TITLE%', title).replace('%WRAP%', W).replace('%DATA%', json.dumps(data)).replace('%BLOB%', blob)
            open(p, 'w', encoding='utf-8').write(out); n += 1
    print(f'lock: pages {n} · data {len(data)}')

if __name__ == '__main__':
    {'wrap': wrap, 'enc': enc}[sys.argv[1]](*sys.argv[2:5])
