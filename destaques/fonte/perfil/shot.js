const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:2200}});
await p.goto('file://'+__dirname+'/p.html');await p.waitForTimeout(300);
await p.locator('#a').screenshot({path:'/home/user/nerli-guilherme/destaques/perfil-ngraph.jpg',type:'jpeg',quality:95});
await p.evaluate(()=>document.getElementById('mi').src='file:///home/user/nerli-guilherme/destaques/perfil-ngraph.jpg');await p.waitForTimeout(300);
await p.locator('#m').screenshot({path:__dirname+'/chk.png'});await b.close();})();
