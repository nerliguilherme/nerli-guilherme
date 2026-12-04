const {chromium}=require('playwright');const {execFileSync}=require('child_process');
const O='/home/user/nerli-guilherme/stories-portfolio/';
const Y='<span style="color:#F9B45E">';
const L=[
['11-flavio-junior',{t:`Placa com ${Y}relevo</span>`,cli:'Flávio Júnior · Advogado',p1:'flavio_frente',p2:'flavio_lado',cap:'Letras em relevo sobre ACM'}],
['12-pan-premium',{t:`Fachada em ${Y}ACM</span>`,cli:'Pan Premium · Mercadinho e Padaria',p1:'panpremium_full'}],
['13-vilaverde',{t:`Totem ${Y}luminoso</span>`,cli:'Vilaverde Condomínio Clube',p1:'vilaverde_frente',p2:'vilaverde_lado',cap:'Visível de longe na rua'}],
];const L0=[
['01-rei-da-pizza',{t:`Fachada em ${Y}ACM</span>`,cli:'O Rei da Pizza',p1:'rei_noite',p2:'rei_pizza',cap:'Iluminada à noite e de dia'}],
['02-mrv',{t:`Fachada ${Y}MRV</span>`,cli:'Letreiro e revestimento em ACM',p1:'mrv',p2:'mrv2',cap:'Logo em relevo nas cores da marca'}],
['03-espelho-meu',{t:`Letreiro ${Y}luminoso</span>`,cli:'Espelho Meu · Studio de Beleza',p1:'espelho_backlight',p2:'espelho_relevo',cap:'Letras em relevo com luz indireta',fs:80}],
['04-revitafio',{t:`Totem e ${Y}fachada</span>`,cli:'Revitafio Clinic',p1:'revitafio_totem',p2:'revitafio_noite',cap:'Fachada iluminada à noite'}],
['05-uninassau',{t:`Luminoso e ${Y}placa</span>`,cli:'Uninassau',p1:'uninassau_redondo',p2:'uninassau_fachada',cap:'Identidade completa da unidade'}],
['06-flash',{t:`Letreiro ${Y}3D</span>`,cli:'Flash Eletropostos',p1:'flash_letreiro',p2:'flash_vaga',cap:'Sinalização da vaga elétrica'}],
['07-dpaleteiros',{t:`Fachada ${Y}luminosa</span>`,cli:"D'Paleteiros",p1:'dpaleteiros_noite',p2:'dpaleteiros_dia',cap:'De dia também chama atenção'}],
['08-mavi',{t:`Luminoso ${Y}redondo</span>`,cli:'Mavi Club',p1:'mavi_loja',p2:'mavi_corredor',cap:'Visível de todo o corredor'}],
['09-mendes',{t:`Fachada em ${Y}ACM</span>`,cli:'Mendes Import Car',p1:'mendes_pronta',p2:'mendes_inst',cap:'Instalação pela nossa equipe'}],
['10-ana-silva',{t:`Placa com ${Y}LED</span>`,cli:'Ana Silva · Sobrancelhas',p1:'ana_silva',p2:'ana_silva_dia',cap:'Acrílico com luz por trás'}],
];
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
