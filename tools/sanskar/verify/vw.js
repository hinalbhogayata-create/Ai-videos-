global.window=global;const fs=require('fs');eval(fs.readFileSync('ghp/namkaran/lib/astro.js','utf8'));eval(fs.readFileSync('ghp/namkaran/lib/muhurta.js','utf8'));
const M=Muhurta;const LOCS=[['Leicester',52.6369,-1.1398,'Europe/London'],['Ahmedabad',23.0225,72.5714,'Asia/Kolkata'],['Edison NJ',40.5187,-74.4121,'America/New_York'],['Nairobi',-1.29,36.82,'Africa/Nairobi'],['Sydney',-33.87,151.21,'Australia/Sydney']];
const out=[];
for(const [n,lat,lon,zone] of LOCS){const L={lat,lon,zone};for(let i=0;i<365;i+=2){const dt=new Date(Date.UTC(2027,0,1+i));const d=M.dayInfo(dt.getUTCFullYear(),dt.getUTCMonth()+1,dt.getUTCDate(),L);if(!d)continue;
 for(const id of ['namkaran','annaprashan','mundan','karnavedh','upanayan','vivah']){const T=M.byId[id];const r=M.evalDay(T,d);if(!r)continue;for(const w of r.wins)out.push({id,n,lat,lon,s:w.start,e:w.end,nak:T.nak,ts:T.ts,tk:T.tk,rahu:d.rahu,rise:d.rise,wd:d.wd,vg:T.vg.concat(T.vm)})}}}
fs.writeFileSync('vw.json',JSON.stringify(out));console.log(out.length,'windows');
