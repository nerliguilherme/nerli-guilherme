const {chromium}=require('playwright');
const OUT='/home/user/nerli-guilherme/destaques';
const L=[['fachadas','Fachadas'],['letreiro','Letreiro 3D'],['totem','Totem'],['sinalizacao','Sinalização'],['acrilico','Acrílico'],['impressos','Impressos'],['nfc','NFC'],['feedback','Feedback'],['orcamento','Orçamento']];
const X=[['embalagem','Embalagem'],['araras','Araras']];
(async()=>{const fs=require('fs');fs.mkdirSync(OUT,{recursive:true});
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/d.html');await p.evaluate(()=>document.fonts.ready);
for(const [k,n] of [...L,...X]){await p.evaluate(k=>show(k),k);await p.locator('#c').screenshot({path:`${OUT}/destaque-${k}.jpg`,type:'jpeg',quality:92});}
await p.setViewportSize({width:2000,height:400});
await p.evaluate(l=>{document.getElementById('c').style.display='none';row(l)},L.map(([k,n])=>['file://'+OUT+'/destaque-'+k+'.jpg',n]));
await p.locator('#row').screenshot({path:OUT+'/preview-perfil.png'});await b.close();})();
