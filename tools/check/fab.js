const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const B='http://localhost:8765/granthalaya/';
const c=await b.newContext({viewport:{width:390,height:844}});await c.addInitScript(()=>localStorage.setItem('niyati-acharya','726641d49087d4c9ff612dbc80a9325ad3691e6d1ea4f00e681c08435c7a8b97'));
const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto(B+'shrimad-bhagavad-gita/#day-3-t3');await p.waitForTimeout(800);await p.evaluate(()=>scrollTo(0,900));await p.waitForTimeout(400);console.log('hidden while scrolling down',await p.evaluate(()=>document.querySelector('.nbar').classList.contains('away')));await p.evaluate(()=>scrollTo(0,600));await p.waitForTimeout(400);console.log('back on scroll up',await p.evaluate(()=>!document.querySelector('.nbar').classList.contains('away')));await p.screenshot({path:'ui/f1.png'});
await p.click('.nb-t');await p.waitForTimeout(400);await p.screenshot({path:'ui/f2.png'});
await p.mouse.click(100,400);await p.waitForTimeout(300);console.log('closed on outside click',await p.evaluate(()=>!document.querySelector('.nbar').classList.contains('open')));
for(const [u,lab] of [['shrimad-bhagavat/','वेबसाइट'],['nitya-tarpan-vidhi/','ग्रंथालय'],['dakshin-puja-paddhati/','पोर्टल'],['','वेबसाइट']]){await p.goto(B+u);await p.waitForTimeout(500);await p.click('.nb-t');await p.waitForTimeout(300);await p.click(`.nb-m a:has-text("${lab}")`);await p.waitForLoadState();console.log(u||'index',lab,'→',p.url().replace('http://localhost:8765',''))}
await p.goto(B+'vivah-paddhati/');await p.waitForTimeout(500);console.log('vivah fab visible',await p.evaluate(()=>getComputedStyle(document.querySelector('.nbar')).display));
console.log(errs);await b.close()})();
