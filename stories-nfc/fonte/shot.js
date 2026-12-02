const {chromium}=require('playwright');
const O='/home/user/nerli-guilherme/stories-nfc/';
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/s.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
for(const [id,n] of [['a1','aproxime-avalie'],['a2','top1-google'],['a3','destaque-se-google']])
 await p.locator('#'+id).screenshot({path:O+'story-nfc-'+n+'.jpg',type:'jpeg',quality:94});
await b.close();})();
