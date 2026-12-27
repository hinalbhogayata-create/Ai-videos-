# usage: python3 au.py <version>  — sets granthalaya/version.json and embeds V in all granthalaya pages + kundli
import re,glob,sys,json
S='/tmp/claude-0/s/678153769850/scratchpad/ghp'
V=sys.argv[1]
json.dump({"v":V},open(S+'/granthalaya/version.json','w'))
js='<!--au--><script>/* auto-update: नया संस्करण प्रकाशित होने पर पेज एक बार अपने-आप ताज़ा */(function(){var V="%s";try{fetch("/granthalaya/version.json?t="+Date.now(),{cache:"no-store"}).then(function(r){return r.json()}).then(function(j){if(j&&j.v&&j.v!==V&&sessionStorage.getItem("gnv")!==j.v){sessionStorage.setItem("gnv",j.v);fetch(location.href,{cache:"reload"}).then(function(){location.reload()},function(){location.reload()})}}).catch(function(){})}catch(e){}})();</script><!--/au-->'%V
for f in glob.glob(S+'/granthalaya/*/index.html')+[S+'/granthalaya/index.html',S+'/kundli/index.html']:
    t=open(f).read();t=re.sub(r'<!--au-->.*?<!--/au-->','',t,flags=re.S)
    i=t.index('<head>')+6;t=t[:i]+js+t[i:];open(f,'w').write(t)
print('ok',V)

import subprocess,os
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'panchang','portal.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'build','portal2.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'build','intro.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'build','theme.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'build','rotate.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'pdf','apply.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'muhurat','portal_patch.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'muhurat','yearly_patch.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'muhurat','karta_patch.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'yajman','patch.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'shrichakra','patch.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'claude_export','build.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'build','gita_merge.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'shrichakra','patch2.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'mahima','inject.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'build','medal.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'build','typo.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'vivah','pause.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'fixbar.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'build','portal4.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'shrichakra','nitya_panchang.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'shrichakra','mudra_patch.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'sundarkand','build.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'manas','build.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'nirnay','build.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'bhagavat','inject_sd.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'devi','build.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'shiv','build.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'sanskar','nx_patch.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'build','granth_badges.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts','apply.py'),S],check=True)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'offline','gen_sw.py'),S],check=True)
