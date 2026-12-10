const {chromium}=require('playwright');const {execFileSync}=require('child_process');
const O='/home/user/nerli-guilherme/videos/';
const Y='<span style="color:#F9B45E">';
const L=[['mor-manutencao',{pill:'SERVIÇO REALIZADO',t:`Manutenção de ${Y}letreiro</span>`,fs:80,cli:'MOR · letreiro iluminado e revisado',p1:'mor_noite',p2:'mor_equipe',cap:'Equipe NGraph com EPI e segurança',q:'Seu letreiro precisa<br>de <span style="color:#F9B45E">cuidado?</span>'}]];
(async()=>{require('fs').mkdirSync(O,{recursive:true});
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:2});
await p.goto('file://'+__dirname+'/p.html');await p.evaluate(()=>document.fonts.ready);
for(const [n,d] of L){
 const ar=f=>p.evaluate(f=>new Promise(r=>{const i=new Image();i.onload=()=>r(i.naturalWidth/i.naturalHeight);i.src='img/'+f+'.jpg'}),f);
 d.ar1=await ar(d.p1);d.ar2=d.p2?await ar(d.p2):1;
 await p.evaluate(d=>render(d),d);await p.waitForFunction(()=>[...document.images].every(i=>i.complete));await p.waitForTimeout(200);
 await p.locator('#c').screenshot({path:__dirname+'/hi.png'});
 execFileSync('python3',['-c',`from PIL import Image;Image.open('${__dirname}/hi.png').convert('RGB').resize((1080,1920),Image.LANCZOS).save('${O}story-${n}.jpg',quality=96,subsampling=0)`]);}
await b.close();})();
