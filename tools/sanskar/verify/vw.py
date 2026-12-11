import json,swisseph as swe
swe.set_sid_mode(swe.SIDM_LAHIRI);F=swe.FLG_MOSEPH|swe.FLG_SIDEREAL
W=json.load(open('vw.json'));BAD_YOGA={0,5,8,9,12,14,16,18,26};NK=360/27
def st(jd):
  S=swe.calc_ut(jd,swe.SUN,F)[0][0];Mo=swe.calc_ut(jd,swe.MOON,F)[0][0];e=(Mo-S)%360;k=int(e//6)
  return dict(t=int(e//12)+1,nk=int(Mo//NK),yoga=int(((S+Mo)%360)//NK),vishti=(0<k<57 and (k-1)%7==6) or k==0 or k>=57,gand=(Mo%120)<10/3 or (Mo%120)>120-10/3)
def ok(w,x,jd):
  t=x['t']; tok= t!=30 and ((t<=15 and t in w['ts']) or (t>15 and (t-15) in w['tk']))
  return x['nk'] in w['nak'] and tok and x['yoga'] not in BAD_YOGA and not x['vishti'] and not x['gand'] and not (w['rahu'][0]<=jd<w['rahu'][1])
bad=0;edge_err=[];n=0
for w in W:
  for f in (20/86400, None, -20/86400):
    jd=(w['s']+w['e'])/2 if f is None else (w['s']+f if f>0 else w['e']+f)
    n+=1
    if not ok(w,st(jd),jd): bad+=1; print('VIOLATION',w['id'],w['n'],jd, st(jd)) if bad<10 else None
  # edge precision: 60s before start should fail unless start is a hard boundary (sunrise / rahu end)
  jd=w['s']-60/86400
  if ok(w,st(jd),jd) and not abs(w['s']-w['rahu'][1])<1e-4 and not abs(w['s']-w['rise'])<1e-6: edge_err.append((w['id'],w['n']))
print('windows',len(W),'checks',n,'violations',bad,'start-edge 60s-early still ok (sunrise starts excluded?)',len(edge_err))
