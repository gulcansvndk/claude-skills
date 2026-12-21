const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const dir=process.argv[2];
for (const f of process.argv.slice(3)){const p=await b.newPage({viewport:{width:816,height:1056}});
await p.goto('file://'+dir+'/'+f,{waitUntil:'networkidle'});await p.waitForTimeout(1500);await p.evaluate(()=>document.fonts.ready);
const r=await p.evaluate(()=>{const root=[...document.querySelectorAll('div')].find(d=>d.style.height==='1056px');const kids=[...root.children];const last=kids[kids.length-1];const prev=kids[kids.length-2];return {gap:last.getBoundingClientRect().top-prev.getBoundingClientRect().bottom, sh:root.scrollHeight}});
console.log(f,JSON.stringify(r));await p.close();}
await b.close();})();
