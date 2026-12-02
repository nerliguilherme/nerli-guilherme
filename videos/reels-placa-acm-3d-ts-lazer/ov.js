const {chromium}=require('playwright');
const caps=[
 ['Placa em <b>ACM</b> com<br>letreiro <b>3D</b>','NOVO PROJETO'],
 ['Letras em relevo que<br><b>saltam</b> da placa',''],
 ['Cores <b>fiéis</b> à logomarca',''],
 ['Acabamento <b>brilhante</b><br>que dura anos',''],
 ['<b>Espaço TS Lazer</b>','PROJETO · PRODUÇÃO · INSTALAÇÃO'],
];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/ov.html');await p.evaluate(()=>document.fonts.ready);
for(let i=0;i<caps.length;i++){await p.evaluate(([a,k])=>window.show('cap',a,k),caps[i]);await p.waitForTimeout(120);
 await p.locator('#f').screenshot({path:__dirname+'/ov/cap'+i+'.png',omitBackground:true});}
await p.evaluate(()=>window.show('end'));await p.waitForTimeout(150);
await p.locator('#f').screenshot({path:__dirname+'/ov/end.png'});
await b.close();})();
