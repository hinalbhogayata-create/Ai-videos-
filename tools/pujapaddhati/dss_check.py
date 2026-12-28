"""दुर्गासप्तशती — दो स्वतंत्र डिजिटल प्रतियों (vishvAsa-गोरक्षपुर पाठ बनाम ebharati गीताप्रेस प्रति) की पंक्ति-पंक्ति तुलना; तीसरा साक्षी GRETIL मार्कण्डेयपुराण।"""
import re, json, sys
import pp_content as C
from dev2iast import tr
P = '/home/user/sanskrit/raw_etexts/mixed/vishvAsa/purANam/content/prakIrNam_kAvyam/padyam/stotrANi/shrIdurgAsaptashatI.md'
def nd(x):  # देवनागरी सामान्यीकरण
    x = x.replace('\u200d', '').replace('\u200c', '')
    x = re.sub(r'[^\u0900-\u0963\u0971-\u097f]', '', x).replace('ऽ', '').replace('ँ', 'ं')
    x = x.replace('ॠ', 'ॠ').replace('्ऋ', 'ृ').replace('ॄ', 'ृृ')
    return re.sub(r'[ङञणनम]्(?=[कखगघचछजझटठडढतथदधपफबभ])', 'ं', x)
EB = nd(open(P, encoding='utf-8').read())
g = open('/home/user/sanskrit/raw_etexts/mixed/ambuda-gretil/1_sanskr/tei/sa_mArkaNDeyapurANa1-93.xml', encoding='utf-8').read()
N = lambda x: re.sub(r"[^a-zāīūṛṝḷṅñṭḍṇśṣṃḥ]", '', x.lower().replace('ṁ', 'ṃ')).replace('ṃ', 'm')
nz = lambda x: re.sub(r'[ṅñṇnm](?=[kgcjṭḍtdpb])', 'm', x)
GR = nz(N(re.sub(r'<[^>]+>', ' ', g[g.index('MarkP_80.'):])))
DS = set(['सप्तश्लोकी दुर्गा','श्रीदुर्गाष्टोत्तरशतनाम स्तोत्रम्','पाठ विधि','देवी कवचम्','अर्गला स्तोत्रम्','कीलकम्','वेदोक्त रात्रिसूक्तम्','तन्त्रोक्त रात्रिसूक्तम्','श्रीदेव्यथर्वशीर्षम्','नवार्ण विधि','तन्त्रोक्त देवीसूक्तम्','प्राधानिक रहस्यम्','वैकृतिक रहस्यम्','मूर्ति रहस्यम्','क्षमा प्रार्थना एवं देव्यपराधक्षमापन स्तोत्र','श्रीदुर्गा मानस पूजा','दुर्गा द्वात्रिंशन्नाममाला','सिद्धकुञ्जिका स्तोत्रम्','सप्तशती के सिद्ध सम्पुट मन्त्र'])
res = {'eb': 0, 'gr': 0, 'none': []}
for k, bl in C.FILL.items():
    if not (k in DS or k.startswith('दुर्गासप्तशती ')): continue
    for bi, b in enumerate(bl):
        if b['k'] != 'sh': continue
        for line in b['t'].split('\n'):
            core = re.sub(r'[०-९]+', '', line)
            x = nd(core)
            if len(x) < 8: continue
            if x in EB or (x.endswith('्') and x[:-2] in EB): res['eb'] += 1
            elif nz(N(tr(re.sub(r'[।॥]', '', core)))) in GR: res['gr'] += 1
            else: res['none'].append([k, bi, line])
if __name__ == '__main__':
  print('EB-match', res['eb'], 'GRETIL-only', res['gr'], 'unconfirmed', len(res['none']))
if __name__ == '__main__': json.dump(res['none'], open(sys.argv[1], 'w'), ensure_ascii=False, indent=0)
