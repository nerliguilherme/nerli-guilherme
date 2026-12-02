const {chromium}=require('playwright');
const OUT='/home/user/nerli-guilherme/destaques/stories';
const Q='Quer a sua<br>também? <b>Chama!</b>';
const S=[
['1-fachadas',{kind:'prod',ic:'fachadas',t:'Fachadas em <b>ACM</b>',p:'Sua loja vista de longe, de dia e de noite.',ph:['rei_pizza','mrv','dpaleteiros_noite'],q:'Quer uma fachada<br>assim? <b>Chama!</b>'}],
['2-letreiro-3d',{kind:'prod',ic:'letreiro',t:'Letreiros <b>3D</b>',p:'Letras caixa, relevo e luminosos que dão vida à marca.',ph:['espelho_backlight','sariteia','flash_letreiro'],q:'Sua marca em<br><b>3D</b> também?'}],
['3-totem',{kind:'prod',ic:'totem',t:'<b>Totens</b>',p:'Sua marca em pé, visível de longe na rua.',ph:['revitafio_totem','vilaverde','dom_lipe'],q:'Quer um totem<br>assim? <b>Chama!</b>'}],
['4-sinalizacao',{kind:'prod',ic:'sinalizacao',t:'<b>Sinalização</b>',p:'Placas indicativas, informativas e de segurança.',ph:['flash_vaga','uninassau_placa','mercatto_ext'],q:'Precisa sinalizar<br>seu espaço?'}],
['5-acrilico',{kind:'prod',ic:'acrilico',t:'<b>Acrílico</b>',p:'Troféus, placas e peças cortadas a laser sob medida.',ph:['trofeu','revitafio_acrilico','ramyla'],q:'Quer uma peça<br>exclusiva? <b>Chama!</b>'}],
['6-impressos',{kind:'prod',ic:'impressos',t:'<b>Impressos</b>',p:'Banners, cartazes, panfletos e embalagens.',ph:['imp_cartaz','imp_panfleto','imp_banner'],q:'Precisa de<br>impressos? <b>Chama!</b>'}],
['7-nfc',{kind:'prod',ic:'nfc',t:'Placas <b>NFC</b>',p:'Aproximou o celular: Instagram, WhatsApp, Pix ou avaliação no Google.',ph:['nfc_balcao','nfc_google','nfc_insta_p'],q:'Quer no seu<br>balcão? <b>Chama!</b>'}],
['8-feedback',{kind:'feed',logos:['mrv','uninassau','estapar','revitafio','adtsa','blaser','leve','trevo']}],
['9-orcamento',{kind:'orc'}],
];
(async()=>{require('fs').mkdirSync(OUT,{recursive:true});
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/s.html');await p.evaluate(()=>document.fonts.ready);
for(const [n,d] of S){await p.evaluate(d=>render(d),d);await p.waitForFunction(()=>[...document.images].every(i=>i.complete));await p.waitForTimeout(150);
 await p.locator('#c').screenshot({path:`${OUT}/story-${n}.jpg`,type:'jpeg',quality:92});}
await b.close();})();
