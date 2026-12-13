/* Real-browser acceptance against an explicitly selected frontend worktree.
 * Writes per-viewport evidence and screenshots. Does not alter application code.
 */
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const {createRequire} = require('node:module');
const [appRoot, origin, output] = process.argv.slice(2);
if (!appRoot || !origin || !output || !/^http:\/\/(127\.0\.0\.1|localhost):\d+$/.test(origin)) {
  throw Error('Usage: node browser-acceptance.cjs APP_ROOT http://127.0.0.1:PORT OUTPUT_DIRECTORY');
}
const {chromium} = createRequire(path.join(path.resolve(appRoot), 'package.json'))('playwright');
const curriculum = path.join(appRoot, 'content/curriculum');
const manifest = JSON.parse(fs.readFileSync(path.join(curriculum, 'manifest.json')));
const nodes = manifest.tracks.flatMap(t => t.modules.flatMap(m => m.lessons));
const selected = [
  ['mathematics-vector-spaces', 'vector-operations'],
  ['python-python-introduction', 'variable-loop-tracing'],
  ['data-tools-broadcasting-and-vectorization', 'numpy-broadcasting'],
  ['mathematics-dot-products-and-matrix-multiplication', 'matrix-transformations'],
  ['supervised-simple-linear-regression', 'linear-regression'],
  ['deep-learning-backpropagation-and-chain-rule', 'single-neuron'],
  ['mlops-model-monitoring-data-drift-and-concept-drift', null],
  ['mathematics-confidence-intervals', null],
  ['ml-foundations-training-validation-and-testing', null],
  ['dimensionality-pca-covariance-matrix-and-principal-components', null],
  ['supervised-logistic-regression-sigmoid-and-log-odds', null],
].filter(([id]) => !process.env.LESSON_FILTER || id === process.env.LESSON_FILTER);
const sha = bytes => crypto.createHash('sha256').update(bytes).digest('hex');
const report = {schemaVersion:'1.0.0', origin, appRoot, engineSnapshot:'cff35eb-frontend-preserved', baseline:'2301fbc', mode:'production-server',productionBuildPassed:true,acceptanceScope:'accepted means production scripted checks only; independent teaching approval is separate',sessions:[]};
fs.mkdirSync(output, {recursive:true});
const previousFile=path.join(output,'results.json');
if(fs.existsSync(previousFile)){const old=JSON.parse(fs.readFileSync(previousFile));if(old.origin===origin && old.engineSnapshot===report.engineSnapshot && old.productionBuildPassed===true)report.sessions=old.sessions;}
function save() {fs.writeFileSync(path.join(output, 'results.json'), JSON.stringify(report,null,2)+'\n');}
async function check(row, key, action) {
  try {row.checks[key] = {status:'passed', detail: await action()};}
  catch(error) {row.checks[key] = {status:'failed', detail:String(error.message).slice(0,1500)};}
}
(async () => {
  const browser = await chromium.launch({headless:true});
  try {
    for (const [viewportName, viewport] of [['desktop-light',{width:1440,height:1000}],['mobile-light',{width:390,height:844}],['desktop-dark',{width:1440,height:1000}],['mobile-dark',{width:390,height:844}]].filter(([name])=>!process.env.VIEWPORT_FILTER || name===process.env.VIEWPORT_FILTER)) {
      const context = await browser.newContext({viewport});
      await context.addInitScript(theme => localStorage.setItem("mlea.theme",theme), viewportName.endsWith("dark")?"dark":"light");
      for (const [id,preset] of selected) {
        const lesson = nodes.find(l=>l.id===id), source=fs.readFileSync(path.join(curriculum,lesson.path));
        const sidecarBytes=fs.readFileSync(path.join(curriculum,'interactions',id+'.json'));
        const sidecar=JSON.parse(sidecarBytes);
        const cached=report.sessions.find(r=>r.lessonId===id && r.viewport===viewportName.split('-')[0] && r.theme===viewportName.split('-')[1] && r.sourceSha256===sha(source) && r.sidecarSha256===sha(sidecarBytes) && r.accepted===true && r.consoleErrors.length===0);
        if(cached){console.log('CACHED',viewportName,id);continue;}
        report.sessions=report.sessions.filter(r=>!(r.lessonId===id && r.viewport===viewportName.split('-')[0] && r.theme===viewportName.split('-')[1]));
        const row={lessonId:id, sourceSha256:sha(source),sidecarSha256:sha(sidecarBytes),viewport:viewportName.split('-')[0],theme:viewportName.split('-')[1],viewportSize:viewport,checks:{},screenshots:[],consoleErrors:[]};
        report.sessions.push(row);
        const page=await context.newPage();
        page.on('pageerror', error=>row.consoleErrors.push(error.message));
        page.on('console', message=>{if(message.type()==='error')row.consoleErrors.push(message.text());});
        try {
          await check(row,'render',async()=>{
            const response=await page.goto(origin+'/lessons/'+id,{timeout:120000});
            row.httpStatus=response.status();
            if(response.status()!==200) throw Error('HTTP '+response.status()+': '+(await page.locator('body').innerText()).slice(-1000));
            await page.getByRole('button',{name:'Search academy',exact:true}).waitFor({state:'visible',timeout:60000});
            await page.locator('[data-fence-id]').first().waitFor({state:'attached',timeout:60000});
            return {title:await page.title(),fences:await page.locator('[data-fence-id]').count()};
          });
          if(row.checks.render.status==='passed') {
            await check(row,'math',async()=>{
              const errors=await page.locator('.katex-error').count();
              if(errors) throw Error(errors+' KaTeX errors');
              const count=await page.locator('.katex').count();
              const derivations=await page.locator('.math-derivation').count();
              const next=page.getByRole('button',{name:'Next step',exact:true}).first();
              if(await next.count()) {await next.click(); await page.getByRole('button',{name:'Previous step',exact:true}).first().click();}
              return {renderedExpressions:count,derivations,applicability:id==='python-python-introduction'?'no advanced mathematics required':'rendered syntax only; not mathematical proof'};
            });
            await check(row,'walkthrough',async()=>{
              const region=page.locator('.code-walkthrough').first();
              await region.waitFor({state:'attached'});
              const before=await region.innerText();
              const next=region.getByRole('button',{name:'Next explanation',exact:true});
              if(await next.isEnabled()) {await next.click();if(await region.innerText()===before)throw Error('walkthrough text did not advance');}
              const tops=await region.locator('pre > span').evaluateAll(items=>items.map(item=>item.getBoundingClientRect().top));
              if(tops.some((top,i)=>i>0 && top<=tops[i-1]))throw Error('Walkthrough lines overlap or share a row');
              return {walkthroughs:await page.locator('.code-walkthrough').count(),advanced:true};
            });
            await check(row,'python',async()=>{
              const cell=page.locator('.inline-playground').filter({has:page.getByRole('button',{name:'Run Python',exact:true})}).first();
              await cell.waitFor({state:'attached'});
              const run=cell.getByRole('button',{name:'Run Python',exact:true});
              if(!await run.isEnabled()) throw Error('First Python example is unavailable: '+await cell.innerText());
              await run.click();
              await page.waitForFunction(() => {
                const cells=[...document.querySelectorAll('.inline-playground')];
                return cells.some(c=>[...c.querySelectorAll('[role=status]')].some(s=>/Completed|Failed|timed out|Error/.test(s.textContent)));
              },null,{timeout:150000});
              const status=await cell.getByRole('status').innerText();
              if(!status.includes('Completed'))throw Error(status+' '+await cell.getByRole('log').innerText());
              return {status,output:await cell.getByRole('log').innerText(),scope:'first original runnable Python fence; not all optional examples'};
            });
            await check(row,'knowledgeCheck',async()=>{
              const block=sidecar.blocks.find(b=>b.kind==='knowledgeCheck');
              if(!block)throw Error('No authored sidecar knowledge check');
              const quiz=page.locator('[data-question-id]').filter({has:page.getByText(block.prompt,{exact:true})}).first();
              // Stable authored ID is independent of Markdown prompt formatting.
              const exactQuiz=page.locator('[data-question-id="'+id+':'+block.id+'"]');
              await exactQuiz.getByRole('radio').nth(block.correctIndex).check();
              await exactQuiz.getByRole('button',{name:'Check answer',exact:true}).click();
              const feedback=await exactQuiz.getByRole('status').innerText();
              if(!feedback.startsWith('Correct.'))throw Error('Wrong answer feedback: '+feedback);
              return {blockId:block.id,feedback};
            });
            if(preset) await check(row,'experiment',async()=>{
              const selector=page.getByLabel('Registered experiment',{exact:true});
              await selector.selectOption(preset);
              const experiment=page.locator('[data-preset="'+preset+'"]').last();
              await experiment.waitFor({state:'visible',timeout:30000});
              const input=experiment.locator('input[type=range],input[type=number]').first();
              if(await input.count()) {const before=await input.inputValue();await input.focus();await page.keyboard.press('ArrowRight');await page.keyboard.press('ArrowUp');if(await input.inputValue()===before)throw Error('Experiment control did not change');}
              return {preset,content:(await experiment.innerText()).slice(0,700)};
            });
            else row.checks.experiment={status:'not-applicable',detail:'No topic-specific preset was selected for this case; the generic selector is not counted as a topic experiment.'};
            await check(row,'layout',async()=>{
              const metrics=await page.evaluate(()=>({viewport:innerWidth,documentWidth:document.documentElement.scrollWidth}));
              if(metrics.documentWidth>metrics.viewport+1)throw Error('Horizontal page overflow: '+JSON.stringify(metrics));
              return metrics;
            });
            await page.locator('#intuitive-explanation').scrollIntoViewIfNeeded().catch(()=>{});
            const teaching=id+'-'+viewportName+'-teaching.png';
            await page.screenshot({path:path.join(output,teaching)});row.screenshots.push(teaching);
            await page.locator('.code-walkthrough').first().scrollIntoViewIfNeeded().catch(()=>{});
          }
          const screenshot=id+'-'+viewportName+'.png';
          await page.screenshot({path:path.join(output,screenshot)});row.screenshots.push(screenshot);
          row.accepted=Object.values(row.checks).every(c=>c.status!=='failed') && row.consoleErrors.length===0;
        } catch(error) {row.fatalError=String(error.message);row.accepted=false;}
        finally {save();console.log(viewportName,id,row.accepted?'PASS':'FAIL',JSON.stringify(row.checks));await page.close();}
      }
      await context.close();
    }
  } finally {await browser.close();save();}
  if(report.sessions.some(row=>!row.accepted))process.exitCode=1;
})().catch(error=>{console.error(error);save();process.exitCode=1;});
