"""शिवपुराण मूल पाठ में खोज: python3 find.py <शब्द…> [-c N]  → मेल वाली पंक्तियाँ, पास की पंक्तियाँ और अध्याय-पुष्पिका।
स्रोत: scratchpad/shiv/YFCP.t (विद्येश्वर + रुद्र संहिता, शिवदत्ती भाषाटीका सहित), lmlq.t (शतरुद्र … वायवीय, नेपाली अनुवाद सहित)"""
import sys, re
D = '/tmp/claude-0/s/678153769850/scratchpad/shiv/'
a = sys.argv[1:]; C = 3
if '-c' in a: i = a.index('-c'); C = int(a[i + 1]); del a[i:i + 2]
sk = lambda t: re.sub(r'[^\u0915-\u0939]', '', t)
for fn in ('YFCP.t', 'lmlq.t'):
    L = open(D + fn, encoding='utf-8').read().split('\n')
    keys = [sk(x) for x in a]
    for i, l in enumerate(L):
        if all(k in sk(l) or k in sk(L[i - 1] + l) for k in keys):
            col = ''
            for j in range(i, max(0, i - 4000), -1):
                if 'शिवमहापुराणे' in L[j] and ('अध्याय' in L[j] or 'ऽध्या' in L[j]):
                    col = re.sub(r'\s+', ' ', ' '.join(L[j:j + 2]))[:150]; break
            print(f'== {fn}:{i}  [पिछली पुष्पिका: {col}]')
            print('\n'.join('   ' + x for x in L[max(0, i - C):i + C + 1] if x.strip())); print()
