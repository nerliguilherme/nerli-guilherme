const {chromium}=require('playwright');const {execFileSync}=require('child_process');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:2});
await p.goto('file://'+__dirname+'/intro.html');await p.evaluate(()=>document.fonts.ready);await p.waitForFunction(()=>[...document.images].every(i=>i.complete));await p.waitForTimeout(300);
await p.locator('#c').screenshot({path:__dirname+'/hi.png'});await b.close();
execFileSync('python3',['-c',`from PIL import Image;Image.open('${__dirname}/hi.png').convert('RGB').resize((1080,1920),Image.LANCZOS).save('/home/user/nerli-guilherme/stories-portfolio/story-00-abertura.jpg',quality=96,subsampling=0)`]);})();
