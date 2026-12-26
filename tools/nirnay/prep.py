"""ग्रंथ-पाठ तैयार करना (एक बार): archive.org की OCR (hocr searchtext + pageindex + page_numbers) और sa.wikisource से
→ tools/nirnay/data/<id>.json  = {id,n,a,ed,src,pg:[[leaf,'छपा पृष्ठ',text],...]}
Usage: prep.py <dir with downloaded files>"""
import gzip, json, re, sys, os
S = sys.argv[1]; O = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
DG = str.maketrans('0123456789', '०१२३४५६७८९')
def clean(t):
    t = re.sub(r'-\s*\n\s*', '', t); t = re.sub(r'\s*\n\s*', ' ', t); t = re.sub(r'[ \t]+', ' ', t)
    return t.strip()
BOOKS = [
 ('ns', 'ns', 'निर्णयसिन्धुः', 'श्रीकमलाकरभट्ट (सं. १६६८ / ई. १६१२)', 'निर्णयसागर प्रेस, मुम्बई — चतुर्थ संस्करण, सं. नारायण राम आचार्य', 'nirnayasindhukamalakarabhattanirnayasagarpress_837_f'),
 ('ds', 'ds3', 'धर्मसिन्धुः', 'श्रीकाशीनाथ उपाध्याय (ई. १७९०)', 'चौखम्बा संस्करण, १९८६ (Digital Library of India)', 'in.ernet.dli.2015.383127'),
 ('mc', 'mc', 'मुहूर्तचिन्तामणिः', 'श्रीराम दैवज्ञ (ई. १६००) · पीयूषधारा टीका — श्रीगोविन्द दैवज्ञ', 'निर्णयसागर प्रेस, मुम्बई, १९०७', 'muhurta-chintamani-1907-nirnay-sagar-press-from-residence-of-ashok-ji-kashmir'),
]
for bid, f, n, a, ed, ia in BOOKS:
    t = gzip.open(f'{S}/{f}_hocr_searchtext.txt.gz', 'rt', encoding='utf-8').read()
    pi = json.load(gzip.open(f'{S}/{f}_hocr_pageindex.json.gz'))
    pn = {x['leafNum']: str(x.get('pageNumber', '')) for x in json.load(open(f'{S}/{f}_page_numbers.json'))['pages']}
    pg = []
    for i, (s0, s1, *_) in enumerate(pi):
        tx = clean(t[s0:s1])
        if len(re.findall('[\u0900-\u097f]', tx)) < 20: continue
        pg.append([i, pn.get(i, '').translate(DG), tx])
    # छपा पृष्ठ-क्रमांक: पन्ने के शीर्षक में छपे अंक से (leaf - offset; आस-पास के पन्नों में सबसे सामान्य offset)
    from collections import Counter
    DV = str.maketrans('०१२३४५६७८९', '0123456789'); cand = {}
    for l, _, tx in pg:
        hd = tx[:70].translate(DV)
        cand[l] = [l - int(x) for x in re.findall(r'(?<![0-9])([0-9]{1,3})(?![0-9])', hd) if 0 < int(x) < 700]
    cur = None
    for row in pg:
        l = row[0]; C = cand.get(l, [])
        if cur is None or cur not in C:
            ahead = Counter(o for k in range(l, l + 9) for o in cand.get(k, []))
            for c in C:
                if ahead[c] >= 4 and (cur is None or abs(c - cur) <= 10 or l - c <= 5): cur = c; break
            if cur is None and ahead: cur = ahead.most_common(1)[0][0] if ahead.most_common(1)[0][1] >= 4 else None
        if cur is not None and l - cur > 0: row[1] = str(l - cur).translate(DG)
    json.dump({'id': bid, 'n': n, 'a': a, 'ed': ed, 'src': 'ia:' + ia, 'pg': pg}, open(f'{O}/{bid}.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(bid, len(pg), os.path.getsize(f'{O}/{bid}.json'))
# वीरमित्रोदय (sa.wikisource — शुद्ध डिजिटल पाठ, पृष्ठ-चिह्न {१})
for bid, fn, n in [('sp', 'वीरमित्रोदयः - समयप्रकाशः', 'वीरमित्रोदयः — समयप्रकाशः'), ('ap', 'वीरमित्रोदयः - आह्निकप्रकाशः', 'वीरमित्रोदयः — आह्निकप्रकाशः')]:
    s = open(f'{S}/../ws/{fn}.txt', encoding='utf-8').read()
    s = re.sub(r'</?poem>', '', s)
    parts = re.split(r'\{([०-९0-9]+)\}', s) if '{१}' in s else re.split(r'==\s*([^=\n]+?)\s*==', s)
    pg = []
    for k in range(1, len(parts) - 1, 2):
        tx = re.sub(r'\s+', ' ', parts[k + 1].replace('  ', ' ')).strip()
        tx = re.sub(r' ([।॥])', r'\1', tx)
        if tx: pg.append([len(pg), parts[k].translate(DG).strip(), tx])
    json.dump({'id': bid, 'n': n, 'a': 'श्रीमित्रमिश्र (ई. १६१०–१६४०)', 'ed': 'चौखम्बा संस्कृत सीरीज़ · डिजिटल पाठ: संस्कृत विकिस्रोत', 'src': 'ws:' + fn, 'pg': pg},
              open(f'{O}/{bid}.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(bid, len(pg), os.path.getsize(f'{O}/{bid}.json'))
