const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const L=['','shrimad-bhagavad-gita/','shrimad-bhagavat/','vivah-paddhati/','nitya-tarpan-vidhi/','dakshin-puja-paddhati/','shrichakra-nityarchan/','aaj-ka-panchang/','sanskar-paddhati/','markandeya-pujan/','vastu/','din-muhurat/','nirnay-sindhu/','sundarkand-katha/','ramcharitmanas/','devi-bhagavat/','shiv-puran/','shrimad-bhagavad-gita/pravachan-note/'];
for(const s of L){const c=await b.newContext({viewport:{width:390,height:800}});const p=await c.newPage();
 await p.goto('http://localhost:8765/granthalaya/'+s);await p.waitForTimeout(700);
 const locked=await p.evaluate(()=>{const l=document.getElementById('nLock');return !!l&&getComputedStyle(l).display!=='none'&&document.documentElement.classList.contains('nlock')});
 const contentHidden=await p.evaluate(()=>{const els=[...document.body.children].filter(e=>e.id!=='nLock'&&e.tagName!=='SCRIPT'&&e.tagName!=='STYLE');return els.every(e=>{const cs=getComputedStyle(e);return cs.display==='none'||cs.visibility==='hidden'||e.getBoundingClientRect().height===0})});
 // wrong password
 let wrong='n/a';const inp=await p.$('#nLock input[type=password]');
 if(inp){await inp.fill('galat123');await p.keyboard.press('Enter');await p.waitForTimeout(600);wrong=await p.evaluate(()=>document.documentElement.classList.contains('nlock'))}
 console.log((s||'index').padEnd(26),'locked:',locked,'content hidden:',contentHidden,'still locked after wrong pw:',wrong);await c.close()}
await b.close()})();
