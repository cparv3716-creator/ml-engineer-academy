// Actual edited-code, feedback and single-neuron numerical acceptance.
const fs=require('node:fs'),path=require('node:path'),{createRequire}=require('node:module');
const [appRoot,origin,output]=process.argv.slice(2);
const {chromium}=createRequire(path.join(path.resolve(appRoot),'package.json'))('playwright');
const results=[];
(async()=>{
 const browser=await chromium.launch({headless:true});
 try {
  for(const [name,viewport] of [['desktop',{width:1440,height:1000}],['mobile',{width:390,height:844}]]){
   const context=await browser.newContext({viewport,permissions:['clipboard-read','clipboard-write']});
   const page=await context.newPage(),row={viewport:name,checks:{}};results.push(row);
   try{
    await page.goto(origin+'/lessons/python-python-introduction');
    const cell=page.locator('[data-fence-id="fence-0"]');
    await cell.getByRole('button',{name:'Edit code',exact:true}).click({timeout:60000});
    await cell.locator('.monaco-editor').waitFor({state:'visible',timeout:60000});
    await cell.getByRole('textbox',{name:/Editable source/}).focus();
    await page.keyboard.press('Control+a');
    await page.evaluate(()=>navigator.clipboard.writeText('print("Browser edit:", 6 * 7)'));
    await page.keyboard.press('Control+v');await page.keyboard.press('Escape');
    await cell.getByRole('button',{name:'Run Python',exact:true}).click();
    await page.waitForFunction(()=>document.querySelector('[data-fence-id="fence-0"] [role=log]')?.textContent.includes('Browser edit: 42'),null,{timeout:150000});
    row.checks.editedPython={status:'passed',output:await cell.getByRole('log').innerText()};
    await cell.getByRole('button',{name:'Reset code',exact:true}).click();
    if((await cell.locator('.view-lines').innerText()).includes('Browser edit:'))throw Error('Reset did not restore original source');
    row.checks.reset={status:'passed'};
    const quiz=page.locator('[data-question-id="python-python-introduction:guided-check"]');
    await quiz.getByRole('radio').nth(0).check();
    await quiz.getByRole('button',{name:'Check answer',exact:true}).click();
    row.checks.firstFeedback={status:'observed',text:await quiz.getByRole('status').innerText()};
    await quiz.getByRole('button',{name:'Retry',exact:true}).click();
    if(await quiz.getByRole('radio').nth(0).isChecked())throw Error('Retry did not clear selected answer');
    row.checks.retry={status:'passed'};
    const walk=cell.locator('.code-walkthrough');
    await walk.getByRole('button',{name:'Next explanation',exact:true}).click();
    row.walkthroughLineGeometry=await walk.locator('.line-number').evaluateAll(elements=>elements.slice(0,4).map(e=>({number:e.textContent,x:e.getBoundingClientRect().x,y:e.getBoundingClientRect().y})));
    await page.goto(origin+'/lessons/deep-learning-backpropagation-and-chain-rule');
    await page.getByRole('button',{name:'Reset experiment',exact:true}).click({timeout:60000});
    await page.getByRole('button',{name:'Train one step',exact:true}).click();
    const actual={weight:await page.getByTestId('neuron-weight').innerText(),loss:await page.getByTestId('neuron-loss').innerText()};
    if(actual.weight!=='0.1000'||actual.loss!=='0.5759')throw Error('Unexpected simultaneous-gradient update: '+JSON.stringify(actual));
    row.checks.neuronUpdate={status:'passed',...actual,derivation:'x=2,y=1,w=b=0,eta=.1: p=.5,dw=-1,db=-.5,w_new=.1,b_new=.05,z_new=.25,loss=.575939...'};
    const section=page.locator('[data-preset="single-neuron"]');
    await section.scrollIntoViewIfNeeded();
    await page.screenshot({path:path.join(output,'backprop-training-'+name+'.png')});
   }catch(error){row.error=String(error.message);}
   fs.writeFileSync(path.join(output,'supplement.json'),JSON.stringify({schemaVersion:'1.0.0',engineSnapshot:'34a84a0',mode:'development-server',sessions:results},null,2)+'\n');
   console.log(JSON.stringify(row));await context.close();
  }
 }finally{await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
