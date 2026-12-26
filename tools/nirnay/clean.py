"""OCR-पाठ की सफ़ाई: टूटे चिह्न (◌), भटकी मात्राएँ, गलत अंक/निशान हटाना।"""
import re
DEV = '\u0900-\u097f'
MARK = '\u0900-\u0903\u093a-\u094f\u0951-\u0957\u0962\u0963'
JUNK = re.compile(r'[`~^¦¶©¢€£»«›‹°*#$@\\_=+{}<>&\u25cc\u200b\u200d\ufeff]')
def clean(t, dig=True):
    t = t.replace('\u200c', '')
    # स्कैन पर छपा 'CC-0 In Public Domain. Digitized by eGangotri' जलचिह्न
    t = re.sub(r'\(?\(-0[\s।॥0-9A-Za-z.,\[\]®]{0,40}', ' ', t)
    t = re.sub(r'[A-Za-z®]+', ' ', t)
    t = re.sub(r'\|\s*\|', '॥', t); t = t.replace('|', '।')
    t = JUNK.sub('', t)
    t = re.sub('[“”„]', '"', t)
    # पंक्ति-अंत का तोड़: "व्यवहा- रसमुच्ये" → "व्यवहारसमुच्ये"
    t = re.sub(r'(?<=[%s])-\s+(?=[%s])' % (DEV, DEV), '', t)
    # अकेला 1 / 11 / ! → दण्ड
    t = re.sub(r'(?<=[%s\s])11(?=\s|$|")' % DEV, '॥', t)
    t = re.sub(r'(?<=[%s])\s*[1!](?=\s|$|")' % DEV, ' ।', t)
    t = re.sub(r'(?<=\s)[1!](?=\s|$)', '।', t)
    # बिना आधार की मात्रा (◌ दिखती है) — हटाएँ
    t = re.sub(r'(^|[^%s])[%s]+' % (DEV, MARK), r'\1', t)
    t = re.sub(r'(?<=[\s।॥])[%s]+' % MARK, '', t)
    # दोहरी मात्राएँ
    t = re.sub(r'([\u093e-\u094c])\1+', r'\1', t)
    t = re.sub(r'\u094d{2,}', '\u094d', t)
    t = re.sub(r'\u094d(?=[\u093e-\u094c\u0962\u0963])', '', t)
    t = re.sub(r'[\u0951-\u0954]', '', t)
    t = re.sub(r'(?<=[%s])\s*1\s*:' % DEV, ' ।', t)
    t = re.sub(r'।\s*।', '॥', t)
    t = re.sub(r'(?<=[%s])1(?=[॥।])' % DEV, '', t)
    if dig: t = t.translate(str.maketrans('0123456789', '०१२३४५६७८९'))
    t = re.sub(r'\(\s*\)|\[\s*\]', '', t)
    t = re.sub(r'[ \t]{2,}', ' ', t)
    t = re.sub(r' +\n', '\n', t)
    return t.strip()
