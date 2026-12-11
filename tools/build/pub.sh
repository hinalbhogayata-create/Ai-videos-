#!/bin/bash
set -e
G=/tmp/claude-0/s/678153769850/scratchpad/ghp
cd /home/user/Ai-videos-
git fetch -q origin gh-pages
rm -rf $G; git worktree prune
git worktree add -q $G origin/gh-pages
cd $G && git checkout -q -B gh-pages origin/gh-pages
cp /home/user/Ai-videos-/bhagavat/*.jpg /home/user/Ai-videos-/bhagavat/*.webp granthalaya/shrimad-bhagavat/
python3 - <<'PY'
G='/tmp/claude-0/s/678153769850/scratchpad/ghp/granthalaya'
t=open(G+'/nitya-tarpan-vidhi/index.html').read()
lock_head=t[t.index('<meta name="robots"'):t.index('<meta charset')].rstrip()+'\n'
bs=t.index('<div id="nLock">'); lock_body=t[bs:t.index('</script>',bs)+9]+'\n'
p=open('/home/user/Ai-videos-/bhagavat/index.html').read()
assert p.count('<head>')==1 and 'nLock' not in p
p=p.replace('<head>','<head>\n'+lock_head,1)
i=p.index('<body'); j=p.index('>',i)+1
p=p[:j]+'\n'+lock_body+p[j:]
p=p.replace('</title>','</title><link rel="icon" href="../../images/favicon.png" type="image/png">',1)
open(G+'/shrimad-bhagavat/index.html','w').write(p)
PY
git add granthalaya/shrimad-bhagavat
git status --short
