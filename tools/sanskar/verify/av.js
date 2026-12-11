global.window=global;const fs=require('fs');eval(fs.readFileSync('ghp/namkaran/lib/astro.js','utf8'));
const A=global.Astro;const out=[];let seed=7;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
for(let i=0;i<600;i++){const jd=2458849.5+rnd()*5500;const s=A.siderealPositionsAt(jd);out.push([jd,s.Sun,s.Moon,s.Jupiter,s.Venus])}
const L=[['Leicester',52.6369,-1.1398,'Europe/London'],['Ahmedabad',23.0225,72.5714,'Asia/Kolkata'],['NewYork',40.7128,-74.006,'America/New_York'],['Sydney',-33.8688,151.2093,'Australia/Sydney'],['Toronto',43.65,-79.38,'America/Toronto']];
const sr=[];for(const [n,la,lo,z] of L)for(let k=0;k<24;k++){const d=new Date(Date.UTC(2027,0,1+k*15));const y=d.getUTCFullYear(),m=d.getUTCMonth()+1,dd=d.getUTCDate();const tz=A.tzOffsetMinutes(Date.UTC(y,m-1,dd,12),z);const s=A.sunriseSunset(y,m,dd,la,lo,tz);sr.push([n,la,lo,y,m,dd,s.riseJd])}
fs.writeFileSync('av.json',JSON.stringify({pos:out,sr}));
