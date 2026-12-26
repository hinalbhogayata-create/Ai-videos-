# भागवत पेज से श्लोक + संदर्भ निकालना
import re, json, sys
D='०१२३४५६७८९'
def n(s): return int(''.join(str(D.index(c)) if c in D else c for c in s))
def refs(path='/home/user/Ai-videos-/bhagavat/index.html'):
    s=open(path,encoding='utf-8').read()
    out={}
    for m in re.finditer(r'\{"k":"(sh|ad)","t":"((?:[^"\\]|\\.)*)","r":"श्रीमद्भागवत ([०-९]+)\.([०-९]+)\.([०-९]+)(?:[–-]([०-९]+))?"',s):
        k=(n(m[3]),n(m[4]),n(m[5]))
        t=json.loads('"'+m[2]+'"')
        out.setdefault(k,{'t':t,'to':n(m[6]) if m[6] else None,'r':m[0][-60:]})
    return out
if __name__=='__main__':
    R=refs(); print(len(R)); import collections
    print(collections.Counter(k[0] for k in R)); print(sum(1 for v in R.values() if v['to']))
