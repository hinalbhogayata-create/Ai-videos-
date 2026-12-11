const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const B='http://localhost:8765/';const c=await b.newContext({viewport:{width:390,height:844}});
for(const u of ['muhurat/index.html','namkaran/index.html','portal.html']){const p=await c.newPage();p.on('dialog',d=>d.dismiss());await p.goto(B+u);await p.waitForTimeout(600);
 console.log('==',u,'\n',(await p.evaluate(()=>document.body.innerText)).replace(/\s+/g,' ').slice(0,300));
 await p.fill('input[type=password]','galat-password-123');await p.keyboard.press('Enter');await p.waitForTimeout(900);
 console.log(' after wrong pw: text',await p.evaluate(()=>document.body.innerText.length),'url',p.url().replace(B,'/'));await p.close()}
await b.close()})();
