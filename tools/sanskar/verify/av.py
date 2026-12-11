import json,swisseph as swe
d=json.load(open('av.json'));swe.set_sid_mode(swe.SIDM_LAHIRI)
F=swe.FLG_MOSEPH|swe.FLG_SIDEREAL
def df(a,b): x=(a-b+180)%360-180; return x
mx={'Sun':0,'Moon':0,'Jup':0,'Ven':0}; import statistics as st; em=[]
nkmis=tmis=0
for jd,su,mo,ju,ve in d['pos']:
  S=swe.calc_ut(jd,swe.SUN,F)[0][0];M=swe.calc_ut(jd,swe.MOON,F)[0][0];J=swe.calc_ut(jd,swe.JUPITER,F)[0][0];V=swe.calc_ut(jd,swe.VENUS,F)[0][0]
  for k,a,b in (('Sun',su,S),('Moon',mo,M),('Jup',ju,J),('Ven',ve,V)): mx[k]=max(mx[k],abs(df(a,b)))
  em.append(abs(df(mo,M)))
  if int(mo//(360/27))!=int(M//(360/27)): nkmis+=1
  if int(((mo-su)%360)//12)!=int(((M-S)%360)//12): tmis+=1
print('max deg err',{k:round(v,4) for k,v in mx.items()}, 'moon mean',round(st.mean(em),4))
print('moon max err in minutes of time ~',round(mx['Moon']/13.18*1440,1),'| nakshatra mismatches',nkmis,'tithi mismatches',tmis,'of',len(d['pos']))
e=[]
for n,la,lo,y,m,dd,rj in d['sr']:
  jd0=swe.julday(y,m,dd,0)-lo/360-0.5+0.5  # local midnight approx
  r=swe.rise_trans(swe.julday(y,m,dd,0)-lo/360,swe.SUN,swe.CALC_RISE|swe.BIT_DISC_CENTER*0,(lo,la,0),flags=swe.FLG_MOSEPH)[1][0]
  e.append((n,round((rj-r)*1440,2)))
print('sunrise diff min (astro.js - swe, upper limb+refraction):',max(abs(x[1]) for x in e)); print(e[:6])
