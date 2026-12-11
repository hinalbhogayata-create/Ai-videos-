import re
G='/tmp/claude-0/s/678153769850/scratchpad/ghp/granthalaya'
SM='''<style id="gvsm">.gvb{padding:14px 12px 14px!important}.gvf img{width:min(190px,50vw)!important}.gvs{font-size:clamp(13px,3vw,16px)!important;margin-top:6px!important}.gvs b{font-size:clamp(19px,4.4vw,26px)!important}.gvk{font-size:clamp(16px,3.8vw,22px)!important;margin-top:2px!important}</style>'''
def rd(p): return open(G+'/'+p+'/index.html').read()
def wr(p,s): open(G+'/'+p+'/index.html','w').write(s); print('ok',p)
def small(s):
    return s if 'gvsm' in s else s.replace('</head>',SM+'</head>',1)
def cut(s,start,end_tag):
    i=s.index(start); j=s.index(end_tag,i)+len(end_tag); return s[:i]+s[j:], s[i:j]
# Vivah: cover first, then guru, then tiles
s=rd('vivah-paddhati'); s,ban=cut(s,'<section class="gvb"','</section>')
k=s.index('<img class="cover"'); k=s.index('>',k)+1
s=s[:k]+ban.replace('margin-bottom:16px','margin-bottom:16px;margin-top:4px')+s[k:]; wr('vivah-paddhati',small(s))
# Nitya tarpan: header first, then guru
s=rd('nitya-tarpan-vidhi'); s,ban=cut(s,'<section class="gvb"','</section>')
i=s.index('<header',s.index('</script>',s.index('<div id="nLock">'))); j=s.index('</header>',i)+9
s=s[:j]+'\n'+ban.replace('class="gvb"','class="gvb" style="max-width:760px;border-radius:14px;margin:6px auto 4px"')+s[j:]; wr('nitya-tarpan-vidhi',small(s))
# Dakshin: already hero then guru; just smaller
wr('dakshin-puja-paddhati',small(rd('dakshin-puja-paddhati')))
# Shrichakra: title block first, then small guru header
s=rd('shrichakra-nityarchan'); s,gh=cut(s,'<header class="ghero">','</header>')
k=s.index('<div class="orn">✿ ❁ ✿ ❁ ✿</div>')
s=s[:k]+gh.replace('class="ghero"','class="ghero" style="margin-top:14px"')+'\n'+s[k:]
s=s.replace('width:min(72vw,280px)!important','width:min(42vw,160px)!important') if 'gvscsm' in s else s.replace('</head>','<style id="gvscsm">.gph{width:min(42vw,160px)!important}.ghero{padding:12px!important;gap:10px!important}.gn{font-size:clamp(20px,4.6vw,26px)!important}</style></head>',1)
wr('shrichakra-nityarchan',s)
