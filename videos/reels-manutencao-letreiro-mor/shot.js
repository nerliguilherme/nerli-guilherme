const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:2200}});
await p.goto('file://'+__dirname+'/extra.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
await p.locator('#wm').screenshot({path:__dirname+'/wm.png',omitBackground:true});
await p.locator('#end').screenshot({path:__dirname+'/end.png'});
await p.goto('file://'+__dirname+'/ov2.html');await p.evaluate(()=>document.fonts.ready);
await p.evaluate(()=>window.show('chip','MANUTENÇÃO DE LETREIRO','Letreiro MOR'));await p.waitForTimeout(150);
await p.locator('#f').screenshot({path:__dirname+'/chip.png',omitBackground:true});
await b.close();})();
