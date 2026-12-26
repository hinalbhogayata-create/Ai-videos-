import re,sys,json
sys.path.insert(0,'.')
exec(open('extract.py').read().split('R=refs()')[0].replace("src=sys.argv[1]","src='/tmp/claude-0/s/678153769850/scratchpad/sd/k.txt'"))
R=refs()
def show(ref,win=(-25000,45000)):
    k=tuple(map(int,ref.split('.'))); v=R[k]; p=locate(v['t'])
    print('=====',ref,'pos',p,'|',v['t'].replace('\n',' ')[:90])
    for s in segs:
        if s[2]==k[2] and p-25000<s[0]<p+45000 and tikalike(s[3]):
            print(' --',s[0]-p,':',s[3][:260])
for r in sys.argv[1:]: show(r)
