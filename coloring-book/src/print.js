const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const dir=path.resolve(__dirname,'..','build');
for (const [html,pdf,w,h] of [['interior.html','Interior.pdf','8.5in','11in'],['cover.html','Cover.pdf',process.argv[2]+'in',process.argv[3]+'in']]){
 const p=await b.newPage();await p.goto('file://'+path.join(dir,html),{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
 await p.pdf({path:path.join(dir,pdf),width:w,height:h,printBackground:true,margin:{top:0,right:0,bottom:0,left:0},preferCSSPageSize:true});await p.close();}
await b.close();})();
