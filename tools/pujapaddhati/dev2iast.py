"""देवनागरी → IAST (मिलान हेतु, सरल)।"""
V = {'अ':'a','आ':'ā','इ':'i','ई':'ī','उ':'u','ऊ':'ū','ऋ':'ṛ','ॠ':'ṝ','ऌ':'ḷ','ए':'e','ऐ':'ai','ओ':'o','औ':'au'}
M = {'ा':'ā','ि':'i','ी':'ī','ु':'u','ू':'ū','ृ':'ṛ','ॄ':'ṝ','ॢ':'ḷ','े':'e','ै':'ai','ो':'o','ौ':'au'}
C = dict(zip('कखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसह', 'k kh g gh ṅ c ch j jh ñ ṭ ṭh ḍ ḍh ṇ t th d dh n p ph b bh m y r l v ś ṣ s h'.split()))
def tr(t):
    o = []; i = 0
    while i < len(t):
        ch = t[i]
        if ch in C:
            o.append(C[ch]); nx = t[i + 1] if i + 1 < len(t) else ''
            if nx == '्': i += 1
            elif nx in M: o.append(M[nx]); i += 1
            else: o.append('a')
        elif ch in V: o.append(V[ch])
        elif ch == 'ं': o.append('ṃ')
        elif ch == 'ः': o.append('ḥ')
        elif ch == 'ँ': o.append('ṃ')
        elif ch == 'ऽ': o.append("'")
        else: o.append(ch)
        i += 1
    return ''.join(o)
