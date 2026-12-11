import re,html,sys
G={}
t=open('/home/user/Ai-videos-/reference/gita.txt').read()
for m in re.finditer(r'\[BG (\d+)\.(\d+)\]\n(.*?)(?=\n\[BG |\Z)',t,re.S):
    lines=[l for l in m.group(3).strip().split('\n') if l.strip()]
    sp=None
    if lines and lines[0].endswith('उवाच'): sp=lines.pop(0)
    txt='\n'.join(lines); txt=re.sub(r'\s*॥\s*BG [\d.]+\s*॥\s*$','॥',txt)
    txt=re.sub(r'^(श्री भगवानुवाच|अर्जुन उवाच|सञ्जय उवाच|धृतराष्ट्र उवाच)','',txt)
    a,v=int(m.group(1)),int(m.group(2))
    if a==13: v-=1
    G[(a,v)]=(sp,txt)
def norm(x):
    x=re.sub(r'[\s।॥\-–,.\'"‘’“”०-९0-9ऽ]','',x); return x.replace('ं','ं')
if __name__=='__main__':
    s=open(sys.argv[1]).read()
    bad=0;n=0
    for m in re.finditer(r'<blockquote>(.*?)<cite>(.*?)</cite></blockquote>',s,re.S):
        txt=html.unescape(re.sub(r'<[^>]+>',' ',m.group(1))); c=m.group(2)
        r=re.search(r'(\d+)\.(\d+)(?:[-–](\d+))?',c)
        if not r or 'गीता' not in c: print('OTHER',c,txt[:60]);continue
        a,v=int(r.group(1)),int(r.group(2)); vs=[v] if not r.group(3) else list(range(v,int(r.group(3))+1))
        ref=''.join(norm(G[(a,x)][1]) for x in vs); n+=1
        import difflib
        q=difflib.SequenceMatcher(None,norm(txt),ref).ratio()
        if norm(txt) and norm(txt) in ref: q=1.0
        if q<0.97: q=max(q,max(difflib.SequenceMatcher(None,norm(txt),ref[i:i+len(norm(txt))]).ratio() for i in range(0,max(1,len(ref)-len(norm(txt))+1))))
        if q<0.97: bad+=1;print('%.3f'%q,c,'|',txt[:90],'|',G[(a,vs[0])][1][:90])
    print('checked',n,'bad',bad,'total',len(G))
