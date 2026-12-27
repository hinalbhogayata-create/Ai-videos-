import re,sys
from look import en_index
L,idx=en_index()
for ch in sys.argv[1:]:
    s,e=idx[ch];txt=re.sub(r'\s+',' ','\n'.join(L[s:e]))
    print('##',ch, ' | '.join(m.group(0)[:110] for m in re.finditer(r'(?<=\s)\d+(?:\s*-\s*\d+)?\s*\.\s[^|]{0,110}',txt)))
