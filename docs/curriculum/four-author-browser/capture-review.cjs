// Additional production screenshots for manual teaching/layout inspection.
const fs=require('node:fs'),path=require('node:path');
const {chromium}=require('playwright');
const origin='http://127.0.0.1:3229';
const output=path.join(__dirname,'evidence');
const ids=['mathematics-vector-spaces','python-python-introduction','data-tools-broadcasting-and-vectorization','mathematics-dot-products-and-matrix-multiplication','supervised-simple-linear-regression','deep-learning-backpropagation-and-chain-rule','mlops-model-monitoring-data-drift-and-concept-drift'];
(async()=>{const browser=await chromium.launch({headless:true});const rows=[];
try{for(const viewport of ['desktop','mobile'])for(const theme of ['light','dark']){
 const context=await browser.newContext({viewport:viewport==='desktop'?{width:1440,height:1000}:{width:390,height:844}});
 await context.addInitScript(t=>localStorage.setItem('mlea.theme',t),theme);
 for(const lessonId of ids){const page=await context.newPage();const row={lessonId,viewport,theme,screenshots:[],visualReviewPassed:false};
 await page.goto(origin+'/lessons/'+lessonId,{waitUntil:'domcontentloaded',timeout:120000});
 await page.locator('h1').first().scrollIntoViewIfNeeded();
 const intro=lessonId+'-'+viewport+'-'+theme+'-intro.png';await page.screenshot({path:path.join(output,intro)});row.screenshots.push(intro);
 const derivation=page.locator('.math-derivation').first();
 if(await derivation.count()){await derivation.scrollIntoViewIfNeeded();const name=lessonId+'-'+viewport+'-'+theme+'-math.png';await page.screenshot({path:path.join(output,name)});row.screenshots.push(name);}
 rows.push(row);await page.close();
 fs.writeFileSync(path.join(output,'visual-review.json'),JSON.stringify({scope:'Actual captures; visualReviewPassed requires separate manual inspection',sessions:rows},null,2)+'\n');
 }await context.close();}
}finally{await browser.close();}})().catch(e=>{console.error(e);process.exitCode=1});
