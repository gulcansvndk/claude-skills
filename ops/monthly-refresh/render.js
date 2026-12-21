const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const dir=process.argv[2];
for (const f of process.argv.slice(3)){const p=await b.newPage({viewport:{width:816,height:1056}});
await p.goto('file://'+dir+'/'+f,{waitUntil:'networkidle'});await p.waitForTimeout(1500);
await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:dir+'/'+f.replace('.dc.html','.pdf'),width:'816px',height:'1056px',printBackground:true,pageRanges:'1'});
await p.screenshot({path:dir+'/'+f.replace('.dc.html','.png')});await p.close();}
await b.close();})();
