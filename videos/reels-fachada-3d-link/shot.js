const {chromium}=require('playwright');
const subs=['Já imaginou sua fachada em 3D?','Projeto 3D da sua fachada','Link direto no seu WhatsApp','Gire, aproxime, veja de dia e de noite','Seu projeto, do seu jeito'];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:2200}});
await p.goto('file://'+__dirname+'/extra.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
await p.locator('#end').screenshot({path:__dirname+'/end.png'});
await p.goto('file://'+__dirname+'/ov2.html');await p.evaluate(()=>document.fonts.ready);
await p.evaluate(()=>window.show('chip','FACHADA EM 3D','Veja antes de produzir'));await p.waitForTimeout(150);
await p.locator('#f').screenshot({path:__dirname+'/chip.png',omitBackground:true});
for(let i=0;i<subs.length;i++){await p.evaluate(s=>window.show('sub',s),subs[i]);await p.waitForTimeout(100);await p.locator('#f').screenshot({path:__dirname+'/sub'+i+'.png',omitBackground:true});}
await b.close();})();
