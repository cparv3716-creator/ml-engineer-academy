// Use the trusted frontend contract itself; incoming lessons remain inert data.
import fs from 'node:fs';
import path from 'node:path';
import ts from 'typescript';
import crypto from 'node:crypto';
const sha = value => crypto.createHash('sha256').update(value).digest('hex');
const directory=path.resolve(process.argv[2]);
const plan=JSON.parse(fs.readFileSync(path.join(directory,'candidates.json')));
const staticRows=JSON.parse(fs.readFileSync(path.join(directory,'static-results.json')));
const trusted=fs.readFileSync('src/lib/interactive-contract.ts','utf8');
const compiled=ts.transpileModule(trusted,{compilerOptions:{module:ts.ModuleKind.ESNext,target:ts.ScriptTarget.ES2022}}).outputText;
const {validateInteractions}=await import('data:text/javascript;base64,'+Buffer.from(compiled).toString('base64'));
const results=[];
for(const row of plan.lessons){
 const parsed=staticRows.find(x=>x.key===row.lessonId);
 const sidecarBytes=fs.readFileSync(path.join(directory,'content/curriculum/interactions',row.lessonId+'.json'));
 const sidecar=JSON.parse(sidecarBytes);
 const sourceBytes=fs.readFileSync(path.join(directory,'content/curriculum',row.path));
 if(sha(sourceBytes)!==row.candidateSha256)throw Error('Candidate source hash drift');
 const fences=parsed.fences.map((f,index)=>({index,language:f.language,source:f.code,offset:0}));
 try {validateInteractions(sidecar,row.lessonId,fences);results.push({lessonId:row.lessonId,sourceSha256:sha(sourceBytes),sidecarSha256:sha(sidecarBytes),passed:true});}
 catch(error){results.push({lessonId:row.lessonId,passed:false,error:error.message});}
}
fs.writeFileSync(path.join(directory,'website-contract-results.json'),JSON.stringify(results,null,2)+'\n');
console.log(JSON.stringify({checked:results.length,passed:results.filter(x=>x.passed).length,failures:results.filter(x=>!x.passed)},null,2));
if(results.some(x=>!x.passed))process.exitCode=1;
