// Capture real rendered derivation widgets; no authored-source mutation.
const fs=require('node:fs'),path=require('node:path'),{createRequire}=require('node:module');
const [appRoot,origin,output]=process.argv.slice(2);
const {chromium}=createRequire(path.join(path.resolve(appRoot),'package.json'))('playwright');
const ids=['mathematics-vector-spaces','data-tools-broadcasting-and-vectorization','mathematics-dot-products-and-matrix-multiplication','deep-learning-backpropagation-and-chain-rule','mlops-model-monitoring-data-drift-and-concept-drift'];
(async()=>{const browser=await chromium.launch({headless:true});const results=[];try{
for(const [name,viewport]of [['desktop',{width:1440,height:1000}],['mobile',{width:390,height:844}]]){
 const context=await browser.newContext({viewport});
 for(const id of ids){const page=await context.newPage(),row={lessonId:id,viewport:name};results.push(row);try{
  await page.goto(origin+'/lessons/'+id);
  const math=page.locator('.math-derivation').first();await math.waitFor({state:'visible',timeout:60000});
  await math.getByRole('button',{name:'Next step',exact:true}).click();
  row.text=await math.innerText();row.renderedExpressions=await math.locator('.katex').count();
  row.screenshot=id+'-'+name+'-derivation.png';await math.screenshot({path:path.join(output,row.screenshot)});row.status='passed';
 }catch(e){row.status='failed';row.error=String(e.message)}finally{await page.close();console.log(JSON.stringify(row));}}
 await context.close();
}
}finally{await browser.close();fs.writeFileSync(path.join(output,'derivations.json'),JSON.stringify({schemaVersion:'1.0.0',engineSnapshot:'34a84a0',sessions:results},null,2)+'\n');}})().catch(e=>{console.error(e);process.exitCode=1});
