const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const B='http://localhost:8765/';
const pages=fs.readFileSync(process.env.PAGES||'allpages.txt','utf8').trim().split('\n');
const c=await b.newContext({viewport:{width:390,height:844}});  // fresh visitor, no password
for(const u of pages){const p=await c.newPage();await p.goto(B+u);await p.waitForTimeout(700);
 const r=await p.evaluate(()=>{const lock=document.getElementById('nLock');const lockVis=lock&&getComputedStyle(lock).display!=='none';
  const txt=document.body.innerText.length;const robots=(document.querySelector('meta[name=robots]')||{}).content||'';
  const pw=!!document.querySelector('input[type=password]');return {lockVis,txt,robots,pw}});
 console.log(u.padEnd(46),JSON.stringify(r));await p.close()}
await b.close()})();
