const {chromium}=require('playwright');const fs=require('fs');
const plan=JSON.parse(fs.readFileSync(__dirname+'/plan2.json'));
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:400}});
await p.goto('file://'+__dirname+'/ov2.html');await p.evaluate(()=>document.fonts.ready);
const shot=async(name,kind,a,bb)=>{await p.evaluate(([k,x,y])=>window.show(k,x,y),[kind,a,bb]);await p.waitForTimeout(120);
 await p.locator('#f').screenshot({path:__dirname+'/ov2/'+name+'.png',omitBackground:true});};
let i=0;for(const c of plan.ch){await shot('ch'+i,'chip',c[2],c[3]);i++;}
i=0;for(const s of plan.subs){await shot('sub'+i,'sub',s[2]);i++;}
await b.close();})();
