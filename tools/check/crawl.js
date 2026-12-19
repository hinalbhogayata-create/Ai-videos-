const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const R=require('path').resolve(process.env.SITE||'site');
const pages=process.argv.slice(2);
(async()=>{const b=await chromium.launch();
for(const vw of [390,1280]){const ctx=await b.newContext({viewport:{width:vw,height:850}});
 await ctx.addInitScript(()=>{try{localStorage.setItem('niyati-acharya','726641d49087d4c9ff612dbc80a9325ad3691e6d1ea4f00e681c08435c7a8b97')}catch(e){}});
 for(const p of pages){const pg=await ctx.newPage();const errs=[],bad=[];
  pg.on('pageerror',e=>errs.push('JS:'+e.message.slice(0,120)));
  pg.on('console',m=>{if(m.type()==='error')errs.push('C:'+m.text().slice(0,120))});
  pg.on('response',r=>{if(r.status()>=400&&r.url().includes('localhost'))bad.push(r.status()+' '+r.url().replace('http://localhost:8765',''))});
  try{await pg.goto('http://localhost:8765/'+p,{waitUntil:'load',timeout:20000})}catch(e){errs.push('LOAD '+e.message.slice(0,80))}
  await pg.waitForTimeout(700);
  const info=await pg.evaluate(()=>({sw:document.documentElement.scrollWidth,links:[...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href')).filter(h=>!/^(https?:|mailto:|tel:|#|javascript:|whatsapp:)/.test(h))}));
  // check internal links exist — against the final URL (after any redirect)
  const fp=decodeURIComponent(new URL(pg.url()).pathname).replace(/^\//,'')||p;const q=fp;
  const base=path.dirname(path.join(R,q.endsWith('/')?q+'index.html':q));
  const miss=[...new Set(info.links)].filter(h=>{let u=h.split('#')[0].split('?')[0];if(!u)return false;let f=u.startsWith('/')?path.join(R,u):path.join(q.endsWith('/')?path.join(R,q):base,u);if(fs.existsSync(f)&&fs.statSync(f).isDirectory())f=path.join(f,'index.html');return !fs.existsSync(f)});
  if(vw===390) await pg.screenshot({path:'crawl/'+p.replace(/\//g,'_')+'.png'});
  const ov=info.sw>vw?' OVERFLOW '+info.sw:'';
  if(errs.length||bad.length||miss.length||ov) console.log(vw,p,ov,JSON.stringify({errs,bad,miss}));
  else console.log(vw,p,'ok');
  await pg.close()}
 await ctx.close()}
await b.close()})();
