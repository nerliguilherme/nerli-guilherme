const {chromium}=require('playwright');const fs=require('fs');
const plan=JSON.parse(fs.readFileSync(__dirname+'/plan.json'));
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/ov.html');await p.evaluate(()=>document.fonts.ready);
const shot=async(name,kind,a,bb,transparent)=>{await p.evaluate(([k,x,y])=>window.show(k,x,y),[kind,a,bb]);await p.waitForTimeout(150);
 await p.locator('#f').screenshot({path:__dirname+'/ov/'+name+'.png',omitBackground:transparent});};
await shot('intro','intro',0,0,false);await shot('outro','outro',0,0,false);
for(const [k,v] of Object.entries(plan.ch)) await shot('chip'+k,'chip',k==='0'?0:k,v,true);
let i=0;for(const s of plan.segs){let j=0;for(const c of s[4]){await shot(`cap${i}_${j}`,'cap',c[1],0,true);j++;}i++;}
await b.close();})();
