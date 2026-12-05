const { chromium } = require('playwright'); const fs=require('fs'),path=require('path');
(async()=>{const [,,jsonPath,outDir]=process.argv;const V=JSON.parse(fs.readFileSync(jsonPath,'utf8'));fs.mkdirSync(outDir,{recursive:true});
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:720,height:900},deviceScaleFactor:1});
 await p.goto('file://'+path.resolve(__dirname,'tpl.html'));await p.evaluate(c=>setup(c),V.part==='app'?'#FF6A4D':'#63E1FF');await p.evaluate(()=>document.fonts.ready);
 let n=0;const nsc=V.scenes.length;
 for(let si=0;si<nsc;si++){const sc=V.scenes[si];for(const bt of sc.beats){
   await p.evaluate(S=>render(S),{scene:sc,k:bt.k||0,sub:bt.sub,num:V.num,total:V.total,part:V.part,si,nsc});
   await p.waitForTimeout(30);await p.screenshot({path:path.join(outDir,'b'+String(n).padStart(3,'0')+'.png')});n++;}}
 // poster: title without subtitle
 await p.evaluate(S=>render(S),{scene:V.scenes[0],k:0,sub:'',num:V.num,total:V.total,part:V.part,si:0,nsc});await p.screenshot({path:path.join(outDir,'poster.jpg'),type:'jpeg',quality:82});
 await b.close();console.log('frames',n);})();
