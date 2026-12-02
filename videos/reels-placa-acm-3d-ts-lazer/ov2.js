const {chromium}=require('playwright');
const subs=['Placa em ACM com letreiro 3D','Letras em relevo','Cores fiéis à logomarca','Acabamento brilhante que dura','Projeto, produção e instalação'];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:400}});
await p.goto('file://'+__dirname+'/ov2.html');await p.evaluate(()=>document.fonts.ready);
const shot=async(n,k,a,bb)=>{await p.evaluate(([k,x,y])=>window.show(k,x,y),[k,a,bb]);await p.waitForTimeout(120);await p.locator('#f').screenshot({path:__dirname+'/ov2/'+n+'.png',omitBackground:true});};
await shot('chip','chip','NOVO PROJETO','Espaço TS Lazer');
for(let i=0;i<subs.length;i++) await shot('sub'+i,'sub',subs[i]);
await b.close();})();
